"""Nightly closes from Massive (formerly Polygon.io), Dec 19 2026. Run by .github/workflows/prices.yml on GitHub's servers.

One request returns every US stock's daily bar for a date ("grouped daily", free Basic plan, ready from 8:15 PM ET), plus
one request for that day's splits. So a normal night is 2 requests for all ~500 tickers, instead of one Yahoo request
per ticker. Appends to the committed store data/px (see fetch_prices.py), which the Claude runs then use.

- Only tickers that already have history in data/px get a bar (a one-bar history would look current but break 1-3y
  returns); fetch_prices.py seeds new tickers with 5 years from Yahoo.
- A split executed on the date rescales that ticker's earlier stored bars (prices / ratio, volume x ratio) and is
  recorded in data/px/_splits.json in Yahoo's format, so refresh_apply.py rescales the share count as it does for Yahoo.
- Missed sessions are filled, up to 10 per run; free plan: <= 5 requests a minute, so requests are 13 s apart.
- adjclose = close for Massive bars (split-adjusted, not dividend-adjusted; matters only for XBI/IBB, a few bp a year).
- The key comes from the MASSIVE_API_KEY environment variable (a GitHub Actions secret). It is never printed.
Seeding (manual, one-off): `--seed N` reads the last N sessions (free plan: up to ~500, 2 years; ~13 s each, so 500 takes
~110 min) and gives every ticker with NO stored history its bars from those sessions. Use only if Yahoo cannot seed them:
2 years of history leaves 3-year returns blank for those names.
Writes data/massive-status.json. Run: MASSIVE_API_KEY=... python3 scripts/fetch_massive.py [YYYY-MM-DD ...] [--seed N]"""
import json, os, sys, time, pathlib, datetime as dt, urllib.request, urllib.parse, urllib.error
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fetch_prices as fp
root = pathlib.Path(__file__).resolve().parents[1]
STATUS = root / "data/massive-status.json"
API = "https://api.massive.com"
KEY = os.environ.get("MASSIVE_API_KEY", "").strip()
GAP = 13.0
_last = [0.0]

class Fail(Exception): pass
def call(path, **params):
    """GET path with params; returns JSON. One retry after a 429 (65 s). Errors never include the key."""
    params["apiKey"] = KEY
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(2):
        wait = GAP - (time.time() - _last[0])
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "BioStocks-dashboard/1.0 (research script; low volume)"})
            with urllib.request.urlopen(req, timeout=60) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt == 0: time.sleep(65); continue
            raise Fail(f"HTTP {e.code} on {path}") from None
        except Exception as e:
            if attempt == 0: time.sleep(10); continue
            raise Fail(f"{type(e).__name__} on {path}") from None

def ready(d, now):
    """Massive has a session's grouped bars from 8:15 PM ET; use 01:30 UTC the next day (8:30 PM EST / 9:30 PM EDT)."""
    return now >= dt.datetime.combine(d + dt.timedelta(days=1), dt.time(1, 30), dt.timezone.utc)

def main():
    now = dt.datetime.now(dt.timezone.utc); nowi = now.isoformat(timespec="seconds")
    st = {"run_at": nowi, "dates": [], "holidays": [], "updated": 0, "splits": [], "skipped_no_history": 0, "error": None}
    if not KEY:
        st["error"] = "MASSIVE_API_KEY not set"; json.dump(st, open(STATUS, "w"), indent=1); print(st["error"]); return 0
    ALL = fp.tickers()
    sym = {fp.ALIAS.get(t, t): t for t in ALL}              # Massive symbols use dots (BRK.B), like our tickers
    SPL, META = fp.J(fp.SPLITS_F, {}), fp.J(fp.META_F, {})
    xb = fp.load("XBI"); last = dt.date.fromisoformat(max(xb)) if xb else now.date() - dt.timedelta(days=7)
    args = [a for a in sys.argv[1:] if len(a) == 10 and a[4] == "-" and a[7] == "-"]   # explicit YYYY-MM-DD dates
    if args: dates = [dt.date.fromisoformat(a) for a in args]
    else:
        dates, d = [], last + dt.timedelta(days=1)
        while d <= now.date():
            if d.weekday() < 5 and ready(d, now): dates.append(d)
            d += dt.timedelta(days=1)
        dates = dates[-10:]
    touched = set()
    if "--seed" in sys.argv:
        n = int(sys.argv[sys.argv.index("--seed") + 1]); seed, d = [], now.date()
        while len(seed) < n and d > now.date() - dt.timedelta(days=740):
            if d.weekday() < 5 and ready(d, now): seed.append(d)
            d -= dt.timedelta(days=1)
        missing = {t for t in ALL if not fp.load(t)}; acc = {}
        try:
            for d in sorted(seed):
                for r in call(f"/v2/aggs/grouped/locale/us/market/stocks/{d.isoformat()}", adjusted="true").get("results") or []:
                    t = sym.get(r.get("T"))
                    if t in missing and r.get("c"):
                        c = float(fp.fmt(r["c"])); acc.setdefault(t, {})[d.isoformat()] = (c, c, int(r["v"]) if r.get("v") else None)
        except Fail as e:
            st["error"] = str(e)
        for t, bars in acc.items():   # adjusted=true: earlier bars already reflect later splits
            fp.save(t, bars); META[t] = {"at": nowi, "src": "massive-seed"}; touched.add(t)
        st["seeded"] = len(acc); st["seed_sessions"] = len(seed)
        dates = []
    try:
        for d in dates:
            ds = d.isoformat()
            j = call(f"/v2/aggs/grouped/locale/us/market/stocks/{ds}", adjusted="true")
            res = j.get("results") or []
            if not res: st["holidays"].append(ds); continue
            sp = call("/stocks/v1/splits", execution_date=ds, limit=1000).get("results") or []
            splits = {s["ticker"]: s for s in sp if s.get("adjustment_type") in ("forward_split", "reverse_split") and s.get("split_from") and s.get("split_to")}
            ts = int(dt.datetime.combine(d, dt.time(14, 30), dt.timezone.utc).timestamp())
            for r in res:
                t = sym.get(r.get("T"))
                if not t or not r.get("c"): continue
                bars = fp.load(t)
                if not bars: st["skipped_no_history"] += 1; continue
                s = splits.get(r["T"])
                if s and str(ts) not in (SPL.get(t) or {}):
                    ratio = s["split_to"] / s["split_from"]
                    bars = {k: ((c / ratio, a / ratio, int(v * ratio) if v else v) if k < ds else (c, a, v)) for k, (c, a, v) in bars.items()}
                    SPL.setdefault(t, {})[str(ts)] = {"date": ts, "numerator": s["split_to"], "denominator": s["split_from"], "splitRatio": f"{s['split_to']}:{s['split_from']}"}
                    st["splits"].append([t, ds, f"{s['split_to']}:{s['split_from']}"])
                c = float(fp.fmt(r["c"])); bars[ds] = (c, c, int(r["v"]) if r.get("v") else None)
                fp.save(t, bars); touched.add(t)
                META[t] = {"at": nowi, "src": "massive"}
            st["dates"].append(ds)
    except Fail as e:
        st["error"] = str(e)
    st["updated"] = len(touched)
    json.dump(SPL, open(fp.SPLITS_F, "w"), separators=(",", ":"), sort_keys=True)
    json.dump(META, open(fp.META_F, "w"), separators=(",", ":"), sort_keys=True)
    json.dump(st, open(STATUS, "w"), indent=1)
    print(f"massive: dates {st['dates']} holidays {st['holidays']}; {st['updated']} tickers updated; splits {st['splits']}; "
          f"{st['skipped_no_history']} symbols without stored history; error: {st['error']}")
    return 1 if st["error"] else 0

if __name__ == "__main__":
    sys.exit(main())
