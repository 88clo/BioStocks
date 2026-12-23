"""Build data/friends-px.json for Ideas and book › Friends (Dec 23 2026): one year of weekly closes per company.
Covered names: from data/px/<TICKER>.csv (the nightly price files), every covered ticker so a friend's portfolio can hold any of them.
Names we do not cover (friends.json "external", e.g. NVO): one Yahoo request each through scripts/yahoo.py, at most once a day;
on any refusal or error the previous series is kept. Called from scripts/build.py. FRIENDS_NO_FETCH=1 keeps the saved external series without asking Yahoo."""
import csv, json, pathlib, datetime as dt, sys
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
D = root / "data"
OUT = D / "friends-px.json"

def r4(x):
    return float(f"{x:.4g}")

def weekly(points, end):
    """points: sorted [(date, close)]; returns closes on the last trading day of each week (Fri-ending) over the year to `end`."""
    start = end - dt.timedelta(days=364)
    pts = [(d, c) for d, c in points if start - dt.timedelta(days=7) <= d <= end]
    if not pts: return None
    out, i, wk = [], 0, start + dt.timedelta(days=(4 - start.weekday()) % 7)
    while wk < end:
        last = None
        while i < len(pts) and pts[i][0] <= wk:
            last = pts[i]; i += 1
        if last is None and out: last = out[-1]
        if last is not None: out.append(last)
        wk += dt.timedelta(days=7)
    rest = [p for p in pts if p[0] > (out[-1][0] if out else start - dt.timedelta(days=8))]
    if rest: out.append(rest[-1])
    # drop leading points before the series begins (IPO inside the year)
    return {"d0": out[0][0].isoformat(), "d1": out[-1][0].isoformat(), "c": [r4(c) for _, c in out]} if len(out) >= 4 else None

def from_csv(p):
    pts = []
    with open(p) as f:
        for row in csv.DictReader(f):
            try:
                c = float(row.get("adjclose") or row["close"]); d = dt.date.fromisoformat(row["date"])
            except Exception:
                continue
            if c > 0: pts.append((d, c))
    return sorted(pts)

def main():
    prev = {}
    try: prev = json.load(open(OUT))
    except Exception: pass
    rows = json.load(open(D / "data.json"))
    tick = {r["ticker"] for r in rows if r.get("ticker")}
    S, end = {}, None
    for t in sorted(tick):
        p = D / "px" / f"{t}.csv"
        if not p.exists(): continue
        pts = from_csv(p)
        if not pts: continue
        end = max(end, pts[-1][0]) if end else pts[-1][0]
        S[t] = pts
    end = end or dt.date.today()
    out = {"built": dt.date.today().isoformat(), "asof": end.isoformat(), "t": {}, "ext": {}}
    for t, pts in S.items():
        w = weekly(pts, end)
        if w: out["t"][t] = w
    # names we do not cover
    fr = {}
    try: fr = json.load(open(D / "friends.json"))
    except Exception: pass
    today = dt.date.today().isoformat()
    import os
    def outside(t, old):
        """an uncovered ticker or benchmark: data/px first (the nightly price job keeps it once listed), else Yahoo once a day"""
        p = D / "px" / f"{t}.csv"
        pts = from_csv(p) if p.exists() else []
        if pts and (end - pts[-1][0]).days <= 7:
            last = pts[-1]; ye = [c for d, c in pts if d.year == last[0].year - 1]; w = weekly(pts, end)
            return dict(w or {}, src="px", price=r4(last[1]), price_d=last[0].isoformat(), ytd=round(last[1] / ye[-1] - 1, 4) if ye else None)
        if old and (old.get("fetched") == today or os.environ.get("FRIENDS_NO_FETCH")): return old
        if os.environ.get("FRIENDS_NO_FETCH"): return None
        try:
            from yahoo import get
            body = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=2y&interval=1d")
            res = json.loads(body)["chart"]["result"][0]
            ts, cl = res["timestamp"], res["indicators"]["quote"][0]["close"]
            pts = sorted((dt.datetime.utcfromtimestamp(a).date(), c) for a, c in zip(ts, cl) if c)
            last = pts[-1]; ye = [c for d, c in pts if d.year == last[0].year - 1]; w = weekly(pts, min(end, last[0]))
            return dict(w or {}, fetched=today, price=r4(last[1]), price_d=last[0].isoformat(), ytd=round(last[1] / ye[-1] - 1, 4) if ye else None)
        except Exception as e:
            print(f"friends: {t} price fetch skipped ({type(e).__name__})")
            return old
    out["bm"] = {}
    for t in (fr.get("external") or {}):
        v = outside(t, (prev.get("ext") or {}).get(t))
        if v: out["ext"][t] = v
    for b in fr.get("benchmarks", []):
        t = b["t"]; v = out["t"].get(t) or outside(t, (prev.get("bm") or {}).get(t))
        if not out["t"].get(t) and (D / "px" / f"{t}.csv").exists():
            pts = from_csv(D / "px" / f"{t}.csv"); v = weekly(pts, end) or v
        if v: out["bm"][t] = v
    json.dump(out, open(OUT, "w"), separators=(",", ":"))
    print(f"friends-px: {len(out['t'])} covered, {len(out['ext'])} external, benchmarks {sorted(out['bm'])}, as of {out['asof']}")

if __name__ == "__main__":
    main()
