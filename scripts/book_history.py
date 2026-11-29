"""Keep a weekly history of the paper book -> data/book-history.json, so the Book page can show how it evolved.

Each snapshot: date, label (why it changed), positions [{t, side, w, call}], gross, net.
Appends the current data/book.json when its positions or weights differ from the last snapshot, or a week has passed.
Run by weekly.py after the rebalance; safe to rerun.  --seed rebuilds the first entries from git history.
"""
import json, pathlib, subprocess, sys, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
hp = root / "data/book-history.json"

def snap(d, date, label):
    P = [{"t": p["t"], "side": p["side"], "w": round(abs(float(p.get("w", p.get("w0", 0)) or 0)), 4), "call": p.get("call")} for p in d.get("positions", [])]
    return {"date": date, "label": label, "positions": P, "gross": round(sum(p["w"] for p in P), 4),
            "net": round(sum(p["w"] if p["side"] == "l" else -p["w"] for p in P), 4)}

H = json.load(open(hp)) if hp.exists() else {"snapshots": []}
if "--seed" in sys.argv:
    seeds = [("69bb075", "2026-11-25", "First paper book: point-score formula, 20 longs and 12 shorts incl. an XBI hedge"),
             ("ceadd27", "2026-11-27", "Scenario model replaces the formula; ranked by Kelly growth"),
             ("a5419ab", "2026-11-28", "Ranked by growth at a holdable size for a $250M fund; fuller sizing")]
    H["snapshots"] = []
    for c, date, label in seeds:
        d = json.loads(subprocess.check_output(["git", "show", f"{c}:data/book.json"], cwd=root))
        H["snapshots"].append(snap(d, date, label))
cur = snap(json.load(open(root / "data/book.json")), dt.date.today().isoformat(), "Weekly review")
last = H["snapshots"][-1] if H["snapshots"] else None
same = last and [(p["t"], p["side"], p["w"]) for p in last["positions"]] == [(p["t"], p["side"], p["w"]) for p in cur["positions"]]
if not last or (not same and cur["date"] != last["date"]) or (dt.date.fromisoformat(cur["date"]) - dt.date.fromisoformat(last["date"])).days >= 7:
    if "--label" in sys.argv: cur["label"] = sys.argv[sys.argv.index("--label") + 1]
    H["snapshots"].append(cur)
json.dump(H, open(hp, "w"), indent=1)
print("book history:", len(H["snapshots"]), "snapshots;", [s["date"] for s in H["snapshots"]])
