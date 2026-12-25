"""Dec 25 2026 daily run (prices to the Dec 24 half-day session). No tier-1 news and no input drafts. Idempotent.

HUMA  +26% vs XBI on Dec 24 with no 8-K, press release or news found (last release Dec 9: preclinical BioVascular Pancreas data);
      thin holiday half-day session. Inputs unchanged; signed off.
LGVN  +37% vs XBI on Dec 24 with no 8-K, press release or news found; thin holiday session. Inputs unchanged; signed off.
MNOV  -18% vs XBI on Dec 24: follow-through selling after the Dec 23 COMBAT-ALS failure, already in our inputs (Dec 24 patch).
Triage notes for all three tier-2 rows. No 25%+ "no news" moves on call or book names in the Dec 10-24 window."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-25"
WHY = {
    "HUMA": "Dec 24 +26% vs XBI with no filing or news (holiday half-day); nothing changes inputs.",
    "LGVN": "Dec 24 +37% vs XBI with no filing or news (holiday half-day); nothing changes inputs.",
    "MNOV": "Dec 24 -18% vs XBI: follow-through after the Dec 23 COMBAT-ALS failure, already in inputs.",
}
for t, why in WHY.items():
    r = IX[t]
    r["inputs_reviewed"] = TODAY
    ev = (r.get("inputs") or {}).get("events", "")
    if "Dec 25:" not in ev:
        r["inputs"] = dict(r.get("inputs") or {}, events=(ev + " Dec 25: " + why).strip())
json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("signed off:", ", ".join(WHY))

TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "HUMA|2026-12-24|price shock": ("no change", "+26% on the holiday half-day with no filing or news found; value view unchanged"),
    "LGVN|2026-12-24|price shock": ("no change", "+37% on the holiday half-day with no filing or news found; value view unchanged"),
    "MNOV|2026-12-24|price shock": ("already in", "-18% more selling after the Dec 23 ALS trial failure; already cut odds and peak"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES))
