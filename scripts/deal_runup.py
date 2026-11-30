"""Add the pre-deal run-up to data/deal-history.json: the stock's return over the 21 trading days before pricing,
less XBI's (pre30x). Did raising into strength help? Uses cache/prices only. Run after deal_history.py."""
import json, pathlib, datetime as dt, bisect
root = pathlib.Path(__file__).resolve().parents[1]
def series(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]; q = j["indicators"]["quote"][0]
        adj = (j["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
        return [(dt.datetime.fromtimestamp(ts, dt.timezone.utc).date(), c) for ts, c in zip(j["timestamp"], adj) if c]
    except Exception: return None
P = root / "data/deal-history.json"; D = json.load(open(P))
X = series("XBI"); xd = [d for d, c in X]
def at(S, ds, d):
    i = bisect.bisect_right(ds, d) - 1
    return i
cache = {}; n = 0
for r in D["rows"]:
    r.pop("pre30", None); r.pop("pre30x", None)
    if r["type"] == "IPO": continue
    S = cache.setdefault(r["t"], series(r["t"]))
    if not S: continue
    ds = [d for d, c in S]; d0 = dt.date.fromisoformat(r["date"]); i = at(S, ds, d0)
    if i < 21: continue
    pre = S[i][1] / S[i - 21][1] - 1
    j = at(X, xd, ds[i]); k = at(X, xd, ds[i - 21])
    if j < 0 or k < 0: continue
    r["pre30"] = round(pre, 4); r["pre30x"] = round(pre - (X[j][1] / X[k][1] - 1), 4); n += 1
json.dump(D, open(P, "w"), separators=(",", ":"))
print("pre-deal run-up added to", n, "of", len(D["rows"]), "deals")
