"""Closes on event dates (Dec 2 2026) -> data/event-px.json, for the Today page's 'move from the event to today'.

For every covered company, the close on or before each catalyst and deal date in the last 60 days, from cache/prices (the
daily Yahoo series fetch_prices.py keeps). The page divides today's price by it. Run on every build (no network).
Dec 15 2026: also "pre" = the close the trading day BEFORE each date (so a same-day reaction counts in the move), and "fix" =
the real date of an event recorded as done on a later day (a refresh stamps d = the day it logged the outcome): the latest
full date written in the event text ("Nov 13 2026", "Dec 9"), else data/event-dates.json ({"TICKER|stamp": "real date"}),
else a month ("Oct 2026" -> the 15th)."""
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
MON = {m: i + 1 for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}
OVR = json.load(open(root / "data/event-dates.json")) if (root / "data/event-dates.json").exists() else {}
import re
def real_date(t, c):
    if c.get("st") != "done" or c.get("s") != c.get("d"): return None
    k = f"{t}|{c['d']}"
    if k in OVR: return OVR[k]
    e = str(c.get("e") or ""); yd = int(c["d"][:4]); best = None
    for m in re.finditer(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2})(?:,? (20\d\d))?\b", e):
        try: d = dt.date(int(m.group(3) or yd), MON[m.group(1)], int(m.group(2))).isoformat()
        except ValueError: continue
        if d <= c["d"] and (best is None or d > best): best = d
    if best is None:
        for m in re.finditer(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (20\d\d)\b", e):
            d = dt.date(int(m.group(2)), MON[m.group(1)], 15).isoformat()
            if d <= c["d"] and (best is None or d > best): best = d
    return best if best and best != c["d"] else None
out = {}; pre = {}; fix = {}
for r in D:
    t = r["ticker"]
    for c in (r.get("cat_sched") or []):
        if c.get("d") and c["d"] >= cut:
            rd = real_date(t, c)
            if rd: fix.setdefault(t, {})[c["d"]] = rd
    dates = {c["d"] for c in (r.get("cat_sched") or []) if c.get("d") and c["d"] >= cut} | {x["date"] for x in DH if x["t"] == t and x["date"] >= cut} | set((fix.get(t) or {}).values())
    if not dates: continue
    S = series(t)
    if not S: continue
    o = {}
    for d in dates:
        if d > S[-1][0]: continue
        prev = [c for dd, c in S if dd <= d]
        if prev: o[d] = round(prev[-1], 4)
        before = [c for dd, c in S if dd < d]
        if before: pre.setdefault(t, {})[d] = round(before[-1], 4)
    if o: out[t] = o
# Dec 18 2026 guard: a ticker with no prices in cache/prices keeps its previous closes (a missing cache once wiped 149 of 217)
try: _old = json.load(open(root / "data/event-px.json"))
except Exception: _old = {}
_kept = 0
for t in {r["ticker"] for r in D}:
    if t not in out and not series(t):
        for k, dst in (("px", out), ("pre", pre)):
            keep = (_old.get(k) or {}).get(t) or {}
            if keep: dst[t] = keep; _kept += k == "px"
if _kept: print("event_px: kept previous closes for", _kept, "companies with no prices in the cache")
json.dump({"built": dt.date.today().isoformat(), "px": out, "pre": pre, "fix": fix}, open(root / "data/event-px.json", "w"), separators=(",", ":"))
print("event closes for", len(out), "companies")
