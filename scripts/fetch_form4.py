"""Insider buying and selling from SEC Form 4 (Dec 17 2026) -> data/insiders.json.
For every covered company: Form 4 / 4/A filings in the last 12 months (from the company's EDGAR submissions list), each
filing's XML parsed for non-derivative open-market transactions only: code P (buy) and S (sale). Option exercises, awards,
tax withholding and gifts (M, A, F, G, ...) are left out. A sale counts as a 10b5-1 plan sale when the filing ticks the
10b5-1 box (aff10b5One) or the transaction's footnote mentions 10b5-1.
Per company: top 5 buys and sales by value, 6- and 12-month totals and counts, the share of sale value under a plan, and the
last transaction date. Raw XML is cached in cache/form4/ (re-runs only fetch new filings). Honest UA, ~8 requests/s.
Run: python3 scripts/fetch_form4.py [TICKER ...]"""
import json, re, sys, time, pathlib, threading, datetime as dt, urllib.request, concurrent.futures as cf
import xml.etree.ElementTree as ET
root = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BioStocks research dashboard (88clo) contact@example.com"}
C4 = root / "cache/form4"; C4.mkdir(parents=True, exist_ok=True)
C8 = root / "cache/8k"; C8.mkdir(parents=True, exist_ok=True)
CIK = {v["ticker"]: v["cik_str"] for v in json.load(open(root / "cache/13dg/company_tickers.json")).values()}
TODAY = dt.date.today(); D12 = (TODAY - dt.timedelta(days=365)).isoformat(); D6 = (TODAY - dt.timedelta(days=182)).isoformat()
_lock = threading.Lock(); _last = [0.0]
def get(url):
    for k in range(4):
        with _lock:                                   # global pace: at most ~8 requests a second
            w = _last[0] + 0.125 - time.time()
            if w > 0: time.sleep(w)
            _last[0] = time.time()
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode("utf-8", "ignore")
        except Exception as e:
            if "404" in str(e): return None
            time.sleep(2 + 3 * k)
    return None
def submissions(cik):
    f = C8 / f"sub_{cik}.json"
    if not f.exists() or time.time() - f.stat().st_mtime > 86400 * 3:
        s = get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
        if s: f.write_text(s)
    try: return json.load(open(f))["filings"]["recent"]
    except Exception: return None
def form4s(cik):
    rc = submissions(cik)
    if not rc: return []
    out = []
    for i, fm in enumerate(rc["form"]):
        if fm not in ("4", "4/A") or rc["filingDate"][i] < D12: continue
        doc = rc["primaryDocument"][i] or ""
        doc = doc.split("/")[-1]                      # 'xslF345X05/wk-form4.xml' -> raw 'wk-form4.xml'
        if not doc.lower().endswith(".xml"): continue
        out.append({"acc": rc["accessionNumber"][i], "date": rc["filingDate"][i], "doc": doc, "form": fm})
    return out
def xml_of(cik, f):
    a = f["acc"].replace("-", ""); p = C4 / f"{a}.xml"
    if p.exists(): return p.read_text()
    x = get(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/{f['doc']}")
    if x: p.write_text(x)
    return x
def tx(t, k):
    e = t.find(k); return (e.text or "").strip() if e is not None and e.text else ""
def parse(x, cik):
    try: r = ET.fromstring(x)
    except Exception: return None
    ic = tx(r, "issuer/issuerCik").lstrip("0")
    if ic and ic != str(int(cik)): return []           # the company filed as an owner of someone else's stock
    owners = []
    for o in r.findall("reportingOwner"):
        nm = tx(o, "reportingOwnerId/rptOwnerName")
        rel = o.find("reportingOwnerRelationship"); roles = []
        if rel is not None:
            yes = lambda k: tx(rel, k).lower() in ("1", "true")
            if yes("isOfficer"): roles.append(tx(rel, "officerTitle") or "Officer")
            if yes("isDirector"): roles.append("Director")
            if yes("isTenPercentOwner"): roles.append("10% owner")
            if yes("isOther"): roles.append(tx(rel, "otherText") or "Other")
        owners.append((nm, ", ".join(roles)))
    who = "; ".join(o[0] for o in owners[:2]) + (" +%d" % (len(owners) - 2) if len(owners) > 2 else "")
    role = owners[0][1] if owners else ""
    plan_box = tx(r, "aff10b5One").lower() in ("1", "true")
    fn = {f.get("id"): (f.text or "") for f in r.iter("footnote")}
    out = []
    for t in r.findall("nonDerivativeTable/nonDerivativeTransaction"):
        code = tx(t, "transactionCoding/transactionCode")
        if code not in ("P", "S"): continue
        try:
            sh = float(tx(t, "transactionAmounts/transactionShares/value") or 0)
            px = float(tx(t, "transactionAmounts/transactionPricePerShare/value") or 0)
        except ValueError: continue
        ids = [e.get("id") for e in t.iter() if e.tag == "footnoteId"]
        plan = plan_box or any("10b5-1" in fn.get(i, "") for i in ids)
        out.append({"d": tx(t, "transactionDate/value")[:10], "who": who, "role": role, "code": code, "sh": round(sh), "px": round(px, 4), "usd": round(sh * px), "plan": plan})
    return out
def closes(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]
        return sorted((dt.datetime.fromtimestamp(a, dt.timezone.utc).date().isoformat(), c) for a, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c)
    except Exception: return []
def near_close(P, d):
    c = None
    for dd, v in P:
        if dd > d: break
        c = v
    return c
ALIAS = {"ACHV": "QUIT"}  # Achieve now trades as QUIT on EDGAR
def company(t):
    cik = CIK.get(t) or CIK.get(ALIAS.get(t, ""))
    if not cik: return t, None, "no CIK"
    fs = form4s(cik); txs = []; bad = 0
    for f in fs:
        x = xml_of(cik, f)
        if not x: bad += 1; continue
        p = parse(x, cik)
        if p is None: bad += 1; continue
        for z in p: z["url"] = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{f['acc'].replace('-', '')}/"
        txs += p
    # filer typos: a price far from that day's close (e.g. the total value typed as the price) is checked against the price
    # cache; total/shares is used when that fits the close, else the line's dollar value is dropped from the totals
    P = closes(t)
    for z in txs:
        c = near_close(P, z["d"])
        if c and z["px"] and not (c / 3 <= z["px"] <= c * 3):
            alt = z["px"] / z["sh"] if z["sh"] else 0
            if alt and c / 3 <= alt <= c * 3: z["px"] = round(alt, 4); z["usd"] = round(alt * z["sh"])
            else: z["px"] = None; z["usd"] = 0
        elif not c and z["px"] and z["px"] > 5000: z["px"] = None; z["usd"] = 0
    # 4/A amendments can repeat the original's lines; drop exact duplicates
    seen, T = set(), []
    for z in txs:
        k = (z["d"], z["who"], z["code"], z["sh"], z["px"])
        if k in seen: continue
        seen.add(k); T.append(z)
    B = [z for z in T if z["code"] == "P" and z["d"] >= D12]; S = [z for z in T if z["code"] == "S" and z["d"] >= D12]
    s6 = lambda L: sum(z["usd"] for z in L if z["d"] >= D6)
    n6 = lambda L: sum(1 for z in L if z["d"] >= D6)
    su = sum(z["usd"] for z in S)
    top = lambda L: [{k: z[k] for k in ("d", "who", "role", "sh", "px", "usd")} for z in sorted(L, key=lambda z: -z["usd"])[:5]]
    row = {"buys": top(B), "sells": top(S), "buy_usd_6m": s6(B), "sell_usd_6m": s6(S), "n_buy_6m": n6(B), "n_sell_6m": n6(S),
           "buy_usd_12m": sum(z["usd"] for z in B), "sell_usd_12m": su,
           "plan_share": round(sum(z["usd"] for z in S if z["plan"]) / su, 2) if su else None,
           "last": max([z["d"] for z in B + S], default=None), "n_forms": len(fs),
           "url": f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={int(cik):010d}&type=4&dateb=&owner=include&count=40"}
    return t, row, (f"{bad} unreadable" if bad else "")
if __name__ == "__main__":
    D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive"]
    ts = sys.argv[1:] or sorted({r["ticker"] for r in D})
    out = root / "data/insiders.json"
    prev = json.load(open(out)).get("rows", {}) if out.exists() and sys.argv[1:] else {}
    rows, probs = dict(prev), {}
    with cf.ThreadPoolExecutor(4) as ex:
        for i, (t, row, msg) in enumerate(ex.map(company, ts)):
            if row is not None: rows[t] = row
            if msg: probs[t] = msg
            if i % 50 == 0: print(f"  {i}/{len(ts)}", flush=True)
    json.dump({"asof": TODAY.isoformat(), "window": "12m", "rows": rows}, open(out, "w"), ensure_ascii=False, separators=(",", ":"))
    anyf = sum(1 for r in rows.values() if r["n_forms"]); act = sum(1 for r in rows.values() if r["buys"] or r["sells"])
    print(f"insiders: {len(rows)} companies, {anyf} with a Form 4 in 12m, {act} with open-market buys or sales; problems {len(probs)}: {dict(list(probs.items())[:10])}")
