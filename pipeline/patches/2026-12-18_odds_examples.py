"""Dec 18 2026: worked examples of the odds framework (data/odds-framework.json, scripts/odds_framework.py).
Evidence recorded as likelihood ratios; scripts/odds_framework.py turns it into pos. Run the framework script after this."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
EV = {
 "ANRO": [  # ALTO-207 (pramipexole + ondansetron), Phase 2b in TRD
   {"f": "rct_replicated", "why": "Pramipexole beat placebo in TRD (PAX-D, n=207, Lancet Psychiatry 2025) and ALTO-207 met its Ph2a RCT (n=32)",
    "src": "https://www.businesswire.com/news/home/20250630531248/en/Alto-Neuroscience-Highlights-Peer-Reviewed-Publication-of-PAX-D-Study-in-The-Lancet-Psychiatry-Demonstrating-Robust-Clinical-Effects-of-Pramipexole-for-Patients-with-Treatment-Resistant-Depression"},
   {"f": "regulator_agreed", "why": "Dec 10 2026 FDA alignment on the Phase 3 plan", "src": "company release Dec 10 2026"},
   {"f": "high_placebo", "lr": 0.9, "why": "TRD placebo response is high; replicated controlled wins already offset part of it", "src": ""}],
 "VOR": [  # telitacicept, global Phase 3 in gMG
   {"f": "same_molecule_ph3_elsewhere", "why": "RemeGen's randomized placebo-controlled China Ph3 in gMG (n=114): MG-ADL -5.74 vs -0.91; approved in China for gMG",
    "src": "https://www.neurologylive.com/view/investigational-telitacicept-significantly-improves-myasthenia-gravis-outcomes-phase-3-study"}],
 "AGEN": [  # botensilimab + balstilimab, ROBBIN Phase 3 (neoadjuvant MSS colon)
   {"f": "single_arm_only", "why": "All BOT+BAL efficacy is single-arm (Ph1b n=123, NEST)", "src": "https://oncodaily.com/industry/agenus-626257"},
   {"f": "class_failure", "why": "CTLA-4 + PD-1 combinations have mostly failed randomized trials in metastatic MSS CRC (e.g. CO.26 modest)", "src": "https://www.cancernetwork.com/view/agenus-discontinues-phase-3-battman-trial-metastatic-mss-colorectal-cancer"}],
}
for t, ev in EV.items():
    I[t]["odds_ev"] = ev; I[t].pop("pos_override_why", None)
json.dump(D, open(p, "w"), ensure_ascii=False); print("odds examples recorded:", ", ".join(EV))
