"""Side-by-side test of the valuation methods (Dec 18 2026 switch from peak x multiple to the rNPV DCF).
data/shadow/{old,new}-2026-12-18.json freeze each method's calls, expected upside and Top-20 book at that day's prices.
Each run scores both from the daily price cache: (1) each book's equal-dollar long-minus-short return vs XBI,
(2) all longs vs all shorts, (3) rank correlation of expected upside with the return since. -> data/shadow-score.json
Prices only; no rebalancing, so it tests the starting calls. Review after ~4 weeks (mid-Jan 2027)."""
import json, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
def last(t):
    f = root / "cache/prices" / f"{t}.json"
    if not f.exists(): return None
    try:
        j = json.load(open(f))["chart"]["result"][0]; q = j["indicators"]["quote"][0]
        pts = [(dt.datetime.fromtimestamp(a, dt.timezone.utc).date().isoformat(), c) for a, c in zip(j["timestamp"], q["close"]) if c]
        return pts
    except Exception: return None
def px_on(pts, d):
    v = [c for a, c in pts if a <= d]; return v[-1] if v else None
def rank(x):
    o = sorted(range(len(x)), key=lambda i: x[i]); r = [0]*len(x)
    for k, i in enumerate(o): r[i] = k
    return r
def spear(a, b):
    if len(a) < 5: return None
    ra, rb = rank(a), rank(b); n = len(a); ma = (n-1)/2
    num = sum((x-ma)*(y-ma) for x, y in zip(ra, rb)); den = sum((x-ma)**2 for x in ra)
    return num/den if den else None
out = {"asof": None, "methods": {}}
X = last("XBI")
for nm in ("old", "new"):
    f = root / f"data/shadow/{nm}-2026-12-18.json"
    if not f.exists(): continue
    F = json.load(open(f)); st = F["start"]
    ret = {}
    for t, c in F["calls"].items():
        pts = last(t); p0 = c.get("px")
        if not pts or not p0: continue
        p1 = pts[-1][1]; ret[t] = p1/p0 - 1; out["asof"] = max(out["asof"] or "", pts[-1][0])
    xr = (X[-1][1]/px_on(X, st) - 1) if X and px_on(X, st) else None
    L = [ret[t] for t, c in F["calls"].items() if t in ret and c["call"] in ("LONG", "STRONG BUY")]
    Sh = [ret[t] for t, c in F["calls"].items() if t in ret and c["call"] in ("SHORT", "STRONG SHORT")]
    bk = [(b["side"], ret[b["t"]]) for b in F["book"] if b["t"] in ret]
    bl = [r for s, r in bk if s > 0]; bs = [r for s, r in bk if s < 0]
    avg = lambda v: sum(v)/len(v) if v else None
    pairs = [(c["er"], ret[t]) for t, c in F["calls"].items() if t in ret and isinstance(c.get("er"), (int, float))]
    out["methods"][nm] = {"book_long": avg(bl), "book_short": avg(bs), "book_spread": (avg(bl) - avg(bs)) if bl and bs else None,
        "all_longs": avg(L), "all_shorts": avg(Sh), "n_long": len(L), "n_short": len(Sh), "xbi": xr,
        "rank_corr": spear([p[0] for p in pairs], [p[1] for p in pairs]), "n_scored": len(ret)}
json.dump(out, open(root / "data/shadow-score.json", "w"), indent=1)
for nm, m in out["methods"].items():
    f = lambda v: "n/a" if v is None else f"{v*100:+.1f}%"
    print(f"shadow {nm}: book L-S {f(m['book_spread'])} | all longs {f(m['all_longs'])} vs shorts {f(m['all_shorts'])} | XBI {f(m['xbi'])} | rank corr {m['rank_corr'] if m['rank_corr'] is None else round(m['rank_corr'],2)}")
