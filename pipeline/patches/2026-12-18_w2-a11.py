"""Dec 18 2026, wave 2 group a11: odds framework evidence for ALMS BBOT CTMX GERN IRON NGEN PHAT SION UPB ZVRA.
Unapproved leads and judged programs get r.odds_ev (closed catalog, cited); scripts/odds_framework.py turns it into pos.
Approved leads (GERN PHAT ZVRA) stay outside the framework: their pos_comm_why already exists and was checked.
Where the framework differs from our judged pos by >10 points:
  ALMS 85%->95% accepted (filed NDA, two positive Ph3s vs apremilast, TYK2 class approved);
  UPB 38%->53% accepted (n=478 Ph2 RCT on the Ph3 endpoint, TSLP validated by Tezspire, EOP2 done; financing risk kept);
  NGEN 30%->41% accepted (tiny Ph2 and SCI class failures already weigh at 1.2 and 0.5);
  CTMX framework 6% (Ph1 base) overridden to 15%: the 56-patient expansion is a Ph2-sized read (see pos_override_why);
  IRON selcodebart (DISC-0974) program re-tagged to Oncology (myelofibrosis is a blood cancer in the BIO report): 17% vs 20%.
Factual fixes: ALMS NDA was submitted Dec 9 2026 (text said 'due'); IRON APOLLO topline was Oct 19 2026 (text said Nov 5) and
its catalyst entry is marked done; PHAT thesis catalyst no longer cites the EoE Ph2 topline that read out Nov 30;
BBOT stage_full still said 'data unchanged since Jan 7'.
Sources: SEC 8-K Ex.99.1 as cited per factor; FDA Drugs@FDA application pages for approved comparators."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"
DAF = "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo="
SEC = "https://www.sec.gov/Archives/edgar/data/"

EV = {
 "ALMS": [
  {"f": "mechanism_validated", "lr": 1.3, "why": "TYK2 class approved (Sotyktu 2022); low end because the filed base already prices efficacy",
   "src": DAF + "214958"}],
 "BBOT": [
  {"f": "mechanism_validated", "why": "KRAS G12C inhibition approved in NSCLC (sotorasib 2021, adagrasib 2022)", "src": DAF + "214665"},
  {"f": "biomarker_selected", "lr": 1.3, "why": "KRAS G12C-selected; low end as it overlaps the validated-target factor",
   "src": SEC + "1869105/000119312526455506/"}],
 "CTMX": [
  {"f": "single_arm_only", "lr": 1.0, "why": "All efficacy single-arm (Ph1 expansion); the Ph1 base already assumes no randomized data",
   "src": SEC + "1501989/000119312526449787/"}],
 "IRON": [
  {"f": "pivotal_positive", "why": "APOLLO Ph3 (n=183) met both co-primaries: PPIX -41.4% (p<0.0001), +12.2 h pain-free light (p=0.001)",
   "src": SEC + "1816736/000119312526424649/"},
  {"f": "regulator_agreed", "why": "APOLLO is the study FDA asked for in the Feb 2026 CRL; resubmission by YE2026",
   "src": SEC + "1816736/000119312526051504/"}],
 "NGEN": [
  {"f": "rct_ph2_positive", "lr": 1.2, "why": "CONNECT Ph1b/2a chronic cohort n~20: GRASSP +3.7 vs +0.4 (p=0.0155), secondary endpoint, tiny n",
   "src": SEC + "1751912/000110465926128401/"},
  {"f": "regulator_agreed", "why": "EOP2 alignment on RESTORE design (Apr 7 2026); Breakthrough designation (Nov 2026)",
   "src": SEC + "1751912/000110465926129692/"},
  {"f": "class_failure", "why": "SCI neuroregeneration RCTs have failed (VX-210 SPRING stopped for futility)",
   "src": "https://pubmed.ncbi.nlm.nih.gov/33559524/"},
  {"f": "financing_risk", "lr": 0.9, "why": "~US$56M cash vs Ph3 topline 1H28; ongoing warrant/ATM dilution",
   "src": SEC + "1751912/000110465926128401/"}],
 "SION": [
  {"f": "mechanism_validated", "lr": 1.3, "why": "CFTR correction validated (Trikafta); low end since NBD1 stabilization is unproven",
   "src": DAF + "212273"},
  {"f": "class_failure", "lr": 0.6, "why": "Sister NBD1 stabilizer SION-719 missed Ph2a (sweat chloride -1.0 mmol/L, p=0.7)",
   "src": SEC + "2036042/000119312526341230/"}],
 "UPB": [
  {"f": "rct_ph2_positive", "lr": 2.0, "why": "VALIANT n=478 RCT: AAER -56% at 100mg q12w (p<0.001), other doses also significant",
   "src": SEC + "2022626/000119312526045500/"},
  {"f": "mechanism_validated", "why": "TSLP pathway approved in severe asthma (Tezspire, 2021)", "src": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/761224s000lbl.pdf"},
  {"f": "regulator_agreed", "why": "EOP2 meetings done; FDA-discussed Ph3 (400mg q12w vs placebo), one per indication",
   "src": SEC + "2022626/000119312526377485/"},
  {"f": "financing_risk", "lr": 0.8, "why": "$207M cash funds through 2027 only; two Ph3s need a raise or partner",
   "src": SEC + "2022626/000119312526454405/"}],
}
for t, ev in EV.items():
    r = IX[t]; r["odds_ev"] = ev; r.pop("pos_override_why", None); r.pop("odds_stage_override", None)

# CTMX: framework (Ph1 oncology ADC) 6% understates a 56-patient expansion read; keep a judged 15% with the reason.
IX["CTMX"]["pos"] = 0.15
IX["CTMX"]["pos_override_why"] = ("Ph1 expansion (n=56 evaluable, 3 dose levels) is a Ph2-sized read: 32% cORR/7.1mo mPFS at 10mg/kg vs 1-6% ORR "
    "for 3L+ CRC standard care; Fast Track; registrational start guided 1H27. Ph2 oncology ADC base is 14%, so 15%, not 25%: "
    "no dose chosen, no randomized data, EpCAM tolerability at scale untested.")
IX["CTMX"]["val_note"] = ("15% odds, peak $3B. A 32% confirmed ORR in 3L+ colorectal cancer is far above approved options (1-6%), but it is "
    "single-arm Ph1 data without a chosen dose; EpCAM was historically limited by on-target toxicity, which masking addresses.")

# IRON selcodebart (DISC-0974): MF anemia, a blood-cancer indication -> Oncology area; single-arm Ph2, EOP2 done Nov 2026.
for q in IX["IRON"].get("programs") or []:
    if str(q.get("name", "")).startswith("DISC-0974"):
        q.update(ta="Cancer blood myeloid", modality="Antibody", prevalence=25000, odds_ev=[
            {"f": "single_arm_only", "why": "RALLY-MF Ph2 open-label: ORR 71-82%, MRR 43-77% across cohorts (small n)",
             "src": SEC + "1816736/000119312526498524/"},
            {"f": "regulator_agreed", "why": "EOP2 Nov 2026 aligned on ELEVATE-nTD/TD Ph3s, start by mid-2027",
             "src": SEC + "1816736/000119312526498524/"},
            {"f": "mechanism_validated", "lr": 1.3, "why": "Hepcidin lowering behind momelotinib's MF anemia benefit (approved 2023); partial",
             "src": DAF + "216873"}])
        q.pop("pos_override_why", None)

# Factual fixes
A = IX["ALMS"]
A["call_reason"] = "Long: envudeucitinib hit two Ph3s in psoriasis (PASI90 68.0% and 62.1% at week 24, beating apremilast), and the NDA was submitted Dec 9 2026."
A["val_note"] = ("Approval odds 95%: the NDA is filed on two positive Ph3s that beat apremilast, in a class (TYK2) the FDA has already approved. "
    "The commercial question is separate and sits in the $800M peak: a late oral entrant behind deucravacitinib, zasocitinib and icotrokinra.")
A["stage_full"] = ("NDA submitted Dec 9 2026 (plaque psoriasis; FDA acceptance ~Feb 2027), on ONWARD1/2 Ph3 (positive Jan 2026) and ONWARD3 "
    "48-wk extension (75% PASI90). Ph2b LUMUS in SLE missed (Sep 1 2026). Workforce cut ~1/3 Dec 9 2026.")
I = IX["IRON"]
I["stage_full"] = "Phase 3 APOLLO positive (Oct 19 2026); NDA resubmission planned by YE2026, FDA decision expected mid-2027"
I["efficacy"] = str(I.get("efficacy", "")).replace("APOLLO Ph3 (Nov 5 2026)", "APOLLO Ph3 (Oct 19 2026)")
for e in I.get("cat_sched") or []:
    if "APOLLO Ph3 topline" in str(e.get("e", "")):
        e.update(st="done", dd="2026-10-19", out="Met both co-primaries (PPIX -41.4%, +12.2 h pain-free light) and all secondaries",
                 src=SEC + "1816736/000119312526424649/"); e.pop("note", None)
U = IX["UPB"]
U["val_note"] = ("The TSLP pathway is validated by Tezspire, and VALIANT (n=478) cut exacerbations by 56%, in line with tezepelumab's Ph3; "
    "with FDA-discussed Ph3s, the framework gives 53%, net of funding risk beyond the runway through 2027. Peak $1.2B is ~30K patients "
    "at ~$40K net as a later TSLP entrant dosed every 3-6 months. Approval ~5 years out: Ph3s start Q1 2027 and readout around 2029-30.")
S = IX["SION"]
S["val_note"] = "9% odds; CF is well served by Trikafta and Alyftrek and the sister NBD1 add-on SION-719 failed. Priced at modulator parity (~$200K blended net)."
B = IX["BBOT"]
B["stage_full"] = ("Ph1 ONKORAS-101: BBO-8520 + pembrolizumab 75% ORR at 500 mg (53% across doses, n=17) in 2L+ G12Ci-experienced NSCLC "
    "(Nov 10 2026); BBO-11818 24% ORR in G12D PDAC and BBO-10203 56% DCR in CRC (Nov 30 2026); combo data through mid-2027.")

for t in "ALMS BBOT CTMX GERN IRON NGEN PHAT SION UPB ZVRA".split():
    IX[t]["inputs_reviewed"] = TODAY
json.dump(D, open(p, "w"), ensure_ascii=False)

# Theses (our tickers only)
tp = root / "data/theses.json"; T = json.load(open(tp)); TH = T["theses"]
if "ALMS" in TH:
    TH["ALMS"]["th_view"] = A["call_reason"]
    TH["ALMS"]["th_cat"] = "FDA acceptance of the NDA (~Feb 2027), PDUFA ~4Q27. We would cut on a refuse-to-file or if no commercial partner emerges before approval."
if "PHAT" in TH:
    TH["PHAT"]["th_cat"] = ("EoE End-of-Phase 2 meeting and FDA exclusivity determination (2Q27; EoE Ph2 was positive Nov 30). "
        "We would cut if exclusivity is lost early or quarterly sales growth stalls.")
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-a11: odds evidence for", ", ".join(EV), "+ IRON selcodebart; CTMX override 15%")
