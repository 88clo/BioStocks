"""Balance-sheet refresh (Dec 18 2026, after the blind audit): shares, cash and debt on the SAME date, from SEC filings.

Why: the Dec 18 blind audit found market caps from before a reverse split (GUTS, ~12x too high), cash that left out a
post-quarter offering while the share count already included it (RCUS, SYRE, MDWD), and royalty financings / payables
missing from debt (GERN, CTOR). Market cap = price x inputs.fd_shares_m (scripts/refresh_apply.py), so the share count,
cash and debt must move together.

For every covered company with SEC XBRL filings (10-Q / 10-K; 20-F filers are skipped and listed):
 1. Balance-sheet date E = the latest 10-Q/10-K period. Cash = cash and equivalents + current and non-current marketable
    securities at E (CashCashEquivalentsAndShortTermInvestments when reported, so nothing is counted twice).
 2. Debt at E = the larger of (long-term debt incl. current portion) and (convertible + notes + loans payable), plus
    liabilities for the sale of future royalties / royalty financing (us-gaap LiabilityRelatedToSaleOfFutureRoyalties,
    DeferredRoyaltyObligation, and any company-specific concept whose name says royalty + liability/obligation/financing).
 3. Shares: the 10-Q/10-K cover count (dei:EntityCommonStockSharesOutstanding, dated a few weeks after E), plus shares
    sold in priced offerings after that date (final prospectus 424B4/424B5 with a stated share count; at-the-market
    prospectuses are ignored), adjusted for any reverse/forward split announced after it (8-K text "1-for-N").
 4. Offerings priced after E add their stated net proceeds to cash (else 93% of gross), so cash and shares are on the
    same date.
Applying to data.json (only where well supported; every change logged in data/balance-changes.json):
 - shares: inputs.fd_shares_m keeps its curated fully-diluted overlay (fd / basic, warrants and options) and scales to
   the new basic count; an overlay that implies an unapplied split is corrected only when the split is found in an 8-K.
 - cash: replaced when the SEC period is newer than inputs.bs_date, or when an offering after E is found.
 - debt: replaced when the SEC figure differs by >10% and its period is at least as new as inputs.bs_date.
 Anything else that disagrees by >25% is written to data/balance.json "flags" for review (consistency_check 'balance').
Run: python3 scripts/balance_refresh.py [--dry] [--force] [--only T1,T2] [--recent DAYS (daily: 8-K filers only)]   (~400 SEC requests at <=8/s; facts cached 6 days in cache/facts)
"""
import json, re, sys, time, pathlib, datetime as dt, urllib.request, urllib.error, html as H

ROOT = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BioStocks research dashboard (88clo) contact@example.com"}
FC = ROOT / "cache/facts"; FC.mkdir(parents=True, exist_ok=True)
PC = ROOT / "cache/prospectus"; PC.mkdir(parents=True, exist_ok=True)
DRY = "--dry" in sys.argv; FORCE = "--force" in sys.argv
TODAY = dt.date.today()
_last = [0.0]


def get(url, raw=False, limit=None):
    for k in range(3):
        w = 0.13 - (time.time() - _last[0])
        if w > 0: time.sleep(w)
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as f:
                b = f.read(limit) if limit else f.read()
            return b.decode("utf-8", "ignore") if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(1.5 * (k + 1))
        except Exception:
            time.sleep(1.5 * (k + 1))
    return None


CASH_C = ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"]
CASH_STI = ["CashCashEquivalentsAndShortTermInvestments"]
SEC_CUR = ["ShortTermInvestments", "DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent",
           "HeldToMaturitySecuritiesCurrent", "ShortTermMarketableSecurities"]
SEC_NC = ["MarketableSecuritiesNoncurrent", "DebtSecuritiesAvailableForSaleExcludingAccruedInterestNoncurrent", "AvailableForSaleSecuritiesDebtSecuritiesNoncurrent", "LongTermInvestments",
          "HeldToMaturitySecuritiesNoncurrent"]
LTD = ["LongTermDebt", "LongTermDebtNoncurrent", "LongTermDebtCurrent", "DebtInstrumentCarryingAmount"]
PIECES = ["ConvertibleNotesPayable", "ConvertibleNotesPayableCurrent", "ConvertibleDebtNoncurrent", "ConvertibleDebtCurrent",
          "ConvertibleSeniorNotesNoncurrent", "NotesPayable", "NotesPayableCurrent", "NotesPayableNoncurrent",
          "LoansPayable", "LoansPayableCurrent", "LoansPayableNoncurrent", "SeniorNotes", "SeniorNotesNoncurrent",
          "SecuredDebt", "SecuredDebtNoncurrent", "SecuredDebtCurrent", "LongTermLoansPayable", "TermLoan",
          "ConvertibleLongTermNotesPayable", "LongTermNotesPayable"]
PIECE_GROUPS = [
    ["ConvertibleNotesPayable", "ConvertibleDebtNoncurrent", "ConvertibleSeniorNotesNoncurrent", "ConvertibleLongTermNotesPayable"],
    ["ConvertibleNotesPayableCurrent", "ConvertibleDebtCurrent"],
    ["NotesPayable", "NotesPayableNoncurrent", "LongTermNotesPayable", "SeniorNotes", "SeniorNotesNoncurrent"],
    ["NotesPayableCurrent"],
    ["LoansPayable", "LoansPayableNoncurrent", "LongTermLoansPayable", "TermLoan", "SecuredDebt", "SecuredDebtNoncurrent"],
    ["LoansPayableCurrent", "SecuredDebtCurrent"]]
ROY_STD = ["LiabilityRelatedToSaleOfFutureRoyalties", "LiabilityRelatedToSaleOfFutureRoyaltiesCurrent",
           "LiabilityRelatedToSaleOfFutureRoyaltiesNoncurrent", "DeferredRoyaltyObligation", "AccruedRoyaltiesCurrentAndNoncurrent"]
ROY_MIN = 25e6   # a royalty liability counts only from $25M (small accrued royalties payable are working capital)
ROY_RX = re.compile(r"royalt", re.I); ROY_RX2 = re.compile(r"liabilit|obligation|financ|purchase|sale", re.I)
ROY_NOT = re.compile(r"expense|revenue|income|payable(?!.*sale)|receivable|interest|amortiz|accretion|payment|proceeds|repay|increase|decrease|nonCash|gain|loss", re.I)


def trim(facts):
    """Keep only the instant USD/shares facts we read, from 10-Q/10-K filings."""
    out = {}
    for tax, cs in (facts.get("facts") or {}).items():
        for name, c in cs.items():
            keep = name in CASH_C + CASH_STI + SEC_CUR + SEC_NC + LTD + PIECES + ROY_STD or name == "EntityCommonStockSharesOutstanding" \
                or (tax not in ("dei",) and ROY_RX.search(name) and ROY_RX2.search(name) and not ROY_NOT.search(name))
            if not keep: continue
            rows = []
            for u, xs in (c.get("units") or {}).items():
                if u not in ("USD", "shares"): continue
                for x in xs:
                    if x.get("start") or not str(x.get("form", "")).startswith(("10-Q", "10-K")): continue
                    rows.append([x["end"], x["val"], x.get("filed"), x.get("form")])
            if rows: out[f"{tax}:{name}"] = rows
    return out


def facts_for(cik):
    f = FC / f"{cik}.json"
    if f.exists() and not FORCE and (time.time() - f.stat().st_mtime) < 6 * 86400:
        return json.load(open(f))
    j = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")
    if j is None: return None
    t = trim(j); f.write_text(json.dumps(t)); return t


def at(F, names, E, tax="us-gaap"):
    """Value at instant E (latest filing wins); None if not reported."""
    for n in names:
        rows = [r for r in F.get(f"{tax}:{n}", []) if r[0] == E]
        if rows: return sorted(rows, key=lambda r: r[2] or "")[-1][1]
    return None


def summ(F, names, E, tax="us-gaap"):
    tot, seen = 0, []
    for n in names:
        v = at(F, [n], E, tax)
        if v: tot += v; seen.append(n)
    return tot, seen


def gmax(F, names, E):
    """Synonym tags for the same securities (ShortTermInvestments, MarketableSecuritiesCurrent, AFS current...) are often
    reported together for one balance: take the largest, not the sum (Dec 18 test: XENE, HRMY, IONS were double counted)."""
    vs = [(at(F, [n], E) or 0, n) for n in names]; v, n = max(vs)
    return v, ([n] if v else [])


def bal_date(F):
    ends = [r[0] for n in CASH_C + CASH_STI for r in F.get(f"us-gaap:{n}", [])]
    return max(ends) if ends else None


def cash_at(F, E):
    sti = at(F, CASH_STI, E)
    if sti is not None:
        nc, s2 = gmax(F, SEC_NC, E); return sti + nc, ["CashCashEquivalentsAndShortTermInvestments"] + s2
    c = at(F, ["CashAndCashEquivalentsAtCarryingValue"], E)
    if c is None: c = at(F, ["CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"], E)
    if c is None: return None, []
    cur, s1 = gmax(F, SEC_CUR, E); nc, s2 = gmax(F, SEC_NC, E)
    return c + cur + nc, ["CashAndCashEquivalents"] + s1 + s2


def debt_at(F, E):
    ltd = at(F, ["LongTermDebt", "DebtInstrumentCarryingAmount"], E)
    if ltd is None:
        a, b = at(F, ["LongTermDebtNoncurrent"], E), at(F, ["LongTermDebtCurrent"], E)
        ltd = (a or 0) + (b or 0) if (a or b) else None
    pcs, ps = 0, []
    for grp in PIECE_GROUPS:   # synonyms inside a group can tag the same instrument twice (MIRM): take the group's max
        vs = [(at(F, [n], E) or 0, n) for n in grp]; v, n = max(vs)
        if v: pcs += v; ps.append(n)
    base = max(ltd or 0, pcs); src = ["LongTermDebt"] if (ltd or 0) >= pcs and ltd else ps
    vals = {}
    for k, rows in F.items():
        tax, n = k.split(":", 1)
        if not (n in ROY_STD or (tax != "us-gaap" and ROY_RX.search(n) and ROY_RX2.search(n) and not ROY_NOT.search(n))): continue
        v = [r for r in rows if r[0] == E]
        if v: vals[n] = sorted(v, key=lambda r: r[2] or "")[-1][1]
    # a total and its Current/Noncurrent parts: keep the total only
    for n in list(vals):
        for suf in ("Current", "Noncurrent"):
            if n.endswith(suf) and n[:-len(suf)] in vals: vals.pop(n, None)
    vals = {n: v for n, v in vals.items() if v >= ROY_MIN}
    roy, rs = sum(vals.values()), list(vals)
    return base + roy, base, roy, src, rs


def cover_shares(F):
    rows = F.get("dei:EntityCommonStockSharesOutstanding", [])
    if not rows: return None, None
    last = max(r[0] for r in rows); v = sum({r[1] for r in rows if r[0] == last and r[2] == max(x[2] for x in rows if x[0] == last)})   # set: a 10-Q filed twice (AVXL) repeats the same count; share classes differ in value
    return v, last


NUM = r"(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)\s*(million|billion)?"


def money(s, unit):
    v = float(s.replace(",", "")); return v * (1e9 if unit == "billion" else 1e6 if unit == "million" else 1)


def offering(cik, acc, doc):
    """Shares sold and net proceeds from a final prospectus (424B4/424B5); None for ATM / resale / unparsable."""
    f = PC / f"{acc}.json"
    if f.exists(): return json.load(open(f))
    url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{doc}"
    t = get(url, raw=True, limit=400000) or ""
    t = H.unescape(re.sub(r"<[^>]+>", " ", t)); t = re.sub(r"\s+", " ", t)
    out = {"url": url, "atm": bool(re.search(r"at[- ]the[- ]market|sales agreement|equity distribution agreement|from time to time", t[:30000], re.I))}
    m = re.search(r"(?:we are|are) (?:offering|selling)\s+(" + r"\d{1,3}(?:,\d{3})+" + r")\s+(?:shares|American Depositary)", t, re.I)
    sh = float(m.group(1).replace(",", "")) if m else None
    np_ = re.search(r"net proceeds[^.$]{0,160}?\$\s*" + NUM, t, re.I)
    pp = re.search(r"(?:public offering|offering) price (?:of|is) \$\s*(\d+(?:\.\d+)?) per (?:share|ADS)", t, re.I)
    gross = sh * float(pp.group(1)) if (sh and pp) else None
    net = money(np_.group(1), np_.group(2)) if np_ else None
    if net and gross and not (0.5 * gross <= net <= 1.25 * gross): net = None      # a different "net proceeds" (e.g. a shelf total)
    out.update({"shares": sh, "net": net, "gross": gross})
    f.write_text(json.dumps(out)); return out


SPLIT = re.compile(r"(?:one|1)[- ]for[- ](\w+)\s+(reverse )?(?:stock |share )?split|(reverse) (?:stock |share )?split[^.]{0,80}?(?:ratio of )?(?:one|1)[- ]for[- ](\w+)", re.I)
WORDN = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
         "fifteen": 15, "twenty": 20, "twenty-five": 25, "thirty": 30, "forty": 40, "fifty": 50}


def splits_after(cik, since):
    """Reverse splits announced in 8-Ks after `since` (from the cached 8-K headlines/leads)."""
    out = []
    for f in (ROOT / "cache/8k").glob("*.json"):
        try: j = json.load(open(f))
        except Exception: continue
        if f"/data/{int(cik)}/" not in j.get("url", "") or (j.get("date") or "") <= since: continue
        m = SPLIT.search((j.get("title") or "") + " " + (j.get("lead") or ""))
        if not m: continue
        w = (m.group(1) or m.group(4) or "").lower(); n = int(w) if w.isdigit() else WORDN.get(w)
        if n and n > 1: out.append({"date": j["date"], "ratio": n, "url": j.get("url")})
    return out


def split_evidence(t, F, n_guess):
    """A reverse split of about 1-for-n: Yahoo split events (cache/prices) or a step down in the SEC cover counts."""
    out = []
    f = ROOT / "cache/prices" / f"{t}.json"
    if f.exists():
        try:
            j = json.load(open(f))["chart"]["result"][0]
            for e in ((j.get("events") or {}).get("splits") or {}).values():
                r = e["denominator"] / e["numerator"]
                d = dt.datetime.fromtimestamp(e["date"], dt.timezone.utc).date().isoformat()
                if r > 1 and abs(r / n_guess - 1) < 0.35: out.append({"date": d, "ratio": r, "url": f"Yahoo split event {e.get('splitRatio')}"})
        except Exception: pass
    rows = sorted(F.get("dei:EntityCommonStockSharesOutstanding", []))
    for a, b in zip(rows, rows[1:]):
        if b[1] and a[1] / b[1] > 1.8 and abs(a[1] / b[1] / n_guess - 1) < 0.35:
            out.append({"date": b[0], "ratio": round(a[1] / b[1]), "url": f"SEC cover counts {a[0]} {a[1]/1e6:.1f}M -> {b[0]} {b[1]/1e6:.1f}M"})
    return out


def inp_ref(r):
    i = r.get("inputs") or {}
    return str(i.get("bs_date") or i.get("date") or "2026-06-30")[:10]


def main():
    D = json.load(open(ROOT / "data/data.json"))
    tkf = ROOT / "cache/company_tickers.json"  # Dec 25 2026: fetch when missing (fresh checkouts have no cache)
    if not tkf.exists():
        import urllib.request
        tkf.parent.mkdir(parents=True, exist_ok=True)
        tkf.write_bytes(urllib.request.urlopen(urllib.request.Request("https://www.sec.gov/files/company_tickers.json", headers=UA), timeout=60).read())
    tick = {v["ticker"].upper(): v["cik_str"] for v in json.load(open(tkf)).values()}
    res, changes, flags, skipped = {}, [], [], []
    ONLY = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
    if "--recent" in sys.argv:   # daily: only companies with an 8-K in the last few days (data/8k.json from scan_8k.py)
        K = json.load(open(ROOT / "data/8k.json")) if (ROOT / "data/8k.json").exists() else {}
        cut = (TODAY - dt.timedelta(days=int(sys.argv[sys.argv.index("--recent") + 1]))).isoformat()
        ONLY = {x["t"] for x in K.get("rows", []) if (x.get("date") or "") >= cut}
        if not ONLY: print("balance: no recent 8-Ks; nothing to do"); return
        prev = json.load(open(ROOT / "data/balance.json")) if (ROOT / "data/balance.json").exists() else {}
    for i, r in enumerate(D):
        t = r["ticker"]
        if ONLY and t not in ONLY: continue
        if r.get("ta") in ("Acquired / Inactive", "Acquired"): continue
        cik = tick.get(t.upper())
        if not cik: skipped.append([t, "no CIK"]); continue
        F = facts_for(cik)
        E = bal_date(F) if F else None
        if not E or E < (TODAY - dt.timedelta(days=200)).isoformat(): skipped.append([t, "no recent 10-Q/10-K (20-F or IFRS filer)"]); continue
        cash, csrc = cash_at(F, E); debt, base, roy, dsrc, rsrc = debt_at(F, E)
        sh, shd = cover_shares(F)
        # offerings after the balance-sheet date: final prospectuses in the submissions feed
        offs = []
        sub = get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
        if sub:
            rc = sub["filings"]["recent"]
            for j, form in enumerate(rc["form"]):
                fd = rc["filingDate"][j]
                if fd <= E: break
                if form in ("424B4", "424B5"):
                    o = offering(cik, rc["accessionNumber"][j], rc["primaryDocument"][j])
                    if o and o.get("shares") and r.get("price"):   # sanity: implied price per share within 0.3-2.5x today's price
                        for k in ("net", "gross"):
                            if o.get(k) and not (0.3 <= o[k] / o["shares"] / r["price"] <= 2.5): o[k] = None
                    if o and o.get("shares") and not any(abs(o["shares"] - x["shares"]) < 1 for x in offs):   # priced (a share count is stated); ATM and preliminary prospectuses have none
                        o["filed"] = fd; offs.append(o)
        net_after_E = sum((o.get("net") or 0.93 * (o.get("gross") or 0)) for o in offs)
        parsed_ok = all(o.get("net") or o.get("gross") for o in offs)
        sh_after_cover = sum(o["shares"] for o in offs if shd and o["filed"] > shd)
        spl = splits_after(cik, shd or E)                       # after the cover count: adjust the SEC count
        spl_ref = splits_after(cik, min(inp_ref(r), shd or E))  # after our own share count was set: adjust ours
        basic = sh
        if basic:
            for s in spl: basic = basic / s["ratio"]
            basic += sh_after_cover
            # ADS listings (Dec 18 2026): the SEC cover counts ordinary shares; our count and the price are per ADS. r['ads_ratio'] =
            # ordinary shares per ADS (GPCR 3), so the two compare like for like. Names matching the plc/Ltd pattern are handled in the check.
            if (r.get('ads_ratio') or 0) > 1: basic = basic / r['ads_ratio']
        R = {"E": E, "cash_E": cash, "cash_src": csrc, "offerings": [{k: o.get(k) for k in ("filed", "shares", "net", "gross", "url")} for o in offs],
             "cash": (cash or 0) + net_after_E if cash is not None else None, "debt": debt, "debt_base": base, "royalty_liab": roy,
             "debt_src": dsrc, "royalty_src": rsrc, "cover_shares": sh, "cover_date": shd, "splits": spl, "basic_shares": basic, "cik": cik}
        res[t] = R
        inp = r.get("inputs") or {}; old_bs = inp.get("bs_date") or "0000"; px = r.get("price")
        fd = inp.get("fd_shares_m")
        # ---- shares (only from a recent SEC cover count)
        recent_cover = bool(shd and shd >= (TODAY - dt.timedelta(days=200)).isoformat())
        if basic and fd and px and recent_cover:
            ov = fd * 1e6 / basic
            ys = [e for e in split_evidence(t, F, ov) if e["url"].startswith("Yahoo") and e["date"] >= "2026-01-01"] if ov > 1.6 else []
            if 0.97 <= ov <= 1.6: pass                                   # curated fully-diluted overlay is plausible: keep
            elif ov > 1.6 and ys and 0.8 <= fd * 1e6 / ys[-1]["ratio"] / basic <= 1.6:   # an unapplied reverse split, confirmed by the price feed
                new = round(fd / ys[-1]["ratio"], 4)
                changes.append({"t": t, "field": "fd_shares_m", "old": fd, "new": new, "why": f"1-for-{ys[-1]['ratio']:g} reverse split ({ys[-1]['date']}) not applied; SEC cover {basic/1e6:.1f}M shares ({shd})", "src": ys[-1]["url"] + f"; 10-Q cover CIK {cik}"})
                if not DRY: inp["fd_shares_m"] = new; r["mc"] = px * new * 1e6
            elif ov > 1.6:
                flags.append({"t": t, "check": "shares", "detail": f"our fully-diluted count {fd:.1f}M is {ov:.1f}x the SEC basic count {basic/1e6:.1f}M ({shd}); possible unapplied split or stale count"})
            elif 1 / ov <= 1.6:                                            # SEC basic count above ours by up to 60%: offerings, conversions
                if 1 / ov > 1.05:
                    new = round(basic / 1e6, 4)
                    changes.append({"t": t, "field": "fd_shares_m", "old": fd, "new": new, "why": f"SEC cover count {basic/1e6:.1f}M basic ({shd})" + (f" incl. {sh_after_cover/1e6:.1f}M sold after it" if sh_after_cover else "") + " exceeds our fully-diluted count", "src": (offs[-1]["url"] if sh_after_cover else f"10-Q cover CIK {cik}")})
                    if not DRY: inp["fd_shares_m"] = new; r["mc"] = px * new * 1e6
            else:
                flags.append({"t": t, "check": "shares", "detail": f"SEC basic count {basic/1e6:.1f}M is {1/ov:.1f}x our {fd:.1f}M ({shd}); ADS ratio or a large issuance - check"})
        # ---- cash: same date as the shares
        if R["cash"] is not None:
            old = r.get("cash") or 0; new = R["cash"]; idate = str(inp.get("date") or "0000")[:10]
            newer = E > old_bs
            unseen = bool(offs) and parsed_ok and all(o["filed"] > idate for o in offs)   # offerings our curated inputs predate
            d = (new / old - 1) if old else None
            if unseen and (d is None or (d > -0.1 and abs(d) > 0.01)):
                why = f"SEC {E} ${R['cash_E']/1e6:.0f}M + ${net_after_E/1e6:.0f}M net from {len(offs)} offering(s) after it (our inputs of {idate} predate them)"
                changes.append({"t": t, "field": "cash", "old": old, "new": new, "why": why, "src": offs[-1]["url"]})
                if not DRY: r["cash_prev"] = old; r["cash"] = new; inp["bs_date"] = max(old_bs, E); inp["src_bal"] = "SEC XBRL + prospectus (balance_refresh)"
            elif newer and not offs and d is not None and abs(d) > 0.05 and abs(d) <= 0.4:
                changes.append({"t": t, "field": "cash", "old": old, "new": new, "why": f"SEC balance sheet {E} (newer than our {old_bs})", "src": f"companyfacts CIK {cik}"})
                if not DRY: r["cash_prev"] = old; r["cash"] = new; inp["bs_date"] = E; inp["src_bal"] = "SEC XBRL (balance_refresh)"
            elif old and d is not None and abs(d) > 0.25:
                flags.append({"t": t, "check": "cash", "detail": f"our cash ${old/1e6:.0f}M vs SEC ${R['cash_E']/1e6:.0f}M at {E}" + (f" + ${net_after_E/1e6:.0f}M from offerings after it" if offs else "") + ("; our inputs may include a pro forma raise" if inp.get("events") else "")})
        # ---- debt: increases only (missed obligations); decreases and doublings are flagged
        old = r.get("debt") or 0
        if E >= old_bs and debt is not None and abs(debt - old) > max(0.1 * max(old, debt), 5e6):
            why = f"SEC {E}: debt ${base/1e6:.0f}M ({', '.join(dsrc) or 'none tagged'})" + (f" + royalty-financing liability ${roy/1e6:.0f}M ({', '.join(rsrc)})" if roy else "")
            # a hand-checked debt figure (debt_note, reviewed after this balance sheet) wins: e.g. IAM's notes converted at its IPO
            hand = bool(r.get("debt_note")) and str(r.get("inputs_reviewed") or "") > E
            if hand: pass
            elif debt > old and (roy > 0 or old == 0 or debt <= 2 * old):
                changes.append({"t": t, "field": "debt", "old": old, "new": debt, "why": why, "src": f"companyfacts CIK {cik}"})
                if not DRY: r["debt"] = debt
            elif debt > 0:   # nothing tagged at all says nothing (custom tags); a tagged figure that disagrees is worth a look
                flags.append({"t": t, "check": "debt", "detail": f"our debt ${old/1e6:.0f}M vs SEC-tagged ${debt/1e6:.0f}M at {E}; check the 10-Q"})
        if not DRY:
            r["inputs"] = inp
            if r.get("cash") and r.get("mc"): r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
            if r.get("ev") is not None and r.get("mc"): r["ev"] = r["mc"] + (r.get("debt") or 0) - (r.get("cash") or 0)
        if (i + 1) % 50 == 0: print(f"  {i+1}/{len(D)}", flush=True)
    if ONLY and "--recent" in sys.argv and prev:   # partial run: keep the other companies' rows and flags
        res = dict(prev.get("rows", {}), **res); flags = [f for f in prev.get("flags", []) if f["t"] not in ONLY] + flags
        PC0 = json.load(open(ROOT / "data/balance-changes.json")).get("changes", []) if (ROOT / "data/balance-changes.json").exists() else []
        changes = PC0 + changes
    out = {"built": TODAY.isoformat(), "n": len(res), "skipped": skipped, "flags": flags, "rows": res}
    json.dump(out, open(ROOT / "data/balance.json", "w"), ensure_ascii=False, separators=(",", ":"))
    json.dump({"built": TODAY.isoformat(), "changes": changes}, open(ROOT / "data/balance-changes.json", "w"), ensure_ascii=False, indent=0)
    if not DRY: json.dump(D, open(ROOT / "data/data.json", "w"), ensure_ascii=False)
    big = [c for c in changes if c["old"] and abs(c["new"] / c["old"] - 1) > 0.25 or not c["old"]]
    print(f"balance: {len(res)} companies read, {len(skipped)} skipped, {len(changes)} changes ({len(big)} >25%), {len(flags)} flags" + (" [dry run]" if DRY else ""))


if __name__ == "__main__": main()
