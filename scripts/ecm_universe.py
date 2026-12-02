"""Every biotech ECM deal since Jan 1 2026 (Dec 1 2026) -> data/ecm-universe.json.

Covers all SEC filers in biotech SIC codes (2834 pharmaceutical preparations, 2835 diagnostics, 2836 biologicals, 8731 commercial
biological research), not only the companies the dashboard covers. From SEC EDGAR (public filings, declared user agent):
  - IPOs and follow-ons: final 424B4 / 424B5 prospectuses (ATM programs and preliminary documents skipped); an IPO is a 424B4
    from a company with no earlier 10-K / 10-Q
  - PIPEs: 8-Ks with item 3.02 (unregistered sale of equity)
  - Reverse mergers and de-SPACs: 8-Ks with item 2.01 (completed acquisition) together with 5.01 (change in control) or 5.06
    (change in shell company status)
Price and size are parsed from the document where stated (same parser as deal_history.py); rows without them are kept.
Usage: python3 scripts/ecm_universe.py [--since 2026-01-01]"""
import json, re, sys, time, pathlib, datetime as dt, xml.etree.ElementTree as ET
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import deal_history as dh
root = pathlib.Path(__file__).resolve().parents[1]
SINCE = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else "2026-01-01"
SICS = ["2834", "2835", "2836", "8731"]
CACHE = root / "cache/ecmu"; CACHE.mkdir(parents=True, exist_ok=True)

def sic_companies():
    f = CACHE / "sic.json"
    if f.exists() and time.time() - f.stat().st_mtime < 86400 * 14: return json.load(open(f))
    out = {}
    for s in SICS:
        start = 0
        while True:
            x = dh.get(f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&SIC={s}&owner=include&count=100&start={start}&output=atom")
            if not x: break
            n = 0
            for m in re.finditer(r"<cik>(\d+)</cik>\s*(?:<formerly-names>.*?</formerly-names>\s*)?<name>(.*?)</name>", x, re.S):
                out[str(int(m.group(1)))] = {"name": re.sub(r"&amp;", "&", m.group(2)).strip(), "sic": s}; n += 1
            if n < 100: break
            start += 100
        print("SIC", s, "companies so far", len(out), flush=True)
    json.dump(out, open(f, "w")); return out

def index_rows():
    rows = []
    y0 = int(SINCE[:4])
    for y in range(y0, dt.date.today().year + 1):
        for q in range(1, 5):
            if dt.date(y, 3 * q - 2, 1) > dt.date.today(): continue
            f = CACHE / f"form_{y}Q{q}.idx"
            if not f.exists() or (y == dt.date.today().year and time.time() - f.stat().st_mtime > 86400):
                t = dh.get(f"https://www.sec.gov/Archives/edgar/full-index/{y}/QTR{q}/form.idx")
                if not t: continue
                f.write_text(t)
            for ln in f.read_text().splitlines():
                m = re.match(r"^(\S+)\s+(.*?)\s{2,}(\d+)\s+(\d{4}-\d{2}-\d{2})\s+(\S+)", ln)
                if m and m.group(4) >= SINCE: rows.append({"form": m.group(1), "name": m.group(2).strip(), "cik": m.group(3), "date": m.group(4), "path": m.group(5)})
    return rows

def exhibit_text(cik, acc):
    """Press-release exhibits (EX-99.x) of a filing: an 8-K's financing terms are usually stated there, not in the 8-K body."""
    a = acc.replace("-", ""); f = CACHE / f"ex_{a}.json"
    if f.exists(): return json.load(open(f))["t"]
    out = ""
    ix = dh.get(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/index.json")
    try: items = json.loads(ix)["directory"]["item"] if ix else []
    except Exception: items = []
    names = [it["name"] for it in items if re.search(r"(ex|exhibit)[-_]?99|ex99|pr\.htm|press", it["name"], re.I) and it["name"].lower().endswith((".htm", ".html", ".txt"))][:2]
    for nm in names:
        raw = dh.get(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/{nm}", limit=300000) or ""
        out += " " + dh.html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", raw))))[:40000]
    json.dump({"t": out}, open(f, "w")); return out
AMT = re.compile(r"(?:private placement|PIPE financing|PIPE|concurrent financing|financing|gross proceeds|aggregate purchase price|raise[ds]?)[^.$]{0,140}?\$\s?([\d.,]+)\s*(million|billion)", re.I)
DEBT = re.compile(r"loan|credit facility|debt|term facility|senior secured|convertible notes?|notes offering|warrant exercise|inducement|royalty|revenue interest|milestone payment|upfront payment|license", re.I)
EQUITY = re.compile(r"private placement|PIPE|shares of (?:its |our )?common stock|pre-funded|equity financing|concurrent financing|subscription", re.I)
# per-share price as filings state it: "purchase price of $6.04", "at a price of $2.10 per share", "price per share of $14"
PX = re.compile(r"(?:(?:purchase|offering|subscription|sale|issue)\s+price\s+(?:per\s+share\s+)?(?:of|was|is|equal\s+to)\s+\$\s?([\d]+\.\d+|[\d]+)(?![\d.,])(?!\s*(?:million|billion))|at\s+a\s+(?:purchase\s+)?price\s+of\s+\$\s?([\d]+\.?\d*)(?![\d,])\s+per\s+share|price\s+per\s+share\s+of\s+\$\s?([\d]+\.?\d*))", re.I)
def px_from(tx):
    for m in PX.finditer(tx or ""):
        ctx = tx[max(0, m.start() - 200): m.end() + 60]
        if re.search(r"preferred|promissory|convertible note|exercise price|aggregate purchase price", ctx, re.I): continue
        g = next((x for x in m.groups() if x), None)
        try:
            v = float(g)
            if 0.05 <= v <= 2000: return v
        except (TypeError, ValueError): pass
    return None
def shares_from(tx):
    m = re.search(r"aggregate of ([\d,]{5,}) shares", tx or "", re.I)
    return float(m.group(1).replace(",", "")) if m else None
def amt_from(tx):
    """First stated amount in an equity-financing context; debt facilities, warrant inducements and licence payments are skipped."""
    for m in AMT.finditer(tx or ""):
        ctx = tx[max(0, m.start() - 160): m.end() + 160]
        if DEBT.search(ctx) or not EQUITY.search(ctx): continue
        try: v = float(m.group(1).replace(",", ""))
        except ValueError: continue
        return v * (1e9 if m.group(2).lower() == "billion" else 1e6)
    return None
def main():
    BIO = sic_companies()
    IDX = [r for r in index_rows() if r["cik"] in BIO]
    print("biotech filings since", SINCE, len(IDX), flush=True)
    tk = json.loads((root / "cache/company_tickers.json").read_text()) if (root / "cache/company_tickers.json").exists() else {}
    T = {str(v["cik_str"]): v["ticker"] for v in tk.values()}
    COV = {r["ticker"] for r in json.load(open(root / "data/data.json"))}
    want = {r["cik"] for r in IDX if r["form"] in ("424B4", "424B5", "8-K")}
    print("issuers to check", len(want), flush=True)
    out = []; seen = set()
    for n, cik in enumerate(sorted(want)):
        S = dh.subs(cik)
        if not S: continue
        rc = S["filings"]["recent"]; nm = S.get("name") or BIO[cik]["name"]; t = T.get(cik) or (S.get("tickers") or [None])[0]
        forms = rc["form"]; items = rc.get("items") or [""] * len(forms)
        periodic_before = lambda d: any(forms[i] in ("10-K", "10-Q", "20-F") and rc["filingDate"][i] < d for i in range(len(forms)))
        for i in range(len(forms)):
            fd = rc["filingDate"][i]
            if fd < SINCE: continue
            fm = forms[i]; it = items[i] or ""; acc = rc["accessionNumber"][i]; prim = rc["primaryDocument"][i]
            kind = None
            if fm in ("424B4", "424B5"): kind = "pub"
            elif fm == "8-K" and "2.01" in it and ("5.01" in it or "5.06" in it): kind = "Merger"
            elif fm == "8-K" and "3.02" in it: kind = "PIPE"
            if not kind: continue
            url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{prim}"
            price = amt = None; typ = None; d = fd
            if kind == "Merger":
                # 5.06 = a shell (SPAC or cash shell) acquired an operating company. Without it, keep only filers that changed
                # their name this year (a public company taken over by a private one); a 5.01 alone is usually the target of an
                # acquisition (M&A, not a financing), so it is skipped.
                renamed = any((fn.get("to") or "")[:10] >= SINCE for fn in (S.get("formerNames") or []))
                if "5.06" in it: typ = "De-SPAC" if re.search(r"acquisition corp|capital corp|spac", " ".join(fn.get("name", "") for fn in (S.get("formerNames") or [])) + " " + nm, re.I) else "Reverse merger"
                elif renamed and t: typ = "Reverse merger"
                else: continue
                if "3.02" in it: typ += " + PIPE"
            else:
                tx = dh.text(cik, acc, prim) or ""
                if kind == "pub":
                    if re.search(r"Subject to Completion", tx[:6000], re.I) or re.search(r"at[- ]the[- ]market|sales agreement|equity distribution agreement", tx[:15000], re.I): continue
                    tb = re.search(r"(?:Initial )?public offering price(?: per share)?\s*\$\s?([\d.,]+)\s*\$\s?([\d,]{7,}(?:\.\d+)?)", tx, re.I)
                    if tb:
                        try: price, amt = float(tb.group(1).replace(",", "")), float(tb.group(2).replace(",", ""))
                        except ValueError: pass
                    else:
                        m = re.search(r"(?:public offering price|offering price)\s+(?:is|of|per share is|per share of)?\s*\$\s?([\d.]+)\s*per share", tx, re.I)
                        g = re.search(r"(?:gross proceeds|aggregate gross proceeds)(?:(?!less than|more than|exceed|in excess of)[^$]){0,60}(\$\s?[\d,.]+\s*(?:million|billion)?)", tx, re.I)
                        if m:
                            try: price = float(m.group(1))
                            except ValueError: pass
                            amt = dh.money(g.group(1)) if g else None
                    d = dh.pdate(tx, fd).isoformat()
                    typ = "IPO" if fm == "424B4" and not periodic_before(fd) else "Follow-on"
                    if typ == "IPO" and price == 10.0 and re.search(r"acquisition|alliance corp|capital corp", nm, re.I): typ = "SPAC IPO"
                    if re.search(r"registered direct", tx[:8000], re.I): typ = "Registered direct"
                else:
                    pv = px_from(tx)
                    g = re.search(r"(?:aggregate )?gross proceeds(?:(?!less than|more than|exceed|in excess of)[^$]){0,60}(\$\s?[\d,.]+\s*(?:million|billion)?)", tx, re.I)
                    price = pv
                    amt = dh.money(g.group(1)) if g else None
                    if not price and amt and shares_from(tx): price = round(amt / shares_from(tx), 4)
                    if not price and not amt:
                        ex = exhibit_text(cik, acc); amt = amt_from(ex)
                        if not amt: continue  # item 3.02 for warrant exercises, notes conversions, etc.
                    typ = "PIPE"
            if kind == "pub" and not amt and price:
                # gross = price x (shares offered + pre-funded warrants offered), from the cover page
                cv = tx[:9000]
                sm = re.search(r"(?:we are|are) offering\s+(?:up to\s+)?([\d,]{5,})\s+shares", cv, re.I) or re.search(r"([\d,]{6,})\s+shares of (?:our )?common stock", cv, re.I)
                pf = re.search(r"pre-funded warrants to purchase (?:up to )?(?:an aggregate of )?([\d,]{5,}) shares", cv, re.I)
                try:
                    n = (float(sm.group(1).replace(",", "")) if sm else 0) + (float(pf.group(1).replace(",", "")) if pf else 0)
                    if n: amt = round(n * price)
                except ValueError: pass
            if kind == "pub" and not amt:
                tt = re.search(r"Total\s*\$\s?([\d,]{7,}(?:\.\d+)?)", tx[:30000])
                if tt:
                    try: amt = float(tt.group(1).replace(",", ""))
                    except ValueError: pass
            if kind in ("PIPE", "Merger") and amt and not price:
                price = px_from(exhibit_text(cik, acc))
            if kind in ("PIPE", "Merger") and not amt:
                ex = exhibit_text(cik, acc); amt = amt_from(ex)
                if not price:
                    price = px_from(ex) or px_from(dh.text(cik, acc, prim) or "")
            if amt is not None and (amt < 1e6 or amt > 5e9): amt = None
            key = (cik, typ, d[:7] if typ in ("Reverse merger", "De-SPAC") else d, round(price or 0, 2))
            if key in seen: continue
            seen.add(key)
            out.append({"date": d, "t": t, "name": nm, "cik": cik, "type": typ, "price": price, "amt": amt, "form": fm, "url": url, "covered": bool(t and t in COV)})
        if n % 100 == 0: print(n, len(out), flush=True)
    out.sort(key=lambda x: x["date"], reverse=True)
    json.dump({"built": dt.date.today().isoformat(), "since": SINCE, "sics": SICS, "n": len(out), "rows": out}, open(root / "data/ecm-universe.json", "w"), separators=(",", ":"))
    from collections import Counter
    print("ecm universe:", len(out), dict(Counter(x["type"] for x in out)))
if __name__ == "__main__": main()
