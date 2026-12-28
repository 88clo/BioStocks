"""Dec 28 2026 PM review ("why zero edge on Candel?"): two input errors, found on CADL and checked across the universe.

1. Phantom Phase 3 cost. The rNPV charged a pivotal-stage company the cost of a running Phase 3 (~$180M a year, STAGE_COST)
   even when its pivotal trial had already read out. For CADL (PrTK03 complete in 2025, BLA mid-2027) that removed ~$180M from
   a $196M company and was the whole reason the model showed no edge. r.dev_left = 'filing' now charges filing preparation
   (default $30M a year) instead. Set only where the pivotal program is finished and no further pivotal trial is running; names
   with another pivotal still running (OCUL SOL-R, VIR ECLIPSE-2/3, HELP EMBRACE, PCVX OPUS-2/3, MANE 306, IVVD DECLARATION,
   IRWD STARS-2, AVIR C-FORWARD) keep the Phase 3 cost.

2. CADL odds. The framework gives 57% (Ph3 oncology base, positive SPA pivotal, a 0.6 haircut for the biopsy question). Our
   judged 18% came from cutting twice after the Nov 30 FDA minutes (65% -> 25% -> 18%), and 18% is what the price implies, so
   it carried no view of our own. First principles:
   - The data: randomized 2:1, placebo-controlled, n=745, run under an SPA; DFS HR 0.70 (p=0.016), prostate-cancer-specific
     DFS HR 0.62 (p=0.005); Lancet Oncology 2026.
   - FDA's objection: ~39% of protocol 2-year biopsies were not collected, so DFS events could be missed. Missingness was the
     same in both arms (60.5% vs 60.6% collected), and missed events that are not tied to the arm push a hazard ratio toward 1,
     not away from it: the bias argument cuts against the FDA's reading unless missingness was informative by arm, which the
     company says a patient-level review can test. The FDA raised it for the first time after agreeing the SPA.
   - Paths: (a) the FDA accepts the file after patient-level and tipping-point analyses (mid-2027 BLA), ~35%, then approval
     ~75%: 26%; (b) more follow-up or a confirmatory study first, approval ~2029: ~0.65 x 0.25 = 16%, worth less for the delay.
     Time-weighted: 35%, raised to 42% in the owner review the same day (the objection is weaker than its weight: equal
     missingness under an agreed SPA, randomized data, RMAT; Replimune's 2026 reversal shows the FDA can move). We keep a discount to the framework's 57% because the regulator has said no in writing.
   Source: 8-K Nov 30 2026, https://www.sec.gov/Archives/edgar/data/1841387/000119312526482061/d149558d8k.htm
Idempotent."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-28"
FILING = {
    "CADL": "PrTK03 Ph3 complete (2025); BLA planned mid-2027",
    "SLS": "REGAL Ph3 read out Nov 17 2026; BLA planned 1H 2027",
    "SPRB": "Pivotal study complete; BLA guided Dec 2026 (confirmatory study starts during review)",
    "RGNX": "AFFINITY DUCHENNE pivotal met May 2026; BLA Q1 2027 (sura-vec is valued as a separate program)",
    "ABVX": "Both ABTECT Ph3s positive Jun 2026; NDA by YE2026",
    "ANNX": "Ph3 complete; MAA under review, BLA 1Q27",
    "IRON": "APOLLO Ph3 positive Oct 2026; NDA resubmission by YE2026",
    "CLDX": "EMBARQ-CSU1/2 both met; BLA 2027",
    "GUTS": "REMAIN-1 pivotal 6-month co-primary met; De Novo submission late Q4 2026 (12-month read is follow-up)",
}
for t, why in FILING.items():
    r = IX[t]; r["dev_left"] = "filing"; r["dev_left_why"] = why
r = IX["CADL"]
r["pos"] = 0.42
r["pos_override_why"] = ("FDA wrote that the BLA is insufficient to file (missing biopsies), which the catalog cannot express; but missingness "
                         "was equal by arm (60.5% vs 60.6%) under an agreed SPA. Paths: file accepted after patient-level review ~40% x 75% "
                         "approval, or more follow-up first (~2029) ~0.6 x 0.35: 42% time-weighted, below the framework's 57%.")
r["val_note"] = ("Ph3 done (DFS HR 0.70, PCa-specific HR 0.62); the FDA's biopsy objection is about balanced missing data. We value it at 42% "
                 "odds with filing costs only (no second Ph3), so {cash} of cash (about $154M after $47M of debt) plus a real chance at a {peak}-peak drug, against a {cap} cap.")
r["call_reason"] = ("Positive SPA Ph3 (DFS HR 0.70) trading near net cash after the FDA questioned missing biopsies that were equal in both "
                    "arms; we put approval odds at 42%, far above the single digits priced in.")
r["inputs_reviewed"] = TODAY
ev = (r.get("inputs") or {}).get("events", "")
if "Dec 28:" not in ev:
    r["inputs"] = dict(r.get("inputs") or {}, events=(ev + " | Dec 28 2026 PM review: odds re-judged 18% -> 42% from first principles (owner review: randomized SPA Ph3 that works; FDA objection rests on balanced missing data); filing costs replace a phantom Ph3 cost.").strip())
json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("dev_left=filing:", ", ".join(FILING), "| CADL pos 0.42")
