"""Dec 18 2026 wave 2 (w2-a1): odds framework evidence for ABEO ALT BCAX CUVL GPCR JANX NKTX PRTA SPTX VIR.
Evidence recorded as likelihood ratios (data/odds-framework.json catalog); scripts/odds_framework.py turns it into pos.
Where pos_fw differs from our old judged pos by >10 points the framework was checked against the evidence and kept
(no override was needed: in each case the judged number had folded commercial/competitive risk into the odds, which
belongs in the peak, or had not priced the trial failures). Idempotent.
Gaps >10 pts, framework accepted:
- ALT 25% -> ~71%: MASH resolution +32-38 pts (larger than semaglutide's), GLP-1 validated in MASH, FDA-agreed Ph3; the
  fibrosis miss and noisy histology are recorded as evidence against. Crowding (semaglutide, resmetirom) is a peak question.
- GPCR 50% -> 85%: two positive placebo-controlled RCTs of a validated mechanism; every GLP-1 obesity Ph3 to date has met
  its weight endpoint. Residual risk is liver safety at Ph3 exposure (none seen so far).
- PRTA prasinezumab 40% -> 25%: two missed Ph2 primaries plus a failed anti-synuclein class peer.
- PRTA coramitug 35% -> ~48%: Ph3 cardiovascular base, Ph2 biomarker win offset by the 6MWD miss.
Factual fixes (sourced):
- ALT modality: pemvidutide is a peptide, not a small molecule (Altimmune 8-K Dec 19 2025: "a novel, investigational peptide").
- ABEO ABO-801: both completed Ph3s missed the co-primary symptom endpoint (Abeona 8-K Nov 9 2026); program now GI/small molecule
  for the framework (it inherited Derm / Cell therapy from the lead).
- VIR-5500: partnered with Astellas (50/50 US P/L, Vir pays 40% of development, ex-US double-digit royalties, $1.37B milestones;
  Vir/Astellas 8-K Feb 23 2026) but was valued as wholly owned; program ta/modality were inherited from the HDV lead.
- VIR lead: Norgine holds Europe/AU/NZ (mid-teen to high-twenties royalties, EUR 495M milestones, ~25% of ECLIPSE external
  costs; Vir 8-K Dec 16 2025) -> data/partners.json VIR (only our key).
- GPCR: the 2-3% AE discontinuation is with the 2.5 mg starting dose (OLE/body-composition); the core ACCESS Ph2b had 10.4%
  (Structure 8-K Dec 8 2025 / Mar 16 2026).
- PRTA coramitug: the Ph2 hit NT-proBNP but not the 6-minute-walk co-primary (Heart Fail Rev 2026, PMID 41801500); ta -> Cardio.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
PM = "https://pubmed.ncbi.nlm.nih.gov/"
SEC = {
 "ALT_dec25": "https://www.sec.gov/Archives/edgar/data/1326190/000110465925122724/tm2533869d1_ex99-1.htm",
 "ALT_reclaim": "https://www.sec.gov/Archives/edgar/data/1326190/000132619026000044/alt-20260728xex99d1.htm",
 "ALT_q3": "https://www.sec.gov/Archives/edgar/data/1326190/000132619026000067/alt-ex99d1.htm",
 "GPCR_dec25": "https://www.sec.gov/Archives/edgar/data/1888886/000110465925119095/tm2532078d2_ex99-1.htm",
 "GPCR_mar26": "https://www.sec.gov/Archives/edgar/data/1888886/000110465926028023/tm268880d1_ex99-1.htm",
 "ABEO_801": "https://www.sec.gov/Archives/edgar/data/318306/000149315226050606/ex99-1.htm",
 "VIR_ecl1": "https://www.sec.gov/Archives/edgar/data/1706431/000162828026071908/vir-20261108.htm",
 "VIR_ast": "https://www.sec.gov/Archives/edgar/data/1706431/000162828026010740/a20260223-q4ex991astellasv.htm",
 "VIR_nor": "https://www.sec.gov/Archives/edgar/data/1706431/000162828025057394/a2025-12_halopressrelease.htm",
 "VIR_q3": "https://www.sec.gov/Archives/edgar/data/1706431/000162828026070148/a20261104-q3ex991earningsr.htm",
 "JANX_q3": "https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm",
 "NKTX_acr": "https://www.sec.gov/Archives/edgar/data/1787400/000178740026000027/nktx-ex99_1.htm",
 "SPTX_q3": "https://www.sec.gov/Archives/edgar/data/2042347/000119312526442625/sptx-ex99_1.htm",
 "PRTA_q3": "https://www.sec.gov/Archives/edgar/data/1559053/000155905326000030/exhibit991q32026earningsre.htm",
}
PSMA_VALID = {"f": "mechanism_validated", "lr": 1.3, "why": "PSMA validated as a mCRPC target by Pluvicto (VISION Ph3 OS win); T-cell engager route unproven",
              "src": PM + "34161051/"}

EV = {
 "ALT": [
   {"f": "rct_ph2_positive", "why": "IMPACT Ph2b (n=212): MASH resolution 52-58% vs 20% placebo, p<0.0001", "src": PM + "41237796/"},
   {"f": "small_effect", "why": "Fibrosis co-primary missed: +5 to +8 pts vs placebo (p=0.27-0.59) at 24 wk", "src": PM + "41237796/"},
   {"f": "mechanism_validated", "lr": 1.5, "why": "GLP-1 agonism validated in MASH F2-F3 (semaglutide ESSENCE Ph3); glucagon arm unproven", "src": PM + "40305708/"},
   {"f": "regulator_agreed", "why": "Dec 2025 EOP2: FDA aligned on registrational Ph3 design (PERFORMA, AI-assisted reads)", "src": SEC["ALT_dec25"]},
   {"f": "high_placebo", "why": "28% placebo fibrosis response in IMPACT; biopsy reads noisy (Inventiva NATiV3 Dec 2026)", "src": PM + "41237796/"}],
 "BCAX": [
   {"f": "single_arm_only", "why": "All ficerafusp+pembro efficacy is single-arm Ph1/1b (HPV-neg n=28, cORR 54%)", "src": PM + "42102329/"},
   {"f": "mechanism_validated", "lr": 1.5, "why": "EGFR blockade validated in R/M HNSCC (cetuximab EXTREME OS win); TGF-b arm is not", "src": PM + "18784101/"},
   {"f": "class_failure", "lr": 0.6, "why": "1L pembro add-ons raised ORR but lost OS (LEAP-010: ORR 46 vs 25%, OS HR 1.15)", "src": PM + "41818638/"}],
 "GPCR": [
   {"f": "rct_replicated", "why": "Two placebo-controlled RCTs: ACCESS (n=230) 11.3% and ACCESS II (n=85) 16.3% PBO-adj, p<0.0001", "src": SEC["GPCR_mar26"]},
   {"f": "mechanism_validated", "why": "GLP-1 agonism approved for obesity (semaglutide STEP-1 etc.)", "src": PM + "33567185/"}],
 "JANX": [
   PSMA_VALID,
   {"f": "single_arm_only", "why": "JANX007 data are open-label Ph1a/1b only; still dose-optimising (Q3 2026)", "src": SEC["JANX_q3"]}],
 "NKTX": [
   {"f": "single_arm_only", "why": "Open-label Ntrust-2: myositis n=6, SSc n=7, Day-90 data", "src": SEC["NKTX_acr"]},
   {"f": "novel_modality", "why": "No allogeneic CAR-NK has been approved in any indication", "src": SEC["NKTX_acr"]}],
 "PRTA": [
   {"f": "prior_failure_same_drug", "why": "PASADENA Ph2 missed primary; PADOVA Ph2b missed (HR 0.84, p=0.066)", "src": SEC["PRTA_q3"]},
   {"f": "class_failure", "lr": 0.6, "why": "Anti-a-synuclein mAb cinpanemab (SPARK, n=357) stopped for lack of efficacy", "src": PM + "35921450/"}],
 "SPTX": [
   {"f": "mechanism_validated", "lr": 1.3, "why": "GABA-A neurosteroids approved in postpartum depression (zuranolone, brexanolone)", "src": PM + "37132201/"},
   {"f": "class_failure", "lr": 0.6, "why": "Zuranolone MOUNTAIN Ph3 in MDD missed its primary; MDD not approved", "src": PM + "36811520/"},
   {"f": "high_placebo", "why": "MDD trials carry high placebo response; GlyphAllo has no efficacy RCT yet", "src": SEC["SPTX_q3"]}],
 "VIR": [
   {"f": "pivotal_positive", "lr": 4, "why": "ECLIPSE 1 Ph3 met primary (44% vs 0%, p<0.0001); n=124, control = 12-wk deferral",
    "src": SEC["VIR_ecl1"]}],
}
for t, ev in EV.items():
    R[t]["odds_ev"] = ev; R[t].pop("pos_override_why", None)

# --- programs ---
def prog(t, name_start):
    for x in R[t].get("programs") or []:
        if x.get("name", "").startswith(name_start): return x
    raise KeyError((t, name_start))

a = prog("ABEO", "ABO-801")
a.update({"ta": "GI", "modality": "Small molecule",
          "note": "Fluticasone ODT for EoE; both completed Ph3s (n=361) missed the symptom co-primary; new Ph3 2Q27, topline YE28; low-to-mid-teens royalty to Ellodi",
          "odds_ev": [
   {"f": "prior_failure_same_drug", "why": "Two completed Ph3s (n=361) missed the co-primary symptom endpoint", "src": SEC["ABEO_801"]},
   {"f": "mechanism_validated", "why": "Swallowed topical steroid validated in EoE (budesonide oral suspension Ph3, approved)", "src": PM + "33887475/"}]})
a.pop("pos_override_why", None)

a = prog("ALT", "Pemvidutide in alcohol")
a.update({"ta": "Psych", "modality": "Peptide", "odds_ev": [
   {"f": "rct_ph2_positive", "why": "RECLAIM Ph2 met primary (heavy drinking days, p=0.0014) and FDA-registrational secondaries", "src": SEC["ALT_reclaim"]}]})

a = prog("PRTA", "BMS-986446")
a["odds_ev"] = [{"f": "class_failure", "why": "Anti-tau mAbs failed Ph2 (tilavonemab AD n=453; gosuranemab PSP n=486)", "src": PM + "36730056/"}]
a = prog("PRTA", "Coramitug")
a.update({"ta": "Cardio",
          "basis": "Ph3 CLEOPATTRA (n~1,280, primary completion 2029); amyloid depleter whose Ph2 cut NT-proBNP but not 6MWD; milestones only",
          "odds_ev": [
   {"f": "rct_ph2_positive", "lr": 1.2, "why": "Ph2 (n=105): NT-proBNP down vs placebo at 60 mg/kg", "src": PM + "41801500/"},
   {"f": "small_effect", "why": "Ph2 six-minute-walk co-primary and secondaries unchanged vs placebo", "src": PM + "41801500/"}]})

a = prog("VIR", "VIR-5500")
a.update({"ta": "Cancer GU", "modality": "Bispecific & multispecific", "odds_ev": [
   PSMA_VALID,
   {"f": "single_arm_only", "why": "Phase 1 open-label only; proof of concept + Fast Track, pivotal trials to start 2027", "src": SEC["VIR_q3"]}],
   "partner": {"terr": 0.6, "split": 0.5, "roy_in": 0.15, "dev_share": 0.4, "milestones": 685000000.0, "books_sales": "Astellas",
               "src": "Vir/Astellas 8-K Feb 23 2026", "why": "50/50 US P/L (US ~60% of mCRPC sales); tiered double-digit ex-US royalty (~15% assumed); Vir pays 40% of development; half of $1.37B milestones credited"}})

# --- leads: text / facts ---
R["ALT"]["modality"] = "Peptide"
R["CUVL"]["pos_comm_why"] = "FY26 sales flat at A$94M (~US$65M); $90M peak needs EU growth to outrun dersimelagon/bitopertin"
gp = "Long: aleniglipron gave 16.3% placebo-adjusted weight loss at 44 weeks with no plateau (AE discontinuation 2-3% with the 2.5 mg start, 10.4% in the core Ph2b), and {cash} of cash is about the whole {cap} cap."
R["GPCR"]["call_reason"] = gp
R["VIR"]["call_reason"] = "ECLIPSE 1 Ph3 met its primary and key secondary endpoints (Nov 8 2026); ECLIPSE 2/3 read out 1Q27 and filing is mid-2027."
R["VIR"]["val_note"] = ("Approval odds ~89%: ECLIPSE 1 met every endpoint (44% vs 0% composite, 79% undetectable HDV RNA) with clean safety; "
    "the control was a 12-week deferral and two more trials read out 1Q27. Norgine has Europe/AU/NZ for royalties. The three-way race "
    "(Hepcludex, Mirum brelovitug) is a share question in the peak: ~12K treated patients US/EU at ~$100K blended net = $1.2B.")
R["NKTX"]["val_note"] = "~12% odds: first autoimmune responses are strong (myositis 5/6, SSc 6/7) with no CRS/ICANS, but open-label, n=13 and no CAR-NK has been approved."
for t in EV.keys() | {"ABEO", "CUVL"}:
    R[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False)

# theses: GPCR th_view mirrors call_reason
tp = root / "data/theses.json"; T = json.load(open(tp))
if "GPCR" in T["theses"]:
    T["theses"]["GPCR"]["th_view"] = gp
    json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)

# partners.json: VIR lead (Norgine), only our key
pp = root / "data/partners.json"; P = json.load(open(pp))
P["VIR"] = {"program": "Tobevibart + elebsiran (HDV)", "books_sales": "Vir (US, ROW ex-China); Norgine (Europe, AU, NZ)",
            "terr": 0.6, "split": 1, "roy_in": 0.21, "dev_share": 0.75, "milestones": 285000000,
            "src": "Vir 8-K Dec 16 2025 (Norgine license)", "date": "2025-12-16",
            "why": "Norgine licensed Europe/AU/NZ (~40% of our HDV pool): mid-teen to high-twenties royalties (~21% mid), pays ~25% of ECLIPSE external costs; half of EUR 495M (~$570M) milestones credited"}
json.dump(P, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-a1: odds evidence for", ", ".join(sorted(EV)), "+ programs ABO-801, ALT AUD, BMS-986446, coramitug, VIR-5500")
