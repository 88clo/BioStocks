"""Dec 18 2026, wave 2 group a12: odds framework evidence for ALNY BBTX CTY GLSI IRWD NGNE PMVP SNDX VCEL.
Evidence recorded as odds_ev (likelihood ratios, data/odds-framework.json); scripts/odds_framework.py turns it into pos.
Where the framework moved a judged pos by >10 points we checked which was right; in every case the judged value had
no name-specific evidence below the base rate (CTY, BBTX) or ignored a positive pivotal / FDA agreement (IRWD, NGNE,
PMVP, zilebesiran), so pos_fw is accepted (no pos_override_why). Approved leads keep judged launch odds with pos_comm_why.
Factual fixes: BBTX cash used gross IPO proceeds (now net per 424B4); GLSI Ph2b described as n=96 post-hoc (it was n=180,
ITT missed, per-treatment HER2 3+ subgroup prespecified); PMVP thesis quoted the Aug interim (46%, n=76) instead of the
Nov primary analysis (48%, n=65). Idempotent: sets values, replaces lists.
Sources:
  BBTX https://www.sec.gov/Archives/edgar/data/2044950/000162828026078023/ex991-bambusaxq32026quarte.htm
       https://www.sec.gov/Archives/edgar/data/0002044950/000162828026068563/bambusa-424b4.htm
  CTY  https://www.sec.gov/Archives/edgar/data/2143850/000110465926136757/tm2631755d1_ex99-1.htm
  IRWD https://www.sec.gov/Archives/edgar/data/1446847/000110465925034381/tm2512215d1_ex99-1.htm (FDA: confirmatory Ph3)
       https://www.sec.gov/Archives/edgar/data/1446847/000110465926123029/tm2629044d1_ex99-1.htm (STARS-2, filing 2029)
  NGNE https://www.sec.gov/Archives/edgar/data/1404644/000140464425000091/a202511_ngnecorporatepre.htm (FDA written agreement)
       https://www.sec.gov/Archives/edgar/data/1404644/000140464426000064/a202611_ngnecorporatepre.htm (8/10 met composite)
  PMVP https://www.sec.gov/Archives/edgar/data/1699382/000119312526470247/d169492dex991.htm
       https://www.sec.gov/Archives/edgar/data/1699382/000119312526376723/ (FDA supports AA strategy)
  SNDX https://www.sec.gov/Archives/edgar/data/1395937/000119312526443613/sndx-ex99_1.htm
  VCEL https://www.sec.gov/Archives/edgar/data/887359/000162828026070622/ex991earningsreleaseq32026.htm"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"
DOI = "https://doi.org/"

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def ev(t, items, stage=None):
    r = IX[t]; r["odds_ev"] = items; r.pop("pos_override_why", None)
    if stage: r["odds_stage_override"] = stage
    else: r.pop("odds_stage_override", None)
    r["inputs_reviewed"] = TODAY

def prog(t, name, **kw):
    for q in IX[t].get("programs") or []:
        if str(q.get("name", "")).startswith(name):
            q.update(kw); q.pop("pos_override_why", None); return
    raise SystemExit(f"{t}: program {name} not found")

# ---------------- ALNY (approved lead: pos_comm judged, why already recorded) ----------------
prog("ALNY", "zilebesiran", stage="Phase 3", odds_ev=[
    {"f": "rct_replicated", "why": "KARDIA-1 (mono) and KARDIA-2 (add-on) RCTs both cut SBP vs placebo at 3 months",
     "src": DOI + "10.1001/jama.2025.6681"},
    {"f": "surrogate_risk", "why": "Path runs through ZENITH (n=11,000 MACE outcomes, primary completion 2030); data so far are BP only",
     "src": "https://clinicaltrials.gov/study/NCT07181109"}])
prog("ALNY", "mivelsiran", stage="Phase 2", ta="Neuro", odds_ev=[
    {"f": "surrogate_risk", "lr": 0.9, "why": "CAA Ph2 (n=210, PCD Aug 2027) has no approved comparator; clinical benefit of APP knockdown unproven",
     "src": "https://clinicaltrials.gov/study/NCT06393712"}])

# ---------------- BBTX ----------------
ev("BBTX", [
    {"f": "mechanism_validated", "why": "Both arms validated in AD: IL-4Ra (Dupixent) and IL-31 (nemolizumab, ARCADIA 1/2 Ph3)",
     "src": DOI + "10.1016/S0140-6736(24)01203-0"},
    {"f": "rct_ph2_positive", "lr": 1.3, "why": "Small double-blind IV PoC vs placebo: EASI significant from week 1; SC and 12-wk data pending",
     "src": SEC + "2044950/000162828026078023/ex991-bambusaxq32026quarte.htm"}])
prog("BBTX", "BBT002", ta="Lung (COPD, CRSwNP)", odds_ev=[
    {"f": "mechanism_validated", "why": "IL-4Ra blockade proven in COPD (dupilumab BOREAS/NOTUS) and CRSwNP; IL-5 arm also validated",
     "src": DOI + "10.1016/j.chest.2025.01.029"}])
setv("BBTX", cash=227300000.0,
     cash_note="Sep 30 $57.2M + IPO net ~$170M (424B4: $152.4M net base; ~$17.7M net from the $19M option); Q4 burn not deducted",
     val_note="Odds ~26% (framework): Phase 1 immunology base, both targets validated in AD (Dupixent, nemolizumab) and a small "
              "double-blind PoC significant from week 1; quarterly dosing and benefit over Dupixent remain unproven.")

# ---------------- CTY ----------------
ev("CTY", [
    {"f": "mechanism_validated", "why": "FXI lowering beat enoxaparin in TKA RCTs: FXI-ASO (NEJM 2015), abelacimab, milvexian (NEJM 2021)",
     "src": DOI + "10.1056/NEJMoa2105872"},
    {"f": "class_failure", "lr": 0.7, "why": "Class outcomes mixed: asundexian inferior to apixaban in AF (OCEANIC-AF), positive in stroke",
     "src": DOI + "10.1056/NEJMoa2407105"}])
setv("CTY", val_note="Odds ~35% (framework, was 10%): Phase 1 base for a GalNAc siRNA; FXI lowering already beat enoxaparin in "
     "three TKA RCTs (CITY's first Ph2 setting), offset by mixed class outcomes (OCEANIC-AF failed). ASH: 61-95% FXI knockdown, "
     "~6-month durability. Cash adds the Oct IPO net (~$181.5M); shares include the IPO.")

# ---------------- GLSI ----------------
ev("GLSI", [
    {"f": "prior_failure_same_drug", "lr": 0.6, "why": "Ph2b (n=180) missed ITT DFS (88% vs 81%, P=0.43); gain only per-treatment HER2 3+ (P=0.08)",
     "src": DOI + "10.18632/oncotarget.11751"},
    {"f": "class_failure", "why": "Sister HER2 peptide + GM-CSF vaccine (nelipepimut-S) Ph3 PRESENT: no DFS difference, stopped",
     "src": DOI + "10.1158/1078-0432.CCR-18-2867"},
    {"f": "financing_risk", "lr": 0.8, "why": "Going-concern note: $5.9M cash at Sep 30 vs ~$3M quarterly burn; Ph3 needs new money",
     "src": SEC + "1799788/000149315226052438/form10-q.htm"}])
setv("GLSI",
     call_reason="Short: a Ph3 built on a Ph2b that missed its ITT endpoint (benefit only in a per-treatment subgroup), ~$6M of cash, priced at {cap}.",
     val_note="Odds ~17% (framework): FLAMINGO-01 rests on a 180-patient Ph2b that missed ITT DFS (P=0.43); the 100% vs 89% "
              "5-yr DFS was in per-treatment HER2 3+ patients (P=0.08), and the sister vaccine nelipepimut-S failed Ph3. "
              "Cash ~$6M with $2-4M quarterly burn: financing first.")

# ---------------- IRWD ----------------
ev("IRWD", [
    {"f": "pivotal_positive", "lr": 3, "why": "STARS Ph3 met its PS-volume primary, but FDA judged one trial insufficient: lower LR",
     "src": SEC + "1446847/000110465925034381/tm2512215d1_ex99-1.htm"},
    {"f": "cmc_risk", "why": "FDA ask followed PK showing delivered dose below plan (dose preparation/administration)",
     "src": SEC + "1446847/000110465925034381/tm2512215d1_ex99-1.htm"}])
setv("IRWD",
     call_reason="FDA wanted a second Ph3 (STARS-2, filing 2029) after STARS hit; $133M quarterly revenue; LINZESS faces a Medicare price cut (2027) and generics (2029).",
     val_note="LINZESS valued as a cash stream (~$220M/yr for ~3 years: Medicare negotiated price from 2027, generics 2029), not 3x sales. "
              "Apraglutide ~75% (framework, was 40%): STARS met its primary; FDA's request for STARS-2 followed under-dosing from "
              "dose preparation, not an efficacy miss. Third weekly GLP-2 entrant, $0.6B peak, filing 2029.")

# ---------------- NGNE ----------------
ev("NGNE", [
    {"f": "regulator_agreed", "why": "Written FDA agreement on Embolden design (single arm, baseline control, composite responder)",
     "src": SEC + "1404644/000140464425000091/a202511_ngnecorporatepre.htm"},
    {"f": "single_arm_only", "why": "Open-label, baseline-controlled; CGI-I is clinician-rated (8/10 Ph1/2 met it vs 9/25 needed)",
     "src": SEC + "1404644/000140464426000064/a202611_ngnecorporatepre.htm"},
    {"f": "safety_signal", "lr": 0.85, "why": "HLH at the dropped 3E15 dose; none at 1E15 (N=35)",
     "src": SEC + "1404644/000140464426000064/a202611_ngnecorporatepre.htm"}])
setv("NGNE",
     call_reason="The Ph1/2 was only n=10 (8 of 10 met the Embolden responder definition), so the 25-patient pivotal decides it.",
     val_note="Peak $1.5B: one-time AAV for Rett (~6-9K US patients, similar ex-US); ~500-600 treated a year at ~$2.5M at peak, "
              "not 4,000 a year. Odds ~44% (framework, was 35%): FDA agreed the single-arm design and the bar is 9 of 25 "
              "responders vs 8 of 10 in Ph1/2; open-label clinician-rated endpoint and the high-dose HLH case hold it below half.")

# ---------------- PMVP ----------------
ev("PMVP", [
    {"f": "pivotal_positive", "why": "PYNNACLE registrational Ph2: 48% ORR (n=65 PROC primary population), mDOR 10.4 mo",
     "src": SEC + "1699382/000119312526470247/d169492dex991.htm"},
    {"f": "single_arm_only", "why": "Single-arm ORR; accelerated approval needs a confirmatory trial underway",
     "src": SEC + "1699382/000119312526470247/d169492dex991.htm"},
    {"f": "regulator_agreed", "why": "Aug 2026: FDA interaction supports the accelerated-approval NDA strategy (Q1 2027)",
     "src": SEC + "1699382/000119312526376723/"}], stage="p3")
setv("PMVP",
     call_reason="Long: rezatapopt achieved a 48% response rate in TP53 Y220C ovarian cancer (n=65 primary analysis, mDOR 10.4 mo) with an NDA due Q1 2027, and the company trades below its {cash} of cash.")

# ---------------- SNDX / VCEL (approved leads: judged launch odds) ----------------
setv("SNDX", pos_comm_why="Revuforj ~$243M/yr r/r (+90% y/y); $1.3B needs frontline EVOLVE-2/REVEAL-ND wins and shares class with ziftomenib")
setv("VCEL", pos_comm_why="MACI +21%, FY26 guide $344-346M raised twice; $850M peak needs ~2.5x FY26 via Arthro, ankle and UK")

# theses.json (our tickers only)
tp = root / "data/theses.json"; T = json.load(open(tp)); TH = T["theses"]
if "PMVP" in TH:
    TH["PMVP"]["th_view"] = IX["PMVP"]["call_reason"]
if "GLSI" in TH:
    TH["GLSI"]["th_view"] = IX["GLSI"]["call_reason"]
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
json.dump(D, open(p, "w"), ensure_ascii=False)
print("w2-a12: odds evidence for ALNY(progs) BBTX CTY GLSI IRWD NGNE PMVP; pos_comm_why SNDX VCEL")
