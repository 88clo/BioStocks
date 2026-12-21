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
Backfill (automatic, `--seed-missing`, run by the workflow after the Yahoo seed step): every ticker that still has NO
stored history gets 2 years of daily bars (the free plan's limit) from the per-ticker bars endpoint: 1 request per ticker,
13 s apart, at most 350 a run. The first night after Dec 19 2026 that is ~370 tickers (~80 min, over two nights); after
that only newly added tickers. 2 years of history leaves 3-year returns blank for those names. Tickers Massive has no
data for are retried after 30 days.
Writes data/massive-status.json. Run: MASSIVE_API_KEY=... python3 scripts/fetch_massive.py [YYYY-MM-DD ...] [--seed-missing]"""
import json, os, sys, time, pathlib, datetime as dt, urllib.request, urllib.parse, urllib.error
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York")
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
    # Dec 21 2026: start from where the store as a whole stops, not just XBI (a Yahoo run cut short on Dec 19 left XBI and 9
    # names a session ahead of 121 others, which would never have been filled). Names 30+ days behind are treated as halted.
    ends = sorted(e for e in (max(b) for t in ALL if (b := fp.load(t))) if e >= (last - dt.timedelta(days=30)).isoformat())
    if ends: last = min(last, dt.date.fromisoformat(ends[len(ends) // 20]))
    args = [a for a in sys.argv[1:] if len(a) == 10 and a[4] == "-" and a[7] == "-"]   # explicit YYYY-MM-DD dates
    if args: dates = [dt.date.fromisoformat(a) for a in args]
    else:
        dates, d = [], last + dt.timedelta(days=1)
        while d <= now.date():
            if d.weekday() < 5 and ready(d, now): dates.append(d)
            d += dt.timedelta(days=1)
        dates = dates[-10:]
    touched = set()
    if "--seed-missing" in sys.argv:
        frm = (now.date() - dt.timedelta(days=729)).isoformat(); to = now.date().isoformat()
        def none_recent(t):
            try: return (now - dt.datetime.fromisoformat((META.get(t) or {})["massive_none"])).days < 30
            except Exception: return False
        missing = [t for t in ALL if not fp.load(t) and not none_recent(t)]
        st.update(seed_missing=len(missing), seeded=0, seed_none=[])
        for t in missing[:350]:
            try:
                res = call(f"/v2/aggs/ticker/{urllib.parse.quote(fp.ALIAS.get(t, t))}/range/1/day/{frm}/{to}", adjusted="true", sort="asc", limit=50000).get("results") or []
            except Fail as e:
                if any(c in str(e) for c in ("401", "403")): st["error"] = str(e); break   # key or plan problem: stop
                res = []
            bars = {}
            for r in res:   # t = start of the day in ET (ms); adjusted=true: earlier bars already reflect later splits
                if r.get("c") and r.get("t"):
                    c = float(fp.fmt(r["c"])); bars[dt.datetime.fromtimestamp(r["t"] / 1000, ET).date().isoformat()] = (c, c, int(r["v"]) if r.get("v") else None)
            if bars:
                fp.save(t, bars); META[t] = {"at": nowi, "src": "massive-seed"}; touched.add(t); st["seeded"] += 1
            else:
                META[t] = dict(META.get(t) or {}, massive_none=nowi); st["seed_none"].append(t)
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
    if "--seed-missing" in sys.argv:   # keep the nightly-closes status from the earlier step; add the backfill under "seed"
        prev = fp.J(STATUS, {}) or {}
        prev["seed"] = {k: st.get(k) for k in ("run_at", "seed_missing", "seeded", "error")} | {"none": len(st.get("seed_none") or [])}
        json.dump(prev, open(STATUS, "w"), indent=1)
        print(f"massive backfill: {st.get('seeded')} of {st.get('seed_missing')} tickers without history seeded (2 years); "
              f"{len(st.get('seed_none') or [])} with no data; error: {st['error']}")
        return 1 if st["error"] else 0
    json.dump(st, open(STATUS, "w"), indent=1)
    print(f"massive: dates {st['dates']} holidays {st['holidays']}; {st['updated']} tickers updated; splits {st['splits']}; "
          f"{st['skipped_no_history']} symbols without stored history; error: {st['error']}")
    return 1 if st["error"] else 0

if __name__ == "__main__":
    sys.exit(main())
