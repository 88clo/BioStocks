"""Tax losses for the rNPV (Dec 18 2026, v2): data/nol.json.

For each covered company, in order of preference:
  1. nol (src "10-K text"): the federal net operating loss carryforward stated in the latest 10-K's tax note (read from the
     filing's text; federal only, state NOLs are excluded);
  2. nol (src "10-K XBRL"): us-gaap OperatingLossCarryforwards for the latest period end (can mix federal and state when the
     filer tags them together, so an upper bound);
  3. deficit (src "est"): the latest accumulated deficit; the model estimates NOLs as 70% of it (stock comp, Sec. 174 R&D
     capitalisation and past Sec. 382 limits usually leave NOLs below the deficit).
Section 382 (ownership change): the 10-K's tax note is scanned for language saying an ownership change HAS occurred (not the
boilerplate "may be limited"). Such names get limited=true, plus annual_limit ($/yr) when the filing states one. The DCF then
caps the yearly use of these pre-existing NOLs at annual_limit, or haircuts the balance by dcf-assumptions
nol_382_haircut when no limit is disclosed. Losses the model itself generates are not capped.
Foreign filers (20-F, IFRS) usually have neither tag nor a US tax note; they get no NOL credit.
The 10-K excerpt is cached (cache/tax/<ticker>.json keyed by accession), so a rerun only downloads new 10-Ks: weekly.py runs
this every week and it costs ~1 small request per company unless a new annual report was filed.
Run: python3 scripts/fetch_nols.py [TICKER ...]   (first run ~15 minutes: one 10-K download per company)
"""
import json, pathlib, re, sys, time, html, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BioStocks research admin@example.com"}
TAXC = ROOT / "cache" / "tax"
TAXC.mkdir(parents=True, exist_ok=True)


def get(url, raw=False):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as f:
                b = f.read()
                return b.decode("utf-8", "ignore") if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 + 2 * i)
        except Exception:
            time.sleep(2 + 2 * i)
    return None


def latest(js, sign=None):
    if not js:
        return None
    rows = [x for u in js.get("units", {}).values() for x in u if x.get("form", "").startswith(("10-K", "10-Q", "20-F"))]
    if sign == "neg":
        rows = [x for x in rows if x["val"] < 0]
    if not rows:
        return None
    end = max(x["end"] for x in rows)
    v = [x["val"] for x in rows if x["end"] == end]
    return {"val": max(v, key=abs), "end": end}


MULT = {"thousand": 1e3, "million": 1e6, "billion": 1e9}
AMT = r"\$\s?([\d,]+(?:\.\d+)?)\s*(thousand|million|billion)?"


def amount(m, scale):
    v = float(m.group(1).replace(",", ""))
    u = m.group(2)
    return v * (MULT[u.lower()] if u else scale)


def text_of(doc):
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", doc)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s)


def excerpt(txt):
    """Keep only sentences about NOLs and Section 382 (what we parse); small enough to cache."""
    keep = []
    txt = re.sub(r"\bU\.S\.", "US", txt).replace("approximatel y", "approximately").replace("approx imately", "approximately")
    S = r"(?:[^.]|\.(?=\d)|\.(?=\w\.))"  # a sentence character: not a full stop, unless inside a number or an abbreviation
    for m in re.finditer(S + r"{0,600}(net operating loss|Section 382|ownership change)" + S + r"{0,600}\.", txt, re.I):
        keep.append(m.group(0).strip())
    seen, out = set(), []
    for k in keep:
        if k not in seen:
            seen.add(k); out.append(k)
    return out[:80]


# scale: filings state "$ in thousands" for tables, but text amounts almost always carry their unit; bare numbers ≥1e5 are
# read as dollars, smaller bare numbers as thousands
def bare_scale(v):
    return 1 if v >= 1e6 else 1e3


FED = [
    r"federal (?:and state )?net operating loss(?:es)?(?: \(\w+\))?(?: carry-?\s?forwards?| carryovers?)?(?:, or NOLs,)?(?: for income tax purposes)?(?: of| totaling| totaled| aggregating| were| was| amounting to| in the amount of)?(?: approximately| about| \$)?\s*" + AMT,
    r"net operating loss(?:es)?(?: \(\w+\))?(?: carry-?\s?forwards?| carryovers?)?(?: available)?(?: for| to offset)? (?:US )?federal (?:income tax purposes|taxable income)?(?: of| totaling| were| was)?(?: approximately| about)?\s*" + AMT,
    r"(?:had|has|have) (?:approximately |about )?" + AMT + r" (?:of|in) (?:US |gross )?federal net operating loss",
    # generic, unit required (so table cells are not read): "federal [and state] [gross] NOL carryforwards ... of $568.2 million [and $100.7 million, respectively]"
    r"federal\b[^$.]{0,140}?(?:net operating loss|NOLs?\b)[^$]{0,140}?\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion)",
    r"(?:net operating loss|NOLs?\b)[^$]{0,100}?federal[^$]{0,80}?\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion)",
    r"\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion) (?:of|in) (?:US |gross )?federal net operating loss",
]
# Sec. 382: only language that says an ownership change HAS happened counts (boilerplate "may be limited" does not)
POS382 = re.compile(r"determined that (?:the Company |we |it )?(?:had |has )?(?:experienced|underwent|undergone)[^.]{0,40}ownership changes?"
                    r"|determined that (?:the )?ownership changes? (?:had |have |has )?occurred"
                    r"|(?:we|company|it) (?:have|has|had) (?:previously |historically )?(?:experienced|undergone) (?:one or more |several |multiple |an |two |three )?ownership changes?"
                    r"|(?:prior|previous|historical) [^.]{0,120}ownership changes? (?:had|has|have) occurred|ownership changes? (?:had|has|have) occurred (?:on|in|as of) "
                    r"|(?:will|would) expire unused (?:due to|as a result of) (?:the |such )?ownership changes?|not (?:be able to be )?utilized due to ownership change"
                    r"|historical ownership changes|resulted in a portion of [^.]{0,60}subject to an annual limitation", re.I)
NEG382 = re.compile(r"\bno (?:qualified )?ownership change|did not (?:have|experience|undergo)[^.]{0,30}ownership|not (?:experienced|undergone)[^.]{0,20}ownership", re.I)
HEDGE = re.compile(r"\b(if|may|could|might|possible|possibly|whether|to the extent|in the event)\b", re.I)
REFLECT = re.compile(r"(excluded|removed|reflected|not included)[^.]{0,80}deferred tax|deferred tax[^.]{0,80}(exclude|reflect)|(?:will|would) expire unused", re.I)
LIMIT = re.compile(r"(?:annual|yearly) limitation (?:of|is|was|on [^$]{0,40}of|will be) (?:approximately |about )?" + AMT + r"|limited to (?:approximately |about )?" + AMT + r" (?:per year|annually|each year|per annum)", re.I)
EXPIRE = re.compile(r"(?:" + AMT + r"[^.]{0,80}(?:will|would) expire unused|(?:reduced|wrote off|written off|derecogni[sz]ed|removed)[^.]{0,60}(?:net operating loss|NOL)[^.]{0,60}" + AMT + r")", re.I)


def parse(sents):
    out = {}
    for s in sents:
        if "nol" in out:
            break
        if not re.search(r"federal", s, re.I) or re.search(r"provision|deferred tax assets?\b[^.]{0,40}(?:are|consist|:)|tax assets:|\bcurrent\b[^.]{0,20}federal \$|in thousands\)?:|decrease|reduction|expire unused|written off|subject to (?:the|an|a)[^.]{0,30}limitation|permanently limited", s, re.I):
            continue
        s = s.replace("approx imately", "approximately").replace("approximatel y", "approximately")
        for p in FED:
            m = re.search(p, s, re.I)
            if m:
                v = float(m.group(1).replace(",", ""))
                u = m.group(2)
                if not u and not re.search(r"in thousands", s, re.I):
                    continue  # a bare number with no unit is usually a table cell: skip rather than guess the scale
                val = v * (MULT[u.lower()] if u else 1e3)
                # "...of $7.7 million will expire 2035-2037 and approximately $649.5 million may be carried forward indefinitely"
                m2 = re.search(r"expir[^$]{0,80}and (?:approximately |about )?\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion)[^.]{0,60}(?:indefinite|no expiration|do not expire|does not expire)", s[m.end():], re.I)
                if m2:
                    val += float(m2.group(1).replace(",", "")) * MULT[m2.group(2).lower()]
                if 1e5 <= val <= 5e10:
                    out["nol"] = val; out["nol_sent"] = s[:300]
                break
    for s in sents:
        m = POS382.search(s)
        if not m or NEG382.search(s[max(0, m.start() - 40):m.end()]):
            continue
        if re.search(r"\b(if|whether|to the extent)\b[^.]{0,12}$", s[max(0, m.start() - 20):m.start()], re.I):
            continue
        if HEDGE.search(s[max(0, m.start() - 80):m.start()]) and not re.search(r"determined|completed|performed|prior analyses", s, re.I):
            continue
        out["limited"] = True; out.setdefault("why382", s[:300])
        lm = LIMIT.search(s)
        if lm:
            g = lm.groups()
            v, u = (g[0], g[1]) if g[0] else (g[2], g[3])
            val = float(v.replace(",", "")) * (MULT[u.lower()] if u else bare_scale(float(v.replace(",", ""))))
            if val > 0:
                out["annual_limit"] = min(out.get("annual_limit", 1e18), val)
    if out.get("limited") and any(REFLECT.search(s) for s in sents):
        out["reflected"] = True  # the filing says NOLs that will expire unused were already removed from the disclosed balance
    return out


def tenk(cik):
    sub = get(f"https://data.sec.gov/submissions/CIK{cik}.json")
    if not sub:
        return None
    r = sub["filings"]["recent"]
    for i, f in enumerate(r["form"]):
        if f in ("10-K", "10-K/A", "10-KT"):
            if f == "10-K/A":
                continue
            return {"acc": r["accessionNumber"][i], "doc": r["primaryDocument"][i], "date": r["filingDate"][i]}
    return None


def tax_note(t, cik, k=None):
    k = k or tenk(cik)
    if not k:
        return None
    cf = TAXC / f"{t}.json"
    if cf.exists():
        c = json.load(open(cf))
        if c.get("acc") == k["acc"] and c.get("v") == 3:
            return c
    url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{k['acc'].replace('-', '')}/{k['doc']}"
    doc = get(url, raw=True)
    if not doc:
        return None
    c = dict(k, v=3, url=url, sents=excerpt(text_of(doc)))
    json.dump(c, open(cf, "w"))
    return c


def fallback(rec):
    """Pick the NOL in order: 10-K text (already set), XBRL, 70% of the deficit (the model applies the 70%)."""
    if rec.get("src") == "10-K text":
        return rec
    rec.pop("nol", None)
    if rec.get("xbrl_nol"):
        rec.update(nol=rec["xbrl_nol"], end=rec["xbrl_end"], src="10-K XBRL")
    elif rec.get("deficit"):
        rec.update(end=rec["deficit_end"], src="est")
    return rec


PREV = json.load(open(ROOT / "data" / "nol.json")) if (ROOT / "data" / "nol.json").exists() else {}


def one(item):
    t, cik = item
    rec = {}
    # Dec 28 2026: a fresh container has no cache/tax, and re-reading every 10-K took over an hour. When data/nol.json already
    # holds the reading of this same 10-K (same filing date), keep it and refresh only the XBRL fallbacks below.
    try:
        k = tenk(cik)
    except Exception:
        k = None
    pv = PREV.get(t) or {}
    if k and pv.get("tenk") == k["date"] and not (TAXC / f"{t}.json").exists() and "--full" not in sys.argv:
        rec = {x: pv[x] for x in ("nol", "end", "src", "url", "limited", "why382", "annual_limit", "reflected", "tenk") if x in pv and (x != "src" or pv[x] == "10-K text")}
        if rec.get("src") != "10-K text":
            for x in ("nol", "end", "src", "url"): rec.pop(x, None)
        tn = None
    else:
        try:
            tn = tax_note(t, cik, k)
        except Exception as e:
            tn = None
    if tn:
        p = parse(tn["sents"])
        if tn["date"] >= "2024-01-01" and "nol" in p:
            rec = {"nol": p["nol"], "end": tn["date"], "src": "10-K text", "url": tn["url"]}
        if p.get("limited") and tn["date"] >= "2023-01-01":
            rec.update(limited=True, why382=p["why382"])
            if p.get("reflected"):
                rec["reflected"] = True
            if p.get("annual_limit"):
                rec["annual_limit"] = p["annual_limit"]
        rec["tenk"] = tn["date"]
    base = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/"
    # the XBRL NOL and the deficit are kept as fallbacks (so --reparse can fall back without the network)
    n = latest(get(base + "OperatingLossCarryforwards.json"))
    if n and n["val"] > 0 and n["end"] >= "2023-01-01":
        rec["xbrl_nol"] = n["val"]; rec["xbrl_end"] = n["end"]
    d = latest(get(base + "RetainedEarningsAccumulatedDeficit.json"), "neg")
    if d and d["end"] >= "2023-01-01":
        rec["deficit"] = -d["val"]; rec["deficit_end"] = d["end"]
    fallback(rec)
    return t, rec


def reparse():
    """No network: re-read the cached 10-K excerpts with the current patterns (after a regex fix) and update data/nol.json."""
    out = json.load(open(ROOT / "data" / "nol.json"))
    for t, rec in list(out.items()):
        f = TAXC / f"{t}.json"
        if not f.exists():
            continue
        tn = json.load(open(f)); p = parse(tn["sents"])
        for k in ("limited", "why382", "annual_limit", "reflected", "url"):
            rec.pop(k, None)
        if tn["date"] >= "2024-01-01" and "nol" in p:
            rec.update(nol=p["nol"], end=tn["date"], src="10-K text", url=tn["url"])
        else:
            if rec.get("src") == "10-K text":
                rec["src"] = None
            fallback(rec)
        if p.get("limited") and tn["date"] >= "2023-01-01":
            rec.update(limited=True, why382=p["why382"])
            if p.get("annual_limit"): rec["annual_limit"] = p["annual_limit"]
            if p.get("reflected"): rec["reflected"] = True
        out[t] = rec
    return out


def main():
    if "--reparse" in sys.argv:
        out = reparse(); json.dump(out, open(ROOT / "data" / "nol.json", "w"), indent=0, sort_keys=True); summary(out); return
    only = {a.upper() for a in sys.argv[1:]}
    tkf = ROOT / "cache" / "company_tickers.json"  # Dec 21 2026: fetch when missing (fresh checkouts have no cache)
    if not tkf.exists(): tkf.write_text(get("https://www.sec.gov/files/company_tickers.json", raw=True))
    tick = {v["ticker"].upper(): v["cik_str"] for v in json.load(open(tkf)).values()}
    D = json.load(open(ROOT / "data" / "data.json"))
    todo = [(r["ticker"], f"{int(tick[r['ticker'].upper()]):010d}") for r in D
            if "Acquired" not in (r.get("ta") or "") and r["ticker"].upper() in tick and (not only or r["ticker"].upper() in only)]
    old = json.load(open(ROOT / "data" / "nol.json")) if (ROOT / "data" / "nol.json").exists() else {}
    out = dict(old) if only else {}
    with ThreadPoolExecutor(4) as ex:  # SEC fair use: ~10 requests/second
        for t, rec in ex.map(one, todo):
            if rec.get("nol") or rec.get("deficit"):
                out[t] = rec
            elif t in old:  # nothing fetched (SEC unreachable or no new data): keep the last good record
                out[t] = old[t]
            else:
                out.pop(t, None)
    json.dump(out, open(ROOT / "data" / "nol.json", "w"), indent=0, sort_keys=True)
    summary(out)


def summary(out):
    v = out.values()
    print(len(out), "companies;", sum(x.get("src") == "10-K text" for x in v), "NOLs from 10-K text,",
          sum(x.get("src") == "10-K XBRL" for x in v), "from XBRL,", sum(x.get("src") == "est" for x in v), "estimated;",
          sum(bool(x.get("limited")) for x in v), "Sec. 382 limited (", sum(bool(x.get("annual_limit")) for x in v), "with a stated annual limit)")


if __name__ == "__main__":
    main()
