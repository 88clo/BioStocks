"""Dec 18 2026, wave 2 group o2: full review of ABCL ARMP BNTX CRMD EQ IDYA KURA MIST ORIC RANI STOK VRCA.
Each name rebuilt from its Q3 2026 10-Q / 8-K exhibits (SEC EDGAR) before comparing with our inputs; only sourced errors
changed. Odds recorded as evidence (odds_ev) for the framework (scripts/odds_framework.py); approved leads keep a
judged pos_comm with pos_comm_why. Partner terms for three leads are added to data/partners.json (IDYA, STOK, RANI only).
Idempotent: values are set, programs replaced by name, catalyst rows rebuilt from the current list.
After applying: python3 scripts/odds_framework.py && python3 scripts/build_pipeline_programs.py (judged programs replace
the default rows for ORIC-114 and RO7673396).

Main fixes
- EQ: modality was 'Vaccine & microbiome' for an oral small molecule (and the drug said 'preclinical' though Phase 1 dosed
  Oct 2026); shares 111.9M -> 147.0M (82.3M common + 64.7M pre-funded warrants, 10-Q cover); cash pro forma $72.0M.
- STOK: peak $1.8B assumed 30K patients worldwide at full value to Stoke. Biogen holds ex-US/Canada/Mexico rights (low
  double-digit to high-teens royalty, Stoke pays 70% of development): peak ~$1.0B on the pool table, partner terms added.
- IDYA: Servier holds ex-US darovasertib rights (mid-teens to low-twenties royalty); NDA accepted with priority review,
  PDUFA May 30 2027. Added IDE849 (DLL3 ADC, Ph3 start) and the adjuvant Ph3 as judged programs; the default
  'RO7673396' row (Roche's pan-RAS drug, not IDEAYA's) is suppressed.
- RANI: RT-114 profits are shared 50/50 with ProGen (10-Q); $35M offering Dec 10-11 (61.3M shares/PFWs) not reflected.
- KURA: frontline program was valued 100% owned although the Kyowa Kirin 50/50 US split applies; Oberland $50M loan
  (Nov 9, Hercules repaid) moved to debt/cash; share count below the 10-Q cover.
- BNTX: HER2 ADC peak $2B -> $0.6B (DYNASTY-Breast02 PFS gain 'modest', more ILD incl. fatal; company: benefit 'limited');
  autogene cevumeran moves to royalties from Jan 2027 (Roche option) and the CRC Ph2 was stopped early; $205M PRV paid Dec 8.
- ORIC: enozertinib was a Phase 1 default row and described as J&J-partnered; ORIC owns it and starts Redwood-1 Ph3 1H27.
- VRCA: modality 'ADC & radioconjugate' for an oncolytic peptide; prevalence 22M was the common-warts number; YCANTH
  (approved, molluscum) and its common-warts Ph3 (COVE-2 topline Q1 2027) were not valued.
- MIST: call text began 'Long:' on an AVOID call; AFib-RVR Ph3 added as a judged program.
- RANI modality 'Antibody & protein' -> 'Peptide' (PG-102 is a GLP-1/GLP-2 agonist).
- ABCL: 3.08M pre-funded warrants missing from the share count. CRMD: 'lot' text belonged to another company.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
R = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"


def setprog(r, progs, drop=()):
    names = {x["name"] for x in progs} | set(drop)
    r["programs"] = [x for x in (r.get("programs") or []) if x.get("name") not in names] + progs


def shares(r, m, why):
    px = r.get("price")
    inp = r.setdefault("inputs", {})
    inp["fd_shares_m"] = m
    inp["shares_why"] = why
    if px:
        r["mc"] = px * m * 1e6


# ---------------- ABCL ----------------
r = IX["ABCL"]
shares(r, 329.69, "326.62M common (10-Q cover Nov 4 2026) + 3.08M pre-funded warrants from the Aug 2026 offering")
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 2.0, "why": "Randomized DB Ph2 (n=92) met freq+severity at wk4; placebo-adj -5.3/day, ~2x approved NK3 drugs",
     "src": SEC + "1703057/000170305726000053/a2026-08x10abcl635phase2.htm"},
    {"f": "mechanism_validated", "why": "NK3R antagonism approved for VMS (fezolinetant, elinzanetant); ABCL635 data in line or better",
     "src": SEC + "1703057/000170305726000053/a2026-08x10abcl635phase2.htm"},
]
r.pop("pos_override_why", None)
r["val_note"] = ("Odds from the framework (Ph2 base, positive randomized Ph2, validated NK3 mechanism); peak $1.5B judged: a monthly "
                 "injection arriving third behind two approved oral NK3 antagonists. Late-stage start 2027.")
r["call_reason"] = ("Positive randomized Ph2 for ABCL635 (83% vs 33% fewer hot flashes at week 4 after one dose) de-risks the first owned "
                    "asset; ~$764M cash plus Jazz and Vertex T-cell-engager deals floor the downside. Ph3 starts 2027.")
r["inputs_reviewed"] = R

# ---------------- ARMP ----------------
r = IX["ARMP"]
r["odds_ev"] = [
    {"f": "regulator_agreed", "why": "FDA Breakthrough Therapy designation (Sep 2026) for adjunct complicated SAB",
     "src": SEC + "921114/000110465926126274/armp-ex99d1.htm"},
    {"f": "novel_modality", "why": "No phage therapy approved anywhere; diSArm Ph2a efficacy was exploratory (primary = safety)",
     "src": SEC + "921114/000110465926126274/armp-ex99d1.htm"},
    {"f": "class_failure", "lr": 0.7, "why": "Adjunct anti-staph biologic exebacase (phage lysin) Ph3 DISRUPT stopped for futility",
     "src": "https://pubmed.ncbi.nlm.nih.gov/38297916/"},
    {"f": "financing_risk", "lr": 0.75, "why": "$18.3M cash vs $178M of loans due within a year; Ph3 cost not funded beyond DoW award",
     "src": SEC + "921114/000110465926126274/armp-ex99d1.htm"},
]
r.pop("pos_override_why", None)
r["debt_note"] = ("Sep 30 2026: Innoviva convertible loan $94.3M (fair value, current) + term debt $83.9M current + $43.3M "
                  "non-current; the convertible's fair value moves with the share price")
r["cat_sched"] = [
    {"t": "2H26", "e": "AP-SA02 Ph3 superiority study start (complicated S. aureus bacteremia), pending FDA protocol concurrence",
     "k": 1, "s": "2026-07-01", "d": "2026-12-31", "lab": "2H26", "p": 2, "st": "up",
     "note": "protocol revisions submitted; not started as of Nov 12 2026", "src": "Q3 2026 release Nov 12 2026"},
    {"t": "Sep 14", "e": "FDA Breakthrough Therapy designation for AP-SA02", "s": "2026-09-14", "d": "2026-09-14", "lab": "Sep 14",
     "p": 5, "st": "done", "out": "granted", "dd": "2026-09-14", "src": SEC + "921114/000110465926107253/"},
]
r["inputs_reviewed"] = R

# ---------------- BNTX ----------------
r = IX["BNTX"]
r["cash"] = 18.588e9 - 0.205e9
r["cash_note"] = ("Sep 30 2026 EUR 16.16B cash and securities (~$18.59B) less the $205M priority review voucher bought from "
                  "Scholar Rock (closed Dec 8 2026); $1B ADS buyback ongoing ($463M done by Sep 30)")
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.3, "why": "PD-1xVEGF class: ivonescimab beat pembrolizumab on PFS in PD-L1+ NSCLC (HARMONi-2, China)",
     "src": "https://pubmed.ncbi.nlm.nih.gov/40057343/"},
    {"f": "single_arm_only", "lr": 0.9, "why": "Pumitamig's own NSCLC data are Ph2 single-arm cohorts; randomized readouts still ahead",
     "src": SEC + "1776985/000177698526000080/a99120261103_bntxq32026pre.htm"},
]
r.pop("pos_override_why", None)
setprog(r, [
    {"name": "HER2 ADC trastuzumab pamirtecan (with Duality)", "peak": 600e6, "pos": 0.45, "y": 2, "kind": "pipeline",
     "stage": "Phase 3", "modality": "ADC & radioconjugate",
     "note": "DYNASTY-Breast02 met PFS but 'modest', more ILD incl. fatal; BLA under discussion; EC Ph3 ongoing (Q3 2026 release)",
     "odds_ev": [
         {"f": "pivotal_positive", "lr": 3.0, "why": "DYNASTY-Breast02 Ph3 met PFS vs chemo (HR+/HER2-low mBC), effect modest",
          "src": SEC + "1776985/000177698526000080/a99120261103_bntxq32026pre.htm"},
         {"f": "small_effect", "lr": 0.6, "why": "Company: 'statistically significant, yet modest' PFS; benefit 'limited' vs current options",
          "src": SEC + "1776985/000177698526000080/a99120261103_bntxq32026pre.htm"},
         {"f": "safety_signal", "lr": 0.7, "why": "Higher ILD rate than prior trials, with some grade 3-5 (fatal) events",
          "src": SEC + "1776985/000177698526000080/a99120261103_bntxq32026pre.htm"}]},
    {"name": "mRNA cancer vaccines (autogene cevumeran)", "peak": 1500e6, "pos": 0.15, "y": 4, "kind": "pipeline",
     "stage": "Phase 2", "modality": "RNA (siRNA, ASO, mRNA)",
     "note": "Roche option exercised: Genentech bears R&D from Jan 1 2027, BioNTech royalties only (rate undisclosed; 10% judged); CRC Ph2 stopped early, PDAC Ph2 enrolled",
     "partner": {"terr": 0, "roy_in": 0.10, "dev_share": 0, "books_sales": "Genentech",
                 "src": "Q3 2026 release Nov 3 2026", "why": "royalty rate not disclosed; 10% judged"},
     "odds_ev": [
         {"f": "prior_failure_same_drug", "lr": 0.7, "why": "Randomized adjuvant ctDNA+ CRC Ph2 terminated early (reason not stated)",
          "src": SEC + "1776985/000177698526000080/a99120261103_bntxq32026pre.htm"}]},
])
r["val_note"] = ("Most of the value is the ~$18.4B of cash. Pumitamig (shared 50/50 with BMS) is in seven Ph3s; the HER2 ADC's "
                 "first Ph3 win was modest with more lung toxicity (peak cut to $0.6B); autogene cevumeran is now a royalty.")
r["call_reason"] = ("Large cash (~$18.4B vs a ~$20.6B cap) and a pumitamig Ph3 program shared with BMS; the HER2 ADC's Ph3 benefit was "
                    "modest and COVID revenue keeps shrinking.")
cs = [e for e in (r.get("cat_sched") or []) if not e.get("e", "").startswith(("Gotistobart PRESERVE-003", "DYNASTY-Breast02",
                                                                              "Q4 2026 results"))]
cs += [
    {"t": "2026-27", "e": "Gotistobart PRESERVE-003 Ph3 stage-2 interim (2L squamous NSCLC; IDMC decides unblinding)",
     "s": "2026-12-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": "Q3 2026 release Nov 3 2026"},
    {"t": "Oct 26", "e": "DYNASTY-Breast02 Ph3 topline (trastuzumab pamirtecan, HR+/HER2-low mBC)", "s": "2026-10-26",
     "d": "2026-10-26", "lab": "Oct 26", "p": 5, "st": "done", "dd": "2026-10-26",
     "out": "met PFS but modest; higher ILD incl. fatal; BLA under discussion", "src": SEC + "1776985/000177698526000080/a99120261103_bntxq32026pre.htm"},
    {"t": "3/2/27", "e": "Q4 2026 results and 2027 guidance", "s": "2027-03-02", "d": "2027-03-02", "lab": "Mar 2 '27", "p": 5,
     "st": "up", "src": "Q3 2026 release Nov 3 2026"},
]
r["cat_sched"] = cs
r["inputs_reviewed"] = R

# ---------------- CRMD ----------------
r = IX["CRMD"]
r["lot"] = "Prevention: catheter-lock solution in hemodialysis (DefenCath); hospital anti-infectives (Melinta portfolio)"
r["pos_comm_why"] = ("Valued on sales: Q3 product revenue $48.6M (DefenCath $17.2M incl. a $5M one-off, post-TDAPA add-on $2.37) "
                     "ex $5.9M BARDA; FY26 guide $325-345M; Heron (Q1 2027 close) not yet included")
r["debt_note"] = "Sep 30 2026 balance sheet; Heron deal adds a $75M Pharmakon term loan, $145M cash out and 14.58M shares at close (Q1 2027)"
r["inputs_reviewed"] = R

# ---------------- EQ ----------------
r = IX["EQ"]
r["modality"] = "Small molecule"
r["drug"] = "EQ504 — oral colon-targeted AhR modulator (Phase 1, first dosed Oct 2026)"
r["cash"] = 72.0e6
r["cash_note"] = "pro forma: Sep 30 $53.3M + ~$20M milestone closing of the Aug 2025 private placement (Oct 26 2026); runway into 2029"
shares(r, 147.01, "82.32M common (10-Q cover Nov 9 2026) + 50.95M (Aug 2025 placement) + 13.74M (Mar 2026 placement) pre-funded warrants")
r["odds_ev"] = [
    {"f": "financing_risk", "lr": 1.0, "why": "Funded into 2029, past the Q2 2027 Ph1 and the 2H27 UC proof-of-concept start",
     "src": SEC + "1746466/000119312526458379/eq-ex99_1.htm"},
]
r.pop("pos_override_why", None)
r["call_reason"] = ("EQ504 (oral AhR modulator) only entered Phase 1 in October; proof-of-mechanism data (colon biopsies) come in "
                    "Q2 2027 and a UC proof-of-concept study starts 2H27. Cash ~$72M, funded into 2029.")
r["val_note"] = "Phase 1 base-rate odds (no efficacy data yet); peak $700M judged for an oral UC agent."
r["inputs_reviewed"] = R

# ---------------- IDYA ----------------
r = IX["IDYA"]
r["odds_ev"] = [
    {"f": "regulator_agreed", "lr": 1.1, "why": "NDA accepted with priority review (RTOR), PDUFA May 30 2027",
     "src": "https://www.cancernetwork.com/view/fda-accepts-nda-for-darovasertib-crizotinib-in-metastatic-uveal-melanoma"},
]
r.pop("pos_override_why", None)
r["stage_full"] = ("NDA accepted with priority review (RTOR), PDUFA May 30 2027 (OptimUM-02 randomized: PFS significantly longer, "
                   "ORR 37% vs 6%). Servier holds ex-US rights.")
r["catalyst"] = "Darovasertib + crizotinib PDUFA May 30 2027 (1L HLA-A2-negative metastatic uveal melanoma); IDE849 Ph3 starts"
r["cat_sched"] = [
    {"t": "5/30/27", "e": "Darovasertib + crizotinib PDUFA (metastatic uveal melanoma, priority review)", "k": 1,
     "s": "2027-05-30", "d": "2027-05-30", "lab": "May 30 '27", "p": 5, "st": "up",
     "src": "https://www.cancernetwork.com/view/fda-accepts-nda-for-darovasertib-crizotinib-in-metastatic-uveal-melanoma"},
    {"t": "Nov 30", "e": "FDA acceptance of the darovasertib + crizotinib NDA", "s": "2026-11-30", "d": "2026-11-30",
     "lab": "Nov 30", "p": 5, "st": "done", "dd": "2026-11-30", "out": "accepted, priority review, PDUFA May 30 2027",
     "src": "https://www.cancernetwork.com/view/fda-accepts-nda-for-darovasertib-crizotinib-in-metastatic-uveal-melanoma"},
    {"t": "YE26/1Q27", "e": "IDE849 (DLL3 TOP1 ADC) first global Ph1/2 data; two Ph3 starts (post-tarlatamab ES-SCLC, NEC)",
     "s": "2026-12-01", "d": "2027-03-31", "lab": "1Q27", "p": 3, "st": "up", "src": SEC + "1676725/000119312526444225/idya-ex99_1.htm"},
    {"t": "2027", "e": "IDE034 (B7H3/PTK7 ADC) first data; IDE892+IDE397 expansion 1H27", "s": "2027-01-01", "d": "2027-12-31",
     "lab": "2027", "p": 1, "st": "up", "src": SEC + "1676725/000119312526444225/idya-ex99_1.htm"},
]
r["call_reason"] = ("Darovasertib + crizotinib has a May 30 2027 PDUFA after a positive randomized Ph3 (OptimUM-02); IDEAYA keeps the US "
                    "and gets mid-teens to low-twenties royalties from Servier ex-US. At ~$2.7B vs $1.15B cash the rest is IDE849 "
                    "(DLL3 ADC, Ph3 starting) and the MTAP pipeline.")
setprog(r, [
    {"name": "IDE849 (DLL3 TOP1 ADC, Hengrui-licensed) 2L+ ES-SCLC / NEC", "peak": 800e6, "pos": 0.2, "y": 4, "kind": "pipeline",
     "stage": "Phase 2", "modality": "ADC & radioconjugate",
     "note": "ex-Greater China rights; Ph3 (post-tarlatamab ES-SCLC, n=400) starting; Hengrui mid-single to low-double-digit royalty",
     "partner": {"terr": 1, "split": 1, "roy_out": 0.08, "src": "10-Q Q3 2026", "why": "royalty to Hengrui, mid-single to low-double digits"},
     "odds_ev": [
         {"f": "single_arm_only", "why": "Efficacy from Hengrui's single-arm China Ph1 (2L SCLC mOS 17.4 mo)",
          "src": SEC + "1676725/000119312526444225/idya-ex99_1.htm"},
         {"f": "mechanism_validated", "lr": 1.3, "why": "DLL3 is a validated SCLC target (tarlatamab approved); modality differs",
          "src": SEC + "1676725/000119312526444225/idya-ex99_1.htm"},
         {"f": "class_failure", "lr": 0.8, "why": "Earlier DLL3 ADC rova-T failed Ph3 in SCLC (different payload)",
          "src": "https://clinicaltrials.gov/study/NCT03061812"}]},
    {"name": "Darovasertib + crizotinib adjuvant primary uveal melanoma (OptimUM-011)", "peak": 250e6, "pos": 0.5, "y": 5,
     "kind": "pipeline", "stage": "Phase 3",
     "note": "Ph3 ~450 pts, 12 months vs observation, RFS primary; same Servier ex-US royalty",
     "partner": {"terr": 0.6, "split": 1, "roy_in": 0.18, "src": "10-Q Q3 2026", "why": "Servier ex-US, mid-teens to low-twenties royalty"},
     "odds_ev": [
         {"f": "same_molecule_ph3_elsewhere", "lr": 1.6, "why": "Same regimen won a randomized Ph3 in metastatic uveal melanoma (OptimUM-02)",
          "src": SEC + "1676725/000119312526444225/idya-ex99_1.htm"}]},
    {"name": "RO7673396", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "Roche's pan-RAS inhibitor (RG6505) combined with IDE892; not an IDEAYA asset; listed only to stop the default row"},
])
r["inputs_reviewed"] = R

# ---------------- KURA ----------------
r = IX["KURA"]
r["cash"] = 492.1e6 + 50e6 + 5e6 - 9.833e6
r["cash_note"] = ("pro forma: Sep 30 $492.1M + $50M Oberland term loan + $5M Oberland equity (Nov 9 2026) - ~$9.8M Hercules loan "
                  "repaid at closing; up to $225M more debt available in tranches")
r["debt"] = 50e6
r["debt_note"] = ("Oberland term loan $50M (Nov 9 2026, 7 yrs, 6.95-8.95%, half PIK for 3 yrs) plus a single-digit US Komzifti royalty "
                  "from Oct 2028 capped at 20% of principal; Hercules repaid (10-Q subsequent events)")
shares(r, 91.88, "10-Q cover Nov 6 2026 (91.88M), before ~$5M of Oberland equity")
r["pos_comm_why"] = ("Q3 net sales $13.9M (+53% q/q, ~150 new starts, majority of menin new starts in R/R NPM1m) = ~$56M run-rate "
                     "vs a $450M relapsed peak, shared with Revuforj")
for x in r.get("programs") or []:
    if x.get("name") == "Ziftomenib frontline combos (KOMET-017)":
        x["stage"] = "Phase 3"
        x["partner"] = {"terr": 0.65, "split": 0.5, "roy_in": 0.15, "books_sales": "Kura (US); Kyowa Kirin (ex-US)",
                        "src": "10-Q Q3 2026", "why": "same Kyowa Kirin terms as Komzifti: 50/50 US profit, ex-US royalty"}
        x["odds_ev"] = [
            {"f": "same_molecule_ph3_elsewhere", "lr": 1.5, "why": "Ziftomenib approved in R/R NPM1m AML (single-arm KOMET-001), same biology",
             "src": SEC + "1422143/000119312526455416/kura-ex99_1.htm"},
            {"f": "biomarker_selected", "why": "NPM1-mutant patients only; menin inhibition targets the NPM1 program",
             "src": SEC + "1422143/000119312526455416/kura-ex99_1.htm"},
            {"f": "single_arm_only", "why": "Frontline combination data (KOMET-007) are single-arm",
             "src": SEC + "1422143/000119312526455416/kura-ex99_1.htm"}]
        x.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# ---------------- MIST ----------------
r = IX["MIST"]
r["call_reason"] = ("CARDAMYST (PSVT) sold $1.0M in Q3, nine months after launch (+73% q/q, ~3,400 scripts); $143M of RTW convertible "
                    "and royalty financing sits against {cash} of cash. AFib-RVR Ph3 reads out 2H 2028.")
r["debt_note"] = ("RTW senior secured convertible notes $60.2M (PIK to Mar 2029) + royalty financing obligation $82.8M, repaid only "
                  "from US CARDAMYST royalties (10-Q Sep 30 2026)")
setprog(r, [
    {"name": "Etripamil AFib-RVR (ReVeRA-301 Ph3)", "peak": 250e6, "pos": 0.5, "y": 3, "kind": "pipeline", "stage": "Phase 3",
     "ta": "Cardio",
     "note": "topline 2H 2028; addressable 3-4M US (company); judged peak limited by the slow PRN nasal launch in PSVT",
     "odds_ev": [
         {"f": "rct_ph2_positive", "why": "ReVeRA-201 randomized DB Ph2 (n=56): VR -29.9 bpm vs placebo within 60 min, p<0.0001",
          "src": "https://pubmed.ncbi.nlm.nih.gov/37950726/"},
         {"f": "mechanism_validated", "lr": 1.5, "why": "L-type calcium blockers (IV diltiazem/verapamil) are approved for AF rate control",
          "src": "https://pubmed.ncbi.nlm.nih.gov/37950726/"},
         {"f": "prior_failure_same_drug", "lr": 0.7, "why": "Etripamil missed its primary in PSVT (NODE-301) before RAPID succeeded",
          "src": "https://clinicaltrials.gov/study/NCT03464019"}]},
])
r["inputs_reviewed"] = R

# ---------------- ORIC ----------------
r = IX["ORIC"]
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "Efficacy is Ph1b landmark rPFS (59% at 8-10 mo, n~18); Himalayas-1 randomized Ph3 enrolling",
     "src": SEC + "1796280/000119312526463506/oric-ex99_1.htm"},
]
r.pop("pos_override_why", None)
r["catalyst"] = "Himalayas-1 Ph3 enrolling (rPFS primary, readout before 2H 2028 runway end); enozertinib Redwood-1 Ph3 start 1H 2027"
r["cat_sched"] = [
    {"t": "Nov 16", "e": "2H 2026 rinzimetostat program update", "s": "2026-11-16", "d": "2026-11-16", "lab": "Nov 16", "p": 5,
     "st": "done", "dd": "2026-11-16",
     "out": "post-abi landmark rPFS 59% at 8-10 mo (mevrometostat 63%); no grade 4/5 AEs; Himalayas-1 initiated",
     "src": SEC + "1796280/000119312526463506/oric-ex99_1.htm"},
    {"t": "1H27", "e": "Enozertinib Redwood-1 Ph3 start (1L EGFR atypical NSCLC, ~360 pts vs osimertinib/afatinib)", "k": 1,
     "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 3, "st": "up", "src": SEC + "1796280/000119312526463506/oric-ex99_1.htm"},
    {"t": "mid-27", "e": "Enozertinib 1L exon20 monotherapy and SC amivantamab / chemo combination data", "s": "2027-04-01",
     "d": "2027-09-30", "lab": "mid-27", "p": 2, "st": "up", "src": SEC + "1796280/000119312526463506/oric-ex99_1.htm"},
    {"t": "ongoing", "e": "Rinzimetostat Himalayas-1 Ph3 enrollment (~600 pts, post-abiraterone mCRPC)", "st": "und"},
]
setprog(r, [
    {"name": "ORIC-114 (enozertinib) 1L EGFR atypical NSCLC", "peak": 650e6, "pos": 0.3, "y": 4, "kind": "pipeline",
     "stage": "Phase 2", "pool_key": "nsclc_pacc",
     "note": "wholly owned (J&J supplies amivantamab only); Ph1b 1L ORR 84% (BICR 80%), CNS ORR 70%; Redwood-1 Ph3 1H27; "
             "peak: US 4K x 40% x ~$250K x ~1.3 yr + EU5",
     "odds_ev": [
         {"f": "biomarker_selected", "why": "EGFR PACC/L861X mutation-selected patients",
          "src": SEC + "1796280/000119312526463506/oric-ex99_1.htm"},
         {"f": "single_arm_only", "why": "All efficacy is single-arm Ph1b; Ph3 vs osimertinib/afatinib still to run",
          "src": SEC + "1796280/000119312526463506/oric-ex99_1.htm"}]},
])
r["inputs_reviewed"] = R

# ---------------- RANI ----------------
r = IX["RANI"]
r["modality"] = "Peptide"  # PG-102 is a GLP-1/GLP-2 dual agonist (10-Q), not an antibody
r["cash"] = 45.3e6 + 32.5e6
r["cash_note"] = ("pro forma: Sep 30 $45.3M + ~$32.5M net of the $35.0M registered direct offering (Dec 10-11 2026; net estimated "
                  "after ~7% fees)")
shares(r, 200.76, "115.49M Class A + 23.97M Class B (10-Q cover Oct 31 2026) + 56.04M shares and 5.25M pre-funded warrants (Dec 11 2026)")
r["peak_basis"] = "Oral GLP-1/GLP-2 (RT-114) obesity: ~150K pts x $10K = $1.5B judged; profits split 50/50 with ProGen"
r["odds_ev"] = [
    {"f": "novel_modality", "why": "Robotic oral-injection capsule; no approved precedent; efficacy (weight) data not yet run",
     "src": SEC + "1856725/000119312526453804/rani-ex99_1.htm"},
    {"f": "cmc_risk", "lr": 0.85, "why": "Commercial device manufacturing not yet automated; FDA Emerging Technology Program engagement",
     "src": SEC + "1856725/000119312526453804/rani-ex99_1.htm"},
]
r.pop("pos_override_why", None)
r["val_note"] = ("Phase 1 odds with a novel device and unproven manufacturing; RT-114 profits are shared 50/50 with ProGen. "
                 "Cash ~$78M after the Dec 2026 $35M raise (61M new shares); Innovent oral IL-23 (picankibart) licensed in Dec 2026, "
                 "IND within 18 months.")
r["call_reason"] = "The RaniPill has bioavailability data but no weight-loss data; a $35M raise in December added ~44% more shares."
r["inputs_reviewed"] = R

# ---------------- STOK ----------------
r = IX["STOK"]
r["prevalence"] = 15000
r["peak_sales"] = 1.0e9
r["peak_basis"] = "US 7K x 40% x $250K + EU5 8K x 30% x $120K (Biogen sells, royalty) = ~$1.0B; pool table"
r["odds_ev"] = [
    {"f": "regulator_agreed", "why": "Breakthrough Therapy designation; FDA aligned on NDA plan incl. Vineland-3 endpoint (Oct 2026)",
     "src": SEC + "1623526/000119312526437775/stok-ex99_1.htm"},
    {"f": "biomarker_selected", "lr": 1.4, "why": "Confirmed non-gain-of-function SCN1A variants; ASO upregulates the wild-type allele",
     "src": SEC + "1623526/000119312526437775/stok-ex99_1.htm"},
    {"f": "single_arm_only", "why": "Seizure reduction from open-label Ph1/2 and OLE; sham-controlled EMPEROR reads Q3 2027",
     "src": SEC + "1623526/000119312526437775/stok-ex99_1.htm"},
]
r.pop("pos_override_why", None)
r["call_reason"] = ("Zorevunersen's durable seizure cuts plus cognitive gains in open-label studies argue for the call, with no approved "
                    "disease-modifier in SCN1A Dravet; EMPEROR (162 pts, sham-controlled) reads Q3 2027. Stoke keeps the US; Biogen "
                    "pays a low double-digit to high-teens royalty ex-US.")
r["val_note"] = ("Peak $1.0B worldwide (was $1.8B on 30K patients, which overstated the pool and credited ex-US sales in full); "
                 "Stoke books US/Canada/Mexico and a royalty elsewhere.")
cs = [e for e in (r.get("cat_sched") or []) if not e.get("e", "").startswith("STK-002")]
cs.append({"t": "1H27", "e": "STK-002 (ADOA) OSPREY Ph1 safety/efficacy data, cohorts 3-4", "s": "2027-01-01", "d": "2027-06-30",
           "lab": "1H27", "p": 2, "st": "up", "src": SEC + "1623526/000119312526437775/stok-ex99_1.htm"})
r["cat_sched"] = cs
r["inputs_reviewed"] = R

# ---------------- VRCA ----------------
r = IX["VRCA"]
r["modality"] = "Peptide"
r["prevalence"] = 300000
r["drug"] = "VP-315 (ruxotemitide) — intratumoral oncolytic peptide; + YCANTH (cantharidin, approved for molluscum)"
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "Ph2 in BCC was open-label (51% complete histologic clearance); Ph3 needs placebo control",
     "src": SEC + "1660334/000119312526458527/d144356dex991.htm"},
    {"f": "financing_risk", "lr": 0.7, "why": "VP-315 Ph3 unfunded; runway to Q4 2027 excludes any VP-315 trial; now exploring Gorlin only",
     "src": SEC + "1660334/000119312526458527/d144356dex991.htm"},
]
r.pop("pos_override_why", None)
r["cash_note"] = "Sep 30 2026 $14.4M; a further $15.0M of the Manning credit facility unlocked Oct 22 2026 (borrowing capacity, not cash)"
r["debt_note"] = "Term loans under the $27.5M credit facility from an affiliate of Chairman Paul Manning; OrbiMed debt retired Nov 2025"
r["catalyst"] = "YCANTH COVE-2 common-warts Ph3 topline Q1 2027 (COVE-3 mid-2027); VP-315 Gorlin study plan undated"
r["cat_sched"] = [
    {"t": "1Q27", "e": "YCANTH COVE-2 Ph3 topline (common warts)", "k": 1, "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27",
     "p": 3, "st": "up", "src": SEC + "1660334/000119312526458527/d144356dex991.htm"},
    {"t": "mid-27", "e": "YCANTH COVE-3 Ph3 topline (common warts)", "s": "2027-04-01", "d": "2027-09-30", "lab": "mid-27", "p": 2,
     "st": "up", "src": SEC + "1660334/000119312526458527/d144356dex991.htm"},
    {"t": "undated", "e": "VP-315 Gorlin syndrome study design and funding", "st": "und",
     "src": SEC + "1660334/000119312526458527/d144356dex991.htm"},
]
setprog(r, [
    {"name": "YCANTH molluscum (marketed)", "peak": 40e6, "pos": 1.0, "y": 0, "kind": "marketed",
     "note": "Q3 2026 net $5.7M (+58% y/y, 19,135 applicators); judged peak $40M given the slow launch"},
    {"name": "YCANTH common warts (COVE-2/COVE-3 Ph3)", "peak": 150e6, "pos": 0.6, "y": 2, "kind": "pipeline", "stage": "Phase 3",
     "ta": "Derm", "prevalence": 22000000, "modality": "Small molecule",
     "note": "~22M US prevalence, no approved Rx; Torii funds ~90% of the Ph3s; judged peak from the molluscum uptake",
     "odds_ev": [
         {"f": "same_molecule_ph3_elsewhere", "lr": 1.6, "why": "Same drug-device won two Ph3s and approval in molluscum (viral skin lesions)",
          "src": SEC + "1660334/000119312526458527/d144356dex991.htm"}]},
])
r["call_reason"] = ("YCANTH (molluscum) sells ~$23M a year and its common-warts Ph3 reads in Q1 2027; VP-315 (BCC, 51% complete "
                    "clearance open-label) is now aimed at Gorlin syndrome with no funded trial. Cash $14M plus $15M of credit.")
r["val_note"] = ("VP-315: peak $300M judged, Ph2 odds cut for single-arm data and no funding. YCANTH valued as a marketed product "
                 "($40M peak) and the warts label as a Ph3 program ($150M).")
r["inputs_reviewed"] = R

# ---------------- theses (my tickers only) ----------------
tp = root / "data/theses.json"; T = json.load(open(tp)); TH = T["theses"]
for t in ("ARMP", "EQ", "MIST", "RANI", "VRCA"):
    if t in TH:
        TH[t]["th_view"] = IX[t]["call_reason"]
TH.get("EQ", {}).update({"th_cat": "EQ504 Ph1 proof-of-mechanism data (Q2 2027). We would change our mind on clear colonic AhR "
                                   "target engagement (CYP1A1) without safety issues."})
TH.get("VRCA", {}).update({"th_cat": "COVE-2 common-warts topline (Q1 2027). We would turn positive on a clear win with financing in hand."})
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)

# ---------------- partners.json (my tickers only) ----------------
pp = root / "data/partners.json"; PT = json.load(open(pp))
PT["IDYA"] = {"program": "Darovasertib + crizotinib", "books_sales": "IDEAYA (US); Servier (ex-US)", "terr": 0.6, "split": 1,
              "roy_in": 0.18, "milestones": 320000000, "src": "10-Q Q3 2026 (Nov 3 2026)", "date": "2026-11-03",
              "why": "Servier licensed all non-US rights (Aug 2025, $210M upfront): royalties mid-teens to low-twenties ex-US, up to "
                     "$100M development/regulatory and $220M commercial milestones; costs shared. US ~60% of the worldwide peak."}
PT["STOK"] = {"program": "Zorevunersen", "books_sales": "Stoke (US, Canada, Mexico); Biogen (rest of world)", "terr": 0.7, "split": 1,
              "roy_in": 0.15, "dev_share": 0.7, "milestones": 385000000, "src": "10-Q Q3 2026 (Nov 3 2026)", "date": "2026-11-03",
              "why": "Biogen deal (Feb 2025, $165M upfront): tiered royalties low double digits to high teens ex-North America; "
                     "development costs 70% Stoke / 30% Biogen; up to $50M development and $335M commercial milestones."}
PT["RANI"] = {"program": "RT-114 (RaniPill PG-102)", "books_sales": "Rani (US, Europe incl. UK, Australia); ProGen (rest)",
              "terr": 1, "split": 0.5, "dev_share": 0.5, "src": "10-Q Q3 2026 (Nov 9 2026)", "date": "2026-11-09",
              "why": "ProGen collaboration (Jun 2024): development costs and operating profit or loss shared equally worldwide."}
json.dump(PT, open(pp, "w"), ensure_ascii=False, indent=1)

json.dump(D, open(p, "w"), ensure_ascii=False)
print("w2-o2 review applied: ABCL ARMP BNTX CRMD EQ IDYA KURA MIST ORIC RANI STOK VRCA")
