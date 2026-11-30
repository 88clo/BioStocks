"""What actually happened around each recent deal -> data/deal-history.json rows gain "news":
  at:    press-release headlines filed from 5 days before pricing to the pricing day (why the company raised),
  after: headlines filed in the 90 days after (what moved the stock since), each with its date,
  big:   the largest one-day move vs nothing (date, move) in the 90 days after pricing, from cache/prices.
Deals priced since Sep 1 2026 only. SEC EDGAR with an honest user agent; results cached in cache/8k.
Run weekly after deal_history.py."""
import json, re, pathlib, datetime as dt, time, html, urllib.request
root = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BioStocks research dashboard (88clo) contact@example.com"}
CIK = {v["ticker"]: v["cik_str"] for v in json.load(open(root / "cache/13dg/company_tickers.json")).values()}
def get(url):
    for k in range(3):
        try:
            time.sleep(0.12); return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25).read().decode("utf-8", "ignore")
        except Exception as e:
            if "404" in str(e): return None
            time.sleep(1.5)
    return None
def filings(t):
    cik = CIK.get(t)
    if not cik: return []
    f = root / f"cache/8k/sub_{cik}.json"
    if not f.exists() or time.time() - f.stat().st_mtime > 86400 * 3:
        s = get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
        if s: f.write_text(s)
    try: rc = json.load(open(f))["filings"]["recent"]
    except Exception: return []
    return [{"cik": cik, "acc": rc["accessionNumber"][i], "date": rc["filingDate"][i], "items": (rc.get("items") or [""] * len(rc["form"]))[i] or ""} for i in range(len(rc["form"])) if rc["form"][i] in ("8-K", "6-K")]
def headline(f):
    a = f["acc"].replace("-", ""); cf = root / f"cache/8k/{a}.json"
    if cf.exists():
        try: return json.load(open(cf)).get("title", "")
        except Exception: pass
    base = f"https://www.sec.gov/Archives/edgar/data/{int(f['cik'])}/{a}/"; title = ""
    idx = get(base + "index.json")
    if idx:
        files = [x["name"] for x in json.loads(idx)["directory"]["item"]]
        ex = [x for x in files if re.search(r"ex-?99|ex99|press", x, re.I) and x.lower().endswith((".htm", ".html", ".txt"))]
        if ex:
            doc = get(base + ex[0]) or ""
            txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", doc)))).strip()
            title = re.split(r" [—–] | -- ", txt[:400])[0][:200]
    json.dump({"title": title, "date": f["date"], "url": base, "v2": 1}, open(cf, "w")); return title
def series(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]
        return [(dt.datetime.fromtimestamp(a, dt.timezone.utc).date(), c) for a, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c]
    except Exception: return []
SKIP = re.compile(r"presentation|forward[- ]looking|webinar|fireside|conference call|pric(ing|es)|proposed .*offering|underwritten|closes? .*offering|announces? .*offering|registered direct|private placement|inducement|annual meeting|exhibit 99|^\W*$", re.I)
P = root / "data/deal-history.json"; D = json.load(open(P)); n = 0
for r in D["rows"]:
    if r["date"] < "2026-09-01": continue
    d0 = dt.date.fromisoformat(r["date"]); F = filings(r["t"]); at, after = [], []
    for f in F:
        fd = dt.date.fromisoformat(f["date"])
        if not (d0 - dt.timedelta(days=5) <= fd <= d0 + dt.timedelta(days=90)): continue
        if not re.search(r"7\.01|8\.01|2\.02", f["items"]): continue
        h = headline(f).strip()
        if not h or SKIP.search(h): continue
        (at if fd <= d0 else after).append({"d": f["date"], "h": h[:180]})
    S = series(r["t"]); big = None
    w = [(S[i][0], S[i][1] / S[i - 1][1] - 1) for i in range(1, len(S)) if d0 < S[i][0] <= d0 + dt.timedelta(days=130)]
    if w:
        bd, br = max(w, key=lambda x: abs(x[1])); big = {"d": bd.isoformat(), "r": round(br, 4)}
    r["news"] = {"at": sorted(at, key=lambda x: x["d"])[-2:], "after": sorted(after, key=lambda x: x["d"])[:4], "big": big}; n += 1
json.dump(D, open(P, "w"), separators=(",", ":"))
print("deal news for", n, "deals")
