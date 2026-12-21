"""Is it alpha? (Nov 28 2026) -> data/alpha.json, shown in Record > Lessons.
From the Sep 11 2026 call snapshot (the oldest frozen set) to the latest close, every covered name's weekly return is split
into beta x XBI (two-year shrunk beta from data/betas.json) and the residual, the stock-specific part. Reports:
  - residual (beta-adjusted) return by call group, and long-minus-short;
  - the information coefficient: each week, the rank correlation between the model upside each name had on Sep 11 and its
    residual return that week; mean, standard error and t-stat across weeks (skill shows up as a consistently positive IC
    long before P&L can prove anything);
  - long-minus-short residual in XBI's down weeks vs up weeks (does the spread hold when the sector falls?).
The Sep calls came from the retired formula; the same measures will run on the scenario model's timestamped forecasts as
they age (scripts/snapshot_expect.py)."""
import json, re, pathlib, datetime as dt, bisect, statistics as st, math
root = pathlib.Path(__file__).resolve().parents[1]
s = (root / "biotech_idea_snapshot.html").read_text(encoding="utf-8")
R = json.loads(re.search(r"const SIMPLE_ROWS=(\[.*?\]);\s*\n", s, re.S).group(1))
BT = json.load(open(root / "data/betas.json")); BR = BT.get("rows", {}); PRIOR = BT.get("prior", 1.1)
D0 = dt.date(2026, 9, 11)
def series(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]; q = j["indicators"]["quote"][0]
        adj = (j["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
        return [(dt.datetime.fromtimestamp(ts, dt.timezone.utc).date(), c) for ts, c in zip(j["timestamp"], adj) if c]
    except Exception: return None
def at(S, d):
    ds = [x[0] for x in S]; i = bisect.bisect_right(ds, d) - 1
    return S[i][1] if i >= 0 else None
X = series("XBI"); xd = [d for d, c in X if d >= D0]
fridays = [d for d in xd if d.weekday() == 4]
weeks = [D0] + [d for d in fridays if d > D0]
if xd[-1] != weeks[-1]: weeks.append(xd[-1])
xr = [at(X, weeks[i + 1]) / at(X, weeks[i]) - 1 for i in range(len(weeks) - 1)]
SIDE = {"STRONG BUY": 1, "LONG": 1, "SHORT": -1, "STRONG SHORT": -1}
names = []
for r in R:
    S = series(r["ticker"])
    if not S or r.get("up") is None: continue
    p = [at(S, w) for w in weeks]
    if any(v is None or v <= 0 for v in p): continue
    b = (BR.get(r["ticker"]) or {}).get("beta", PRIOR)
    wr = [p[i + 1] / p[i] - 1 for i in range(len(p) - 1)]
    res = [wr[i] - b * xr[i] for i in range(len(wr))]
    names.append({"t": r["ticker"], "call": r["call"], "up": r["up"], "beta": b, "res": res, "tot": p[-1] / p[0] - 1})
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); rk = [0] * len(v)
    for k, i in enumerate(o): rk[i] = k
    return rk
def spearman(a, b):
    ra, rb = rank(a), rank(b); n = len(a); ma, mb = st.mean(ra), st.mean(rb)
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb)); va = sum((x - ma) ** 2 for x in ra); vb = sum((y - mb) ** 2 for y in rb)
    return cov / math.sqrt(va * vb) if va and vb else 0
ups = [n["up"] for n in names]
ics = [spearman(ups, [n["res"][i] for n in names]) for i in range(len(xr))]
mic = st.mean(ics); se = st.stdev(ics) / math.sqrt(len(ics)) if len(ics) > 1 else None
cum = lambda L: math.prod(1 + v for v in L) - 1
groups = {}
for n in names:
    g = {"STRONG BUY": "Strong buy", "LONG": "Long", "SHORT": "Short", "STRONG SHORT": "Strong short"}.get(n["call"], "Watch / avoid")
    groups.setdefault(g, []).append(n)
G = []
for g in ["Strong buy", "Long", "Watch / avoid", "Short", "Strong short"]:
    L = groups.get(g, [])
    if not L: continue
    wk = [st.mean(x["res"][i] for x in L) for i in range(len(xr))]
    G.append({"g": g, "n": len(L), "res": cum(wk), "tot": st.mean(x["tot"] for x in L), "beta": st.mean(x["beta"] for x in L)})
Lg = [n for n in names if SIDE.get(n["call"]) == 1]; Sg = [n for n in names if SIDE.get(n["call"]) == -1]
ls = [st.mean(x["res"][i] for x in Lg) - st.mean(x["res"][i] for x in Sg) for i in range(len(xr))] if Lg and Sg else []
dn = [ls[i] for i in range(len(ls)) if xr[i] < 0]; upw = [ls[i] for i in range(len(ls)) if xr[i] >= 0]
# quintiles of Sep upside: residual return
order = sorted(names, key=lambda n: n["up"]); q = len(order) // 5
Q = []
for k in range(5):
    L = order[k * q:(k + 1) * q] if k < 4 else order[4 * q:]
    wk = [st.mean(x["res"][i] for x in L) for i in range(len(xr))]
    Q.append({"q": k + 1, "n": len(L), "res": cum(wk)})
out = {"built": dt.date.today().isoformat(), "from": str(D0), "to": str(weeks[-1]), "weeks": len(xr), "n": len(names),
       "xbi": cum(xr), "ic": {"mean": mic, "se": se, "t": (mic / se) if se else None, "weekly": ics, "pos_weeks": sum(1 for v in ics if v > 0)},
       "groups": G, "ls": {"res": cum(ls), "down_weeks": len(dn), "down_avg": st.mean(dn) if dn else None, "up_weeks": len(upw), "up_avg": st.mean(upw) if upw else None},
       "quintiles": Q}
json.dump(out, open(root / "data/alpha.json", "w"), indent=1)
print(f"alpha: {len(names)} names, {len(xr)} weeks, IC mean {mic:+.3f} (t {out['ic']['t']:+.2f}), L-S residual {out['ls']['res']:+.1%}; down-week avg {out['ls']['down_avg']}")
# the scenario model's own forecasts (data/expect/*.json, timestamped): IC of expected return vs residual return since
import glob
SC = []
for f in sorted(glob.glob(str(root / "data/expect/[0-9]*.json"))):
    E = json.load(open(f)); d0 = dt.date.fromisoformat(E["asof"]); age = (xd[-1] - d0).days
    rec = {"asof": E["asof"], "age_days": age, "n": len(E["rows"])}
    if age >= 28:
        xs, ys = [], []
        x0, x1 = at(X, d0), at(X, xd[-1])
        for r in E["rows"]:
            S = series(r["t"]); er = (r.get("sc") or {}).get("ER")
            if not S or er is None: continue
            p0, p1 = at(S, d0), at(S, xd[-1])
            if not p0 or not p1: continue
            b = (BR.get(r["t"]) or {}).get("beta", PRIOR)
            xs.append(er); ys.append(p1 / p0 - 1 - b * (x1 / x0 - 1))
        if len(xs) > 30: rec.update({"ic": spearman(xs, ys), "m": len(xs)})
    SC.append(rec)
out["scenario"] = SC
json.dump(out, open(root / "data/alpha.json", "w"), indent=1)
print("scenario forecast sets:", [(s["asof"], s["age_days"], round(s.get("ic", 0), 3)) for s in SC])
