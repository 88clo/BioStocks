"""Closes on event dates (Dec 2 2026) -> data/event-px.json, for the Today page's 'move from the event to today'.

For every covered company, the close on or before each catalyst and deal date in the last 60 days, from cache/prices (the
daily Yahoo series fetch_prices.py keeps). The page divides today's price by it. Run on every build (no network)."""
import json, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive"]
DH = json.load(open(root / "data/deal-history.json")).get("rows", []) if (root / "data/deal-history.json").exists() else []
cut = (dt.date.today() - dt.timedelta(days=60)).isoformat()
def series(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]; q = j["indicators"]["quote"][0]
        return [(dt.datetime.fromtimestamp(ts, dt.timezone.utc).date().isoformat(), c) for ts, c in zip(j["timestamp"], q["close"]) if c]
    except Exception: return []
out = {}
for r in D:
    t = r["ticker"]; dates = {c["d"] for c in (r.get("cat_sched") or []) if c.get("d") and c["d"] >= cut} | {x["date"] for x in DH if x["t"] == t and x["date"] >= cut}
    if not dates: continue
    S = series(t)
    if not S: continue
    o = {}
    for d in dates:
        if d > S[-1][0]: continue
        prev = [c for dd, c in S if dd <= d]
        if prev: o[d] = round(prev[-1], 4)
    if o: out[t] = o
json.dump({"built": dt.date.today().isoformat(), "px": out}, open(root / "data/event-px.json", "w"), separators=(",", ":"))
print("event closes for", len(out), "companies")
