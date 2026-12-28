"""Weekly independent check (Dec 28 2026) -> data/audit-sample.json, shown in Today > Review queue, section 3.
Draws this week's sample: half the paper-book names (alternating halves week to week) plus a seeded random draw from the
rest of the covered universe, 20 names in all. The weekly run then rebuilds each one BLIND (from SEC filings and company releases, without
reading data/data.json or the dashboard first): lead program and stage, the key efficacy number, cash and debt on one date,
the next dated event and its timing, and whether a call-changing input differs. Results go in rows[].status
('agrees' | 'disagrees' | 'error found') and rows[].note, and the totals into data/audit.json (the health score's blind-audit
part). Re-running in the same ISO week keeps the draw and any results already written.
Run: python3 scripts/audit_sample.py [N]"""
import json, sys, random, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
y, w, _ = dt.date.today().isocalendar(); week = f"{y}-W{w:02d}"
P = root / "data/audit-sample.json"
old = json.load(open(P)) if P.exists() else {}
if old.get("week") == week:
    print("audit sample already drawn for", week); sys.exit()
D = [r for r in json.load(open(root / "data/data.json")) if "Acquired" not in str(r.get("ta") or "")]
S = json.load(open(root / "data/snapshot-latest.json")) if (root / "data/snapshot-latest.json").exists() else {}
book = [x["t"] if isinstance(x, dict) else x for x in (S.get("book") or {}).get("names", [])] if isinstance(S.get("book"), dict) else []
if not book:
    book = [p["t"] for p in json.load(open(root / "data/book-marks.json")).get("positions", [])]
book = sorted(book)[w % 2::2]
rest = sorted(r["ticker"] for r in D if r["ticker"] not in book)
rnd = random.Random(y * 100 + w)
pick = rnd.sample(rest, max(0, N - len(book)))
rows = [{"t": t, "why": "in the book"} for t in book] + [{"t": t, "why": "random draw"} for t in pick]
json.dump({"week": week, "drawn": dt.date.today().isoformat(), "n": len(rows), "seed": y * 100 + w, "rows": rows, "disagree": None},
          open(P, "w"), ensure_ascii=False, indent=1)
print("audit sample", week, len(rows), "names")
