"""ECM allocation tracker (Nov 28 2026), a paper record -> data/ecm-ledger.json, shown in Capital > Issuers.
For every priced follow-on, registered direct or PIPE by a covered company since our oldest frozen call set (Sep 11 2026),
take the call we had on the pricing date (the latest frozen set on or before it) and apply the policy we would have
followed, stated in advance: anchor when the call was Strong buy, take an allocation when Long, pass otherwise. Then
track what each choice earned from the offer price at +30 and +90 trading days, against XBI and against buying in the
open market the day before (the discount we captured). The question it answers: does our process pick the better deals,
and does joining the deal beat buying the stock? Small sample at first; it grows every week."""
import json, re, pathlib, datetime as dt, glob, statistics as st
root = pathlib.Path(__file__).resolve().parents[1]
sets = []
s = (root / "biotech_idea_snapshot.html").read_text(encoding="utf-8")
sets.append(("2026-09-11", {r["ticker"]: r["call"] for r in json.loads(re.search(r"const SIMPLE_ROWS=(\[.*?\]);\s*\n", s, re.S).group(1))}))
for f in sorted(glob.glob(str(root / "ledger/2026-*_*.json"))):
    try:
        L = json.load(open(f)); R = L["rows"] if isinstance(L, dict) else L
        if isinstance(R, list) and R and "ticker" in R[0] and "call" in R[0]:
            sets.append((pathlib.Path(f).name[:10], {r["ticker"]: r["call"] for r in R}))
    except Exception: pass
for f in sorted(glob.glob(str(root / "data/expect/[0-9]*.json"))):
    E = json.load(open(f)); sets.append((E["asof"], {r["t"]: r["call"] for r in E["rows"]}))
sets.sort(key=lambda z: z[0])  # by date; same-day sets keep file order
def call_on(t, d):
    c = None
    for sd, m in sets:
        if sd <= d and t in m: c = m[t]
    return c
D = json.load(open(root / "data/deal-history.json"))["rows"]
rows = []
for r in D:
    if r["date"] < sets[0][0] or r["type"] == "IPO": continue
    c = call_on(r["t"], r["date"])
    if not c: continue
    act = "anchor" if c == "STRONG BUY" else "allocate" if c == "LONG" else "pass"
    om = lambda x: None if x is None or r.get("disc") is None else (1 + x) * (1 + r["disc"]) - 1  # from the prior close
    rows.append({"t": r["t"], "date": r["date"], "type": r["type"], "amt": r.get("amt"), "disc": r.get("disc"), "call": c, "act": act,
                 "x30": r.get("x30"), "x90": r.get("x90"), "r30": r.get("r30"), "r90": r.get("r90"), "om30": om(r.get("r30")), "om90": om(r.get("r90"))})
def summ(L, k):
    v = [x[k] for x in L if x.get(k) is not None]
    return {"n": len(v), "mean": st.mean(v) if v else None, "median": st.median(v) if v else None, "hit": (sum(1 for a in v if a > 0) / len(v)) if v else None}
IN = [x for x in rows if x["act"] != "pass"]; OUT = [x for x in rows if x["act"] == "pass"]
cap = [x["disc"] for x in IN if x.get("disc") is not None]
out = {"built": dt.date.today().isoformat(), "since": sets[0][0], "n": len(rows), "sets": [d for d, _ in sets],
       "joined": {"n": len(IN), "x30": summ(IN, "x30"), "x90": summ(IN, "x90"), "disc_captured": (-st.mean(cap)) if cap else None},
       "passed": {"n": len(OUT), "x30": summ(OUT, "x30"), "x90": summ(OUT, "x90")},
       "rows": sorted(rows, key=lambda x: x["date"], reverse=True)}
json.dump(out, open(root / "data/ecm-ledger.json", "w"), indent=1)
j, p = out["joined"], out["passed"]
print(f"ecm ledger: {len(rows)} deals since {sets[0][0]}; joined {j['n']} (30d vs XBI {j['x30']['mean']}), passed {p['n']} (30d {p['x30']['mean']})")
