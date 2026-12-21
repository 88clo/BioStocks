"""Backtest of the CURRENT scenario model -> data/backtest-model.json.

Takes the calls and expected returns frozen in the latest data/expect snapshot and asks how they would have done
(a) looking back from Sep 11 2026 (ILLUSTRATIVE ONLY: today's odds, peak sales and theses were written knowing what
happened since, so this is hindsight and flatters the model), and (b) forward from the day each snapshot was taken
(the honest test; it grows every week).

Per window: equal-weight paths vs XBI by call, the long-minus-short spread, today's paper book (data/book.json weights),
and realized return by expected-return quintile with a rank correlation (IC).
Run weekly after snapshot_expect.py.
"""
import json, glob, pathlib, datetime as dt, bisect, statistics as st
root = pathlib.Path(__file__).resolve().parents[1]
snaps = sorted(glob.glob(str(root / "data/expect/[0-9]*.json")))
S0 = json.load(open(snaps[-1]))
def series(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]; q = j["indicators"]["quote"][0]
        adj = (j["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
        return [(dt.datetime.fromtimestamp(ts, dt.timezone.utc).date(), c) for ts, c in zip(j["timestamp"], adj) if c]
    except Exception:
        return None
X = series("XBI")
BUCK = {"STRONG BUY": "Strong buy", "LONG": "Long", "WATCH": "Watch", "HOLD": "Watch", "AVOID": "Short", "SHORT": "Short", "STRONG SHORT": "Strong short"}
SIDE = {"Strong buy": 1, "Long": 1, "Watch": 0, "Short": -1, "Strong short": -1}
book = {p["t"]: (p["w"] if p["side"] == "l" else -p["w"]) for p in json.load(open(root / "data/book.json"))["positions"]}
PX = {r["t"]: series(r["t"]) for r in S0["rows"]}

REPRICE = False
def p_now(t, d0):
    S = PX.get(t); ds = [d for d, c in S]; i0 = bisect.bisect_right(ds, d0) - 1
    return S[-1][1] / S[i0][1] - 1 if i0 >= 0 else 0

def window(d0):
    days = [d for d, c in X if d >= d0]
    if len(days) < 2: return None
    def path(S):
        ds = [d for d, c in S]; i0 = bisect.bisect_right(ds, d0) - 1
        if i0 < 0: return None
        p0 = S[i0][1]
        return [S[max(0, bisect.bisect_right(ds, d) - 1)][1] / p0 - 1 for d in days]
    xp = path(X)
    rows = []
    for r in S0["rows"]:
        S = PX.get(r["t"])
        if not S: continue
        p = path(S)
        if not p or abs(p[-1]) > 20: continue
        sc = r.get("sc") or {}
        er = sc.get("ERo") if REPRICE else sc.get("ER")
        if REPRICE and er is not None:
            er = (1 + er) * (1 + p_now(r["t"], d0)) - 1   # our value today, against the price on d0
        rows.append({"t": r["t"], "b": BUCK.get(r["call"], "Watch"), "er": er, "p": p})
    n = len(days); R = lambda v: round(v, 4)
    def ew(L): return [st.mean(x["p"][i] for x in L) for i in range(n)] if L else None
    uni = ew(rows)
    out = {"uni": [R(v) for v in uni], "from": days[0].isoformat(), "to": days[-1].isoformat(), "days": [d.isoformat() for d in days], "xbi": [R(v) for v in xp], "n": len(rows), "calls": []}
    if REPRICE:
        E0 = sorted([x for x in rows if x["er"] is not None], key=lambda x: -x["er"]); k = len(E0)
        for i, x in enumerate(E0):
            x["b"] = "Strong buy" if i < 15 else "Long" if i < k * .4 else "Watch" if i < k * .75 else "Short" if i < k - 5 else "Strong short"
    for b in ["Strong buy", "Long", "Watch", "Short", "Strong short"]:
        L = [x for x in rows if x["b"] == b]
        if not L: continue
        e = ew(L); fin = [x["p"][-1] - uni[-1] for x in L]; s = SIDE[b]
        out["calls"].append({"name": b, "side": s, "n": len(L), "vs": [R(e[i] - uni[i]) for i in range(n)], "final": R(e[-1] - uni[-1]), "vs_xbi": R(e[-1] - xp[-1]),
                             "hit": R(sum(1 for f in fin if (f > 0 if s >= 0 else f < 0)) / len(fin)),
                             "best": sorted(((x["t"], R(x["p"][-1] - uni[-1])) for x in L), key=lambda z: -z[1])[:3],
                             "worst": sorted(((x["t"], R(x["p"][-1] - uni[-1])) for x in L), key=lambda z: z[1])[:3]})
    Lg = [x for x in rows if SIDE[x["b"]] > 0]; Sh = [x for x in rows if SIDE[x["b"]] < 0]
    el, es = ew(Lg), ew(Sh)
    out["spread"] = [R(el[i] - es[i]) for i in range(n)] if el and es else None
    if REPRICE:
        E0 = sorted([x for x in rows if x["er"] is not None], key=lambda x: -x["er"]); W = {x["t"]: .07 for x in E0[:15]}; W.update({x["t"]: -.05 for x in E0[-5:]})
    else:
        W = book
    bk = [x for x in rows if x["t"] in W]
    out["book"] = [R(sum(W[x["t"]] * x["p"][i] for x in bk)) for i in range(n)] if bk else None
    out["book_names"] = sorted(W, key=lambda t: -W[t])
    out["book_n"] = len(bk)
    E = sorted([x for x in rows if x["er"] is not None], key=lambda x: x["er"]); q = len(E) // 5
    out["quint"] = []
    for i in range(5):
        L = E[i * q:(i + 1) * q if i < 4 else len(E)]
        out["quint"].append({"q": i + 1, "er": R(st.median(x["er"] for x in L)), "res": R(st.mean(x["p"][-1] - uni[-1] for x in L)), "n": len(L)})
    def rk(a):
        o = sorted(range(len(a)), key=lambda i: a[i]); r = [0] * len(a)
        for k, i in enumerate(o): r[i] = k
        return r
    a = rk([x["er"] for x in E]); b_ = rk([x["p"][-1] for x in E]); m = (len(E) - 1) / 2
    num = sum((a[i] - m) * (b_[i] - m) for i in range(len(E))); den = sum((a[i] - m) ** 2 for i in range(len(E)))
    out["ic"] = R(num / den) if den else None
    # alpha vs beta: regress daily returns of each group (and the long-short spread and the book) on XBI's
    def daily(P): return [(1 + P[i]) / (1 + P[i - 1]) - 1 for i in range(1, len(P))]
    xd = daily(xp)
    def reg(y):
        k = len(y)
        if k < 10: return None
        mx_, my = st.mean(xd), st.mean(y)
        sxx = sum((a - mx_) ** 2 for a in xd); b = sum((xd[i] - mx_) * (y[i] - my) for i in range(k)) / sxx if sxx else 0
        a = my - b * mx_; res = [y[i] - a - b * xd[i] for i in range(k)]
        se = (sum(e * e for e in res) / (k - 2)) ** .5 / (k ** .5) if k > 2 else None
        tot = 1
        for v in y: tot *= 1 + v
        return {"beta": R(b), "alpha": R(a * k), "t": R(a / se) if se else None, "total": R(tot - 1), "from_beta": R(b * (xp[-1])), "n": k}
    out["ab"] = {}
    for b in ["Strong buy", "Long", "Short", "Strong short"]:
        L = [x for x in rows if x["b"] == b]
        if L: out["ab"][b] = reg(daily(ew(L)))
    if el and es:
        dl, ds = daily(el), daily(es); out["ab"]["Long minus short"] = reg([dl[i] - ds[i] for i in range(len(dl))])
    if out.get("book"):
        bkp = out["book"]; bd = [bkp[i] - bkp[i - 1] for i in range(1, len(bkp))]; out["ab"]["Model book"] = reg(bd)
    # month by month: which calls worked and which did not, with examples
    out["months"] = []
    mk = sorted(set(d.strftime("%Y-%m") for d in days))
    for m in mk:
        idx = [i for i, d in enumerate(days) if d.strftime("%Y-%m") == m]
        i0 = max(0, idx[0] - 1); i1 = idx[-1]
        if i1 <= i0: continue
        u = (1 + uni[i1]) / (1 + uni[i0]) - 1
        rel = [(x, (1 + x["p"][i1]) / (1 + x["p"][i0]) - 1 - u) for x in rows]
        Lg = sorted([(x["t"], R(r), x["b"]) for x, r in rel if SIDE[x["b"]] > 0], key=lambda z: -z[1])
        Sh = sorted([(x["t"], R(r), x["b"]) for x, r in rel if SIDE[x["b"]] < 0], key=lambda z: z[1])
        if not Lg or not Sh: continue
        ml_, ms_ = st.mean(z[1] for z in Lg), st.mean(z[1] for z in Sh)
        out["months"].append({"m": m, "from": days[i0].isoformat(), "to": days[i1].isoformat(), "long": R(ml_), "short": R(ms_), "spread": R(ml_ - ms_), "xbi": R((1 + xp[i1]) / (1 + xp[i0]) - 1),
                              "hitL": R(sum(1 for z in Lg if z[1] > 0) / len(Lg)), "hitS": R(sum(1 for z in Sh if z[1] < 0) / len(Sh)),
                              "rightL": Lg[:3], "wrongL": Lg[-3:][::-1], "rightS": Sh[:3], "wrongS": Sh[-3:][::-1],
                              "rel": {x["t"]: [R(r), SIDE[x["b"]]] for x, r in rel if SIDE[x["b"]] != 0}})
    return out

naive = window(dt.date(2026, 9, 11)); REPRICE = True; sep = window(dt.date(2026, 9, 11)); REPRICE = False
res = {"snapshot": S0["asof"], "taken": S0["taken"], "naive": naive,
       "note": "Calls and expected returns from the latest frozen snapshot. The look-back window uses inputs written with hindsight and is illustrative only; the forward window is the real test.",
       "back": sep, "fwd": window(dt.date.fromisoformat(S0["taken"]))}
json.dump(res, open(root / "data/backtest-model.json", "w"), separators=(",", ":"))
for k in ["naive", "back", "fwd"]:
    w = res[k]
    if not w: print(k, "no data yet"); continue
    print(k, w["from"], "->", w["to"], "names", w["n"], "IC", w["ic"], "spread", w["spread"][-1] if w["spread"] else None, "book", w["book"][-1] if w["book"] else None, "XBI", w["xbi"][-1])
    for c in w["calls"]: print("   ", c["name"], c["n"], "vs XBI", c["final"], "hit", c["hit"])
    print("    quintiles", [(z["q"], z["er"], z["res"]) for z in w["quint"]])
