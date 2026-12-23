"""Daily price history for every ticker in the dashboard, from Yahoo's chart endpoint, fetched incrementally (Dec 18 2026).

Store (committed): data/px/<TICKER>.csv  (date,close,adjclose,volume; adjclose blank when equal to close)
                   data/px/_splits.json  (Yahoo split events per ticker)   data/px/_meta.json (when each ticker was fetched)
Working cache (git-ignored, what ~30 scripts read): cache/prices/<TICKER>.json in Yahoo's chart format, rebuilt from the
store on every run, so a fresh checkout has full history without touching the network.

Each run: restore the cache from the store -> probe XBI (one request; none if the store already has the latest
session, e.g. from fetch_massive.py) to learn the latest session -> fetch only tickers
whose stored history ends before that session (or whose last bar was stored before the close), asking Yahoo for just the
gap (5d / 1mo / 3mo / 6mo; 5y only for a ticker with no history). A split in the fetched window, or an older close that no
longer matches, means Yahoo re-based the history: that ticker alone is refetched in full. Tickers that return 404/empty
are left alone for a week. All requests go through scripts/yahoo.py (sequential, paced, stops at the first refusal).
Writes data/prices-status.json, which daily.py / weekly.py read before running anything derived from prices.

Run: python3 scripts/fetch_prices.py               (incremental)
     python3 scripts/fetch_prices.py TICKER ...    (just those)
     python3 scripts/fetch_prices.py --full [T..]  (refetch 5y; slow, use sparingly)
     python3 scripts/fetch_prices.py --restore     (rebuild cache/prices from the store only, no network)"""
import json, pathlib, sys, datetime as dt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from yahoo import get as yget, Blocked
root = pathlib.Path(__file__).resolve().parents[1]
cache = root / "cache" / "prices"; cache.mkdir(parents=True, exist_ok=True)
PX = root / "data" / "px"; PX.mkdir(parents=True, exist_ok=True)
SPLITS_F, META_F, STATUS_F = PX / "_splits.json", PX / "_meta.json", root / "data/prices-status.json"
ALIAS = {"ACHV": "QUIT"}  # Achieve Life Sciences renamed AchieveRx, trades as QUIT since Nov 2026 (rows keep the old ticker)
CLOSE_UTC = dt.time(21, 15)   # a bar is final once fetched after 4:15pm ET in winter (5:15pm in summer): safe both ways
DEAD_DAYS = 7

def tickers():
    t = {r["ticker"] for r in json.load(open(root/"data/data.json"))}
    t |= {r["ticker"] for r in json.load(open(root/"data/parked-data.json"))["rows"]}
    t |= set(json.load(open(root/"data/portfolio-baked.json")))
    t |= set(json.load(open(root/"data/priceq-baked.json"))["prices"])
    ipo = json.load(open(root/"data/ipo-data.json"))
    t |= {r["ticker"] for r in ipo.get("recent", []) + ipo.get("upcoming", []) if r.get("ticker")}
    t |= {"XBI", "IBB"}  # benchmarks: set_asof, the book mark and every vs-XBI measure need them (Dec 15 2026)
    try:  # Friends page (Dec 23 2026): friends' holdings we do not cover (e.g. NVO) and its comparison benchmarks (VOO)
        fr = json.load(open(root/"data/friends.json"))
        t |= {h for f in fr.get("friends", []) for h in f.get("holdings", [])}
        t |= set(fr.get("external") or {}) | {b["t"] for b in fr.get("benchmarks", [])}
    except Exception: pass
    return sorted(x for x in t if x)
def yq(tk): return ALIAS.get(tk, tk).replace(".", "-")
def J(p, d):
    try: return json.load(open(p))
    except Exception: return d

# ---- store <-> cache
def fmt(x): return "" if x is None else f"{x:.6g}"
def load(tk):
    """{date: (close, adjclose, volume)} from data/px/<tk>.csv"""
    f = PX / f"{tk}.csv"; out = {}
    if not f.exists(): return out
    for line in f.read_text().splitlines()[1:]:
        d, c, a, v = (line.split(",") + ["", "", ""])[:4]
        if not c: continue
        c = float(c); out[d] = (c, float(a) if a else c, int(float(v)) if v else None)
    return out
def save(tk, bars):
    rows = ["date,close,adjclose,volume"]
    for d in sorted(bars):
        c, a, v = bars[d]
        rows.append(f"{d},{fmt(c)},{'' if a is None or fmt(a) == fmt(c) else fmt(a)},{'' if v is None else int(v)}")
    (PX / f"{tk}.csv").write_text("\n".join(rows) + "\n")
def write_cache(tk, bars, splits):
    ds = sorted(bars)
    ts = [int(dt.datetime.combine(dt.date.fromisoformat(d), dt.time(14, 30), dt.timezone.utc).timestamp()) for d in ds]
    res = {"meta": {"symbol": yq(tk), "source": "data/px (fetch_prices.py)"}, "timestamp": ts,
           "indicators": {"quote": [{"close": [bars[d][0] for d in ds], "volume": [bars[d][2] for d in ds]}],
                          "adjclose": [{"adjclose": [bars[d][1] for d in ds]}]}}
    if splits: res["events"] = {"splits": splits}
    (cache / f"{tk}.json").write_text(json.dumps({"chart": {"result": [res], "error": None}}, separators=(",", ":")))
def restore(ts, SPL):
    n = 0
    for tk in ts:
        b = load(tk)
        if b: write_cache(tk, b, SPL.get(tk) or {}); n += 1
    return n

# ---- network
def parse(body):
    try:
        j = json.loads(body)["chart"]["result"]
        if not j: return None, {}
        j = j[0]; ts = j.get("timestamp") or []; ind = j.get("indicators") or {}; q = (ind.get("quote") or [{}])[0]
    except Exception: return None, {}
    adj = ((ind.get("adjclose") or [{}])[0].get("adjclose")) or q.get("close") or []
    bars = {}
    for t, c, a, v in zip(ts, q.get("close") or [], adj, q.get("volume") or [None] * len(ts)):
        if c: bars[dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat()] = (float(fmt(c)), float(fmt(a or c)), int(v) if v else None)  # stored precision
    return bars, (j.get("events") or {}).get("splits") or {}
def fetch(tk, rng):
    body = yget(f"https://query1.finance.yahoo.com/v8/finance/chart/{yq(tk)}?range={rng}&interval=1d&events=splits")
    if body is None: return "404", None, None
    bars, spl = parse(body)
    return ("ok" if bars else "empty"), bars, spl
def window(last, target):
    if not last: return "5y"
    gap = (dt.date.fromisoformat(target) - dt.date.fromisoformat(last)).days
    return "5d" if gap <= 4 else "1mo" if gap <= 25 else "3mo" if gap <= 80 else "6mo" if gap <= 170 else "5y"
def rebased(old, new, new_spl, old_spl):
    """Yahoo re-bases the whole history after a split (and adjclose after a dividend): detect it on the overlap."""
    if set(new_spl) - set(old_spl): return True
    common = sorted(set(old) & set(new))[:-1]   # the last stored bar may have been intraday: ignore it
    for d in common:
        (c0, a0, _), (c1, a1, _) = old[d], new[d]
        if abs(c1 / c0 - 1) > 0.005 or abs(a1 / a0 - 1) > 0.0002: return True
    return False

def final(fetched_at, d):
    try: return dt.datetime.fromisoformat(fetched_at) >= dt.datetime.combine(dt.date.fromisoformat(d), CLOSE_UTC, dt.timezone.utc)
    except Exception: return False

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; full = "--full" in sys.argv
    ALL = tickers(); ts = args or ALL
    SPL, META = J(SPLITS_F, {}), J(META_F, {})
    restored = restore(ALL, SPL)
    now = dt.datetime.now(dt.timezone.utc); nowi = now.isoformat(timespec="seconds")
    st = {"run_at": nowi, "restored": restored, "blocked": None, "target": None, "fetched": 0, "updated": [], "rebased": [],
          "problems": {}, "fresh": 0, "of": len(ALL)}
    def record(tk, state, bars=None, spl=None, full_replace=False):
        if state == "ok":
            old = {} if full_replace else load(tk)
            merged = dict(old); merged.update(bars)
            changed = merged != old
            save(tk, merged)
            if spl or full_replace: SPL[tk] = spl or {}
            write_cache(tk, merged, SPL.get(tk) or {})
            META[tk] = {"at": nowi}
            if changed: st["updated"].append(tk)
        else:
            META[tk] = {"at": nowi, "st": state}; st["problems"][tk] = state
    def one(tk, target):
        old = load(tk)
        if full or not old:
            s, b, sp = fetch(tk, "5y"); st["fetched"] += 1; record(tk, s, b, sp, full_replace=True); return
        s, b, sp = fetch(tk, window(max(old), target)); st["fetched"] += 1
        if s == "ok" and rebased(old, b, sp, SPL.get(tk) or {}):
            st["rebased"].append(tk)
            s, b, sp = fetch(tk, "5y"); st["fetched"] += 1; record(tk, s, b, sp, full_replace=True); return
        record(tk, s, b, sp)
    if "--restore" not in sys.argv:
        try:
            # probe: XBI tells us the latest session Yahoo has. Skipped (no request) when the store already holds the
            # latest completed weekday session, e.g. filled overnight by fetch_massive.py (Dec 19 2026)
            xb0 = load("XBI"); exp = now.date()
            while exp.weekday() >= 5 or now < dt.datetime.combine(exp, CLOSE_UTC, dt.timezone.utc): exp -= dt.timedelta(days=1)
            if not (xb0 and max(xb0) >= exp.isoformat() and final((META.get("XBI") or {}).get("at"), max(xb0))):
                one("XBI", (dt.date.today()).isoformat())
            xb = load("XBI"); target = max(xb) if xb else None; st["target"] = target
            for tk in ts:
                if tk == "XBI" or not target: continue
                m = META.get(tk) or {}
                if m.get("st") in ("404", "empty", "error"):
                    try:
                        if (now - dt.datetime.fromisoformat(m["at"])).days < (1 if m["st"] == "error" else DEAD_DAYS) and not args: continue
                    except Exception: pass
                # fetched successfully after the latest session closed: nothing newer can exist (also covers halted names)
                if not (full or args) and not m.get("st") and final(m.get("at"), target) and (PX / f"{tk}.csv").exists(): continue
                try: one(tk, target)
                except Blocked: raise
                except Exception as e:   # a malformed answer: note it, retry tomorrow rather than every run
                    st["problems"][tk] = f"{type(e).__name__}: {e}"[:120]; META[tk] = {"at": nowi, "st": "error"}
        except Blocked as e:
            st["blocked"] = str(e); print("stopped:", e)
        except Exception as e:
            st["problems"]["_run"] = f"{type(e).__name__}: {e}"; print("error:", e)
        json.dump(SPL, open(SPLITS_F, "w"), separators=(",", ":"), sort_keys=True)
        json.dump(META, open(META_F, "w"), separators=(",", ":"), sort_keys=True)
    # freshness: how many tickers' stored history reaches the latest session
    target = st["target"] or (max(load("XBI")) if load("XBI") else None); st["target"] = target
    have = {tk: (max(b) if (b := load(tk)) else None) for tk in ALL}
    dead = {tk for tk, m in META.items() if (m or {}).get("st") in ("404", "empty")}
    live = [tk for tk in ALL if tk not in dead]
    st["fresh"] = sum(1 for tk in live if have[tk] and target and have[tk] >= target); st["of"] = len(live)
    st["xbi_ok"] = bool(have.get("XBI"))
    # derived steps (caps, returns, book mark) only on a cache that is complete and current
    st["derived_ok"] = bool(st["xbi_ok"] and st["of"] and st["fresh"] / st["of"] >= 0.95)
    st["new_data"] = bool(st["updated"])
    json.dump(st, open(STATUS_F, "w"), indent=1)
    bad = dict(st["problems"])
    print(f"{len(ts)} tickers, {st['fetched']} requests, {len(st['updated'])} updated, {len(st['rebased'])} re-based; "
          f"latest session {target}; fresh {st['fresh']}/{st['of']}; derived_ok {st['derived_ok']}; "
          f"blocked: {st['blocked']}; problems: {bad}")
