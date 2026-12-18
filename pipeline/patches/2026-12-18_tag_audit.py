"""Dec 18 2026 universe audit after the AGEN tag error (owner review). Wrong modality / therapy-area tags change the DCF cost
category (margins, launch curve, exclusivity), so they are corrected here; plus two odds re-judgements from the same review.
- Modality: AGEN (Fc-enhanced anti-CTLA-4 + anti-PD-1), CTOR (IL-2R fusion toxin), COYA (IL-2 + CTLA4-Ig biologic), TRXB
  (TNFR2 agonist), NKTR (PEG-IL-2 conjugate) were 'Cell therapy'/'Small molecule' -> Antibody & protein; ENGN (EG-70, non-viral
  gene therapy) -> Gene therapy & editing; ORIC (oral EZH2 inhibitor) and BHC (larsucosterol) -> Small molecule.
- CRVS: lead is soquelitinib in PTCL (registrational), so the therapy area is lymphoid cancer, not skin.
- SRRK: prevalence had been inflated to 2M (an obesity pool) to clear a check, while the peak and $150K price are SMA-only.
- ANRO odds 27% -> 38%: the same molecule (pramipexole) beat placebo in TRD in PAX-D (n=207, Lancet Psychiatry 2025) and
  ALTO-207 met its endpoints in a 32-patient placebo-controlled Ph2a; ondansetron targets the nausea that limited dosing.
  Held below the price's ~60%: a 2b in TRD with high placebo response, then likely a Phase 3; ALTO-100's 2b failed.
- AGEN odds 15% -> 22%: 123-patient Ph1b in refractory MSS CRC (no liver mets) shows 21-month median OS and 33% 3-yr OS vs
  10-14 months historically, and neoadjuvant CTLA-4 + PD-1 gave pathological responses in pMMR colon cancer (NICHE, NEST).
  Held low: all single-arm; CTLA-4 combinations have mostly failed in metastatic MSS CRC; ROBBIN first patient Q1 2027 with an
  event-free-survival endpoint, so the test is years away."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p))
MOD = {"AGEN": "Antibody & protein", "IPHA": "Antibody & protein", "CTOR": "Antibody & protein", "COYA": "Antibody & protein", "TRXB": "Antibody & protein",
       "NKTR": "Antibody & protein", "ENGN": "Gene therapy & editing", "ORIC": "Small molecule", "BHC": "Small molecule"}
for r in D:
    t = r["ticker"]
    if t in MOD: r["modality"] = MOD[t]
    if t == "CRVS": r["ta"] = "Cancer blood lymphoid"
    if t == "SRRK":
        r["prevalence"] = 35000
        r["peak_basis"] = "SMA only (US+EU ~35K, on SMN therapy): ~8K treated x $150K = $1.2B; obesity muscle-preservation not valued"
    if t == "ANRO": r["pos"] = 0.38; r["inputs_reviewed"] = "2026-12-18"
    if t == "AGEN": r["pos"] = 0.22; r["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("tag audit applied")
