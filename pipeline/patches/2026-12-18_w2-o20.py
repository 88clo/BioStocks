"""Dec 18 2026 wave-2 full review, group o20 (ANIX BHC COLL ELOX HCM KLRA MDWD OBX PTGX SLS VALN).
Each name rebuilt from its latest 10-Q / 6-K / 8-K before comparing with our inputs; only sourced errors are changed. Idempotent.
Odds: r.odds_ev / p.odds_ev recorded for every unapproved lead and judged program; the framework (scripts/odds_framework.py)
is applied here to these tickers so pos matches the recorded chain before the next build.

- ANIX ok (inputs match the Jul 31 10-Q: 14 patients over 5 cohorts, no RECIST responses; $13.9M cash + ATM). Odds recorded.
- BHC: larsucosterol peak $1.5B -> $0.8B (pool 50K US severe AH a year, acute 1-course hospital drug, ~$35K, not $75K);
  odds recorded (AHFIRM Ph2b missed its primary). The base business is still carried by debt_excl (see report).
- COLL: call text quoted ~$865M of 2026 sales against a $825-855M guide; peak $1.05B -> $0.9B (pain -18% a year offsets
  ADHD growth); Dec 2026 convertible refinancing in cash/debt notes ($200M 2032 notes, $192M 2029 notes repurchased,
  $28.2M of cash used); pos_comm judged with a reason.
- ELOX: stale "EXACT initiation 2027" row closed (first patients dosed Sep 2026); nmADPKD (EXPRESS Ph2, IND cleared Oct 2026,
  first patient Q3 2027) added as a judged program; odds recorded.
- HCM: sovleplenib (SYVIK) was APPROVED by China NMPA on Nov 19 2026 for ITP and wAIHA (we had it as Filed); US orphan
  designations Oct/Nov 2026; savolitinib + osimertinib US priority review, PDUFA Q2 2027; GSK ATTC licence closed with a
  $110M upfront (cash); the commercial oncology/immunology business (H1 2026 revenue $278M, FY26 O/I guide $330-450M) was
  not valued at all: added as a marketed stream at its pre-R&D contribution (~$150M a year).
- KLRA: modality was "Small molecule" (ribupatide injection is a peptide); call text described KAI-7535 as being in Ph3 (it is
  Hengrui's China Ph3 in T2D; Kailera's global trial is Ph2); Hengrui royalty (mid-single digit to low-tens) recorded in
  partners.json; odds recorded (Hengrui's 48-week China Ph3 of ribupatide: -17.7% vs -1.4%).
- MDWD: post-quarter $17.25M offering (1.38M shares at $12.50) and $19.2M Series A warrant exercises (1.42M shares) were
  missing from cash and shares; "lot" read "Proton pump inhibitor"; peak basis contradicted the val note ($50K vs $12K);
  VALUE has co-primary endpoints (complete debridement AND wound closure; Ph2 showed only debridement); odds recorded.
- OBX: SITC update row closed (done Nov 2026); key catalyst split (enrollment end Q1 2027, topline YE 2027); years to
  approval 4 -> 3; odds recorded with the stage set to pivotal (registration-enabling single-arm cohort).
- PTGX: the $275M Takeda payment (opt-out $200M + approval milestone $75M) was received in October and was missing from cash
  (Sep 30 $834.6M -> $1,109.6M); peak basis quoted rusfertide royalties of 21-29% (the agreement says 14-29%); pos_comm why.
- SLS: modality "Cell therapy" -> vaccine (GPS is a WT1 peptide vaccine; this also moved it into the cell/gene DCF
  category); SLS009 Q4 2026 topline row had no guidance behind it (40 patients enrolled Nov 5, enrolment ongoing); stale
  value driver ("REGAL imminent") and CEO note (offering already priced and closed); odds recorded.
- VALN: cash $141M -> $106M (Sep 30 EUR85.2M + EUR6.2M Nantes sale in Oct, at $1.16); debt $243.8M -> $215M (borrowings
  EUR185.1M, leases excluded); the Lyme vaccine is Pfizer's product (Valneva earns 14-22% royalties + $143M of milestones on
  approval), so peak is now Pfizer product sales ($1.5B) with the royalty terms in partners.json instead of a $360M "share"
  valued as if Valneva sold it; VALOR missed its primary CI criterion (LB 15.8 < 20), met it in the second pre-specified
  analysis: judged 55% with a written override; catalysts refreshed (EMA/Health Canada decisions 2027; Pfizer US update).
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
R = "2026-12-18"
TICKS = "ANIX BHC COLL ELOX HCM KLRA MDWD OBX PTGX SLS VALN".split()

def ev(f, why, src, lr=None):
    e = {"f": f, "why": why[:100], "src": src}
    if lr is not None: e["lr"] = lr
    return e

def cat_find(r, starts):
    return [e for e in (r.get("cat_sched") or []) if str(e.get("e", "")).startswith(starts)]

# ---------------- ANIX
r = IX["ANIX"]
SRC = "https://www.sec.gov/Archives/edgar/data/715446/000149315226041963/form10-q.htm"
r["odds_ev"] = [
    ev("small_effect", "No confirmed RECIST responses in 14 pts across 5 dose cohorts since 2022 (anecdotal signs only)", SRC, 0.6),
    ev("financing_risk", "$13.9M cash at Jul 31 2026, funded by ATM sales; ~5 quarters of runway", SRC, 0.8),
]
r["inputs_reviewed"] = R

# ---------------- BHC
r = IX["BHC"]
DRRX = "https://www.sec.gov/Archives/edgar/data/1082038/000095017023060249/"
r["peak_sales"] = 800e6
r["prevalence"] = 50000
r["net_price"] = 35000
r["peak_basis"] = "Severe AH ~50K US + ~50K EU5 a year; ~22K treated x ~$35K one course = ~$0.8B"
r["odds_ev"] = [
    ev("prior_failure_same_drug", "AHFIRM Ph2b missed 90-day death/transplant primary; 90-day mortality -41% (p=0.07) secondary", DRRX, 0.7),
]
r["call_reason"] = ("Xifaxan generics are expected in 2028 (and its Medicare negotiated price starts in 2027) and RED-C failed; "
                    "larsucosterol (Ph2b missed its primary, BTD, Ph3 in planning) is a minor option.")
r["inputs_reviewed"] = R

# ---------------- COLL
r = IX["COLL"]
Q3 = "https://www.sec.gov/Archives/edgar/data/1267565/000162828026070585/"
CV = "https://www.sec.gov/Archives/edgar/data/1267565/000110465926135409/"
r["peak_sales"] = 900e6
r["peak_basis"] = "2026 guide $825-855M; ADHD (+~20%/yr) offsets pain (-18%/yr) -> ~flat ~$0.9B"
r["val_note"] = ("Own-margin franchise (43%): the pain portfolio is declining and the company carries debt; JORNAY PM/AZSTARYS growth "
                 "roughly offsets it, so peak ~$0.9B (2026 product revenue guide $825-855M).")
r["call_reason"] = ("A cash-generative specialty pharma guiding $825-855M of 2026 product revenue, with JORNAY PM growing 24% "
                    "while the pain portfolio shrinks 18%; debt $1.09B after the Dec 2026 convertible refinancing.")
r["pos_comm"] = 0.7
r["pos_comm_why"] = "Q3 run-rate $865M vs $0.9B peak; reaching it needs ADHD growth to keep outpacing pain erosion (-18%)"
r["cash"] = 116.6e6
r["cash_note"] = "Sep 30 $144.8M less $28.2M cash used in the Dec 2026 repurchase of 2029 notes (8-K Dec 8); Q4 FCF/ASR not added"
r["debt"] = 1089.5e6
r["debt_note"] = "Sep 30 $1,081.5M + $200M 2.50% 2032 converts - $192M 2029 converts repurchased (Dec 2026); greenshoe $30M unverified"
cs = r.get("cat_sched") or []
if not any("2027 guidance" in e.get("e", "") for e in cs):
    cs.append({"t": "Feb 2027", "e": "FY26 results and 2027 guidance", "s": "2027-02-15", "d": "2027-03-05", "lab": "Feb '27", "p": 3, "st": "up"})
r["cat_sched"] = cs
r["inputs_reviewed"] = R
th = TH["theses"].get("COLL")
if th:
    th["th_view"] = ("A cash-generative specialty pharma guiding $825-855M of 2026 product revenue, with JORNAY PM growing 24% "
                     "while the pain portfolio shrinks 18%.")

# ---------------- ELOX
r = IX["ELOX"]
Q3 = "https://www.sec.gov/Archives/edgar/data/1035354/000119312526462310/"
for e in cat_find(r, "2027 Exaluren EXACT Ph2b initiation"):
    e.update({"t": "Sep 2026 (achieved)", "e": "Exaluren EXACT Ph2b initiation (nonsense-mutation Alport)", "s": "2026-09-01", "d": "2026-09-30",
              "lab": "Sep '26", "st": "done", "out": "First two patients dosed Sep 2026", "dd": "2026-09-30", "src": Q3})
cs = r["cat_sched"]
if not any("EXPRESS" in e.get("e", "") for e in cs):
    cs.append({"t": "Q3 2027", "e": "EXPRESS Ph2 (nmADPKD) first patient dosed", "s": "2027-07-01", "d": "2027-09-30", "lab": "3Q27", "p": 1, "st": "up", "src": Q3})
r["odds_ev"] = [
    ev("single_arm_only", "Ph2a open-label biopsy improvement in 3 patients; EXACT is the first controlled test", Q3),
    ev("surrogate_risk", "EXACT primary = biopsy filtration slit density; approval would need kidney-function data", Q3),
]
progs = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).startswith("Exaluren nmADPKD")]
progs.append({"name": "Exaluren nmADPKD (EXPRESS Ph2, ~60 pts, 52-wk htTKV; first patient Q3 2027)", "peak": 600e6, "pos": 0.15, "y": 7,
              "stage": "Phase 2", "kind": "pipeline", "prevalence": 45000,
              "note": "40-50K US with nonsense-mutation ADPKD (company); tolvaptan comparator; no exaluren data in ADPKD yet",
              "odds_ev": [ev("single_arm_only", "Only Alport biopsy data (n=3); no ADPKD data; trial not yet dosing", Q3, 0.9)]})
r["programs"] = progs
r["inputs_reviewed"] = R

# ---------------- HCM
r = IX["HCM"]
APP = "https://www.sec.gov/Archives/edgar/data/1648257/000164825726000080/"
PDU = "https://www.sec.gov/Archives/edgar/data/1648257/000164825726000087/"
GSK = "https://www.sec.gov/Archives/edgar/data/1648257/000164825726000066/"
H1 = "https://www.sec.gov/Archives/edgar/data/1648257/000110465926088458/"
r["stage"] = "Approved"
r["approved_on"] = "2026-11-19"
r["stage_full"] = ("Approved in China (NMPA, Nov 19 2026) as SYVIK for primary ITP and wAIHA; US orphan designations (ITP Oct 2026, "
                   "AIHA Nov 2026), no US trial yet")
r["peak_basis"] = "China only: 2L ITP + wAIHA ~150K eligible; ~25K x ~$8K (NRDL); US orphan designations only"
r["pos_comm"] = 0.6
r["pos_comm_why"] = "Launched Nov 2026 in China; NRDL listing and price still ahead; first Syk inhibitor there, China-only peak"
r["cash"] = 1486.6e6
r["cash_note"] = "Jun 30 2026 cash + short-term investments $1,374.8M (H1 report) + $110M GSK ATTC upfront (closed Oct 2026)"
r["debt"] = 94.5e6
r["debt_note"] = "Bank borrowings $94.5M at Jun 30 2026 (H1 report)"
for e in cat_find(r, "Sovleplenib NMPA"):
    e.update({"t": "Nov 19 2026", "st": "done", "out": "Approved (SYVIK) for primary ITP and wAIHA", "dd": "2026-11-19", "src": APP, "k": 0, "note": ""})
cs = r["cat_sched"]
if not any("PDUFA" in e.get("e", "") for e in cs):
    cs.insert(0, {"t": "Q2 2027", "e": "Savolitinib + osimertinib US PDUFA (MET-driven EGFRm NSCLC after Tagrisso; priority review)", "k": 1,
                  "s": "2027-04-01", "d": "2027-06-30", "lab": "2Q27", "p": 4, "st": "up", "src": PDU})
r["catalyst"] = "Savolitinib + osimertinib US PDUFA (Q2 2027); SYVIK China launch and NRDL; FY26 results (Mar 2027)"
progs = []
for x in (r.get("programs") or []):
    if str(x.get("name", "")).startswith("Marketed oncology/immunology"): continue
    if str(x.get("name", "")).startswith("ORPATHYS"):
        x.update({"stage": "Filed", "y": 1, "ta": "Cancer lung", "modality": "Small molecule", "prevalence": 25000, "odds_ev": [ev("regulator_agreed", "US priority review granted; EU/JP/China filings accepted", PDU, 1.2)]})
    progs.append(x)
progs.append({"name": "Marketed oncology/immunology business (ELUNATE, FRUZAQLA supply/royalties, SULANDA, ORPATHYS China) + other ventures",
              "peak": 150e6, "pos": 0.9, "kind": "marketed", "royalty": True, "yrs_left": 8,
              "note": "pre-R&D contribution: H1 2026 revenue $278.3M less cost of revenue, selling and admin = ~$80M a half; FY26 O/I guide $330-450M",
              "src": H1})
r["programs"] = progs
r["call_reason"] = ("Sovleplenib was approved in China on Nov 19 2026 (ITP and wAIHA), savolitinib + osimertinib has a US PDUFA in "
                    "Q2 2027, and the commercial oncology business is now valued; cash ~$1.49B after the GSK upfront.")
r["value_driver"] = "A cash-rich China pharma: commercial oncology portfolio, newly approved SYVIK (ITP/wAIHA), savolitinib US filing, GSK-partnered ATTCs."
r["inputs_reviewed"] = R

# ---------------- KLRA
r = IX["KLRA"]
S1 = "https://www.sec.gov/Archives/edgar/data/2096997/000119312526161521/d113532d424b4.htm"
Q3 = "https://www.sec.gov/Archives/edgar/data/2096997/000119312526447232/"
r["modality"] = "Peptide"
r["net_price"] = 6000
r["peak_basis"] = "~500K patients x ~$6K net (2030s US+EU price) = $3B; 6th+ incretin, ~2030 launch"
r["odds_ev"] = [
    ev("same_molecule_ph3_elsewhere", "Hengrui 48-wk China Ph3: -17.7% vs -1.4% placebo at 6 mg (KaiNETIC tests up to 10 mg)", S1, 2.5),
    ev("mechanism_validated", "GLP-1/GIP dual agonism approved for obesity (tirzepatide/Zepbound)",
       "https://www.fda.gov/news-events/press-announcements/fda-approves-new-medication-chronic-weight-management"),
]
r["call_reason"] = ("Ribupatide's 3-trial KaiNETIC Ph3 (~5,000 pts) is fully enrolled with data mid-2028, backed by Hengrui's positive "
                    "China Ph3; high-dose Ph2b and safiglipron Ph2 read out mid-2027. Cash {cash} runs into mid-2028; it would be a "
                    "late entrant into a crowded incretin market.")
r["inputs_reviewed"] = R

# ---------------- MDWD
r = IX["MDWD"]
Q3 = "https://www.sec.gov/Archives/edgar/data/1593984/000117891326005154/"
WR = "https://www.sec.gov/Archives/edgar/data/1593984/000117891326005430/"
OF = "https://www.sec.gov/Archives/edgar/data/1593984/000117891326005042/"
F20 = "https://www.sec.gov/Archives/edgar/data/1593984/000117891326000749/zk2634458.htm"
r["cash"] = 63.3e6
r["cash_note"] = "Sep 30 $27.9M + ~$16.2M net from the Nov 2026 offering (1.38M sh at $12.50) + $19.2M Series A warrant exercises (Oct-Nov)"
inp = r.setdefault("inputs", {})
inp["fd_shares_m"] = 15.81
inp["events"] = "Nov 2026: 1.38M sh offering at $12.50 ($17.25M gross); 1.42M Series A warrants exercised at $13.475 ($19.2M); rest expired Nov 27"
r["mc"] = r["price"] * 15.81e6
r["lot"] = "Chronic venous leg ulcers: wound-bed preparation (debridement)"
r["net_price"] = 12000
r["peak_basis"] = "~40K VLU courses a year US+EU x ~$12K; competes with Santyl and sharp debridement"
r["val_note"] = ("Peak $500M: enzymatic debridement for venous leg ulcers competes with collagenase and cheap mechanical debridement; "
                 "~40K courses a year at ~$12K.")
r["odds_ev"] = [
    ev("rct_ph2_positive", "Ph2: complete debridement 63% vs 30% gel vehicle (p=0.004); wound closure co-primary untested", F20, 1.4),
]
r["call_reason"] = ("The VALUE Ph3 (216 pts; co-primary complete debridement and wound closure) reaches its sample-size reassessment and "
                    "full enrollment by end Q1 2027; cash ~$63M after the November raise and warrant exercises.")
r["inputs_reviewed"] = R

# ---------------- OBX
r = IX["OBX"]
Q3 = "https://www.sec.gov/Archives/edgar/data/2130606/000119312526458347/"
for e in cat_find(r, "Updated OBX-115"):
    e.update({"st": "done", "out": "SITC 2026: 67% ORR (10/15, 2 CR) at RP2D, mPFS 8.3 mo, mDOR not reached; no ICANS (n=37 safety)",
              "dd": "2026-11-12", "src": Q3, "note": ""})
for e in cat_find(r, "Registration-enabling cohort topline expected year-end 2027"):
    e.update({"t": "End Q1 2027", "e": "Registration-enabling melanoma cohort enrollment complete (NSCLC Ph1 data 1H 2027)",
              "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "k": 1})
cs = r["cat_sched"]
if not any(e.get("e", "").startswith("Registration-enabling cohort topline (BICR ORR)") for e in cs):
    cs.append({"t": "YE 2027", "e": "Registration-enabling cohort topline (BICR ORR), ICI-resistant melanoma", "s": "2027-10-01",
               "d": "2027-12-31", "lab": "4Q27", "p": 3, "st": "up", "src": Q3})
r["catalyst"] = "Registration cohort enrollment complete end Q1 2027; topline (BICR ORR) by YE 2027; NSCLC Ph1 data 1H 2027"
r["yrs_appr"] = 3
r["odds_stage_override"] = "p3"
r["odds_ev"] = [
    ev("mechanism_validated", "TIL therapy approved post-ICI melanoma on single-arm ORR (Amtagvi, Feb 2024)",
       "https://www.fda.gov/news-events/press-announcements/fda-approves-first-cellular-therapy-treat-patients-unresectable-or-metastatic-melanoma", 2.0),
    ev("single_arm_only", "Efficacy from 15 pts at RP2D, single-arm; pivotal cohort also single-arm", Q3),
]
r["inputs_reviewed"] = R

# ---------------- PTGX
r = IX["PTGX"]
Q3 = "https://www.sec.gov/Archives/edgar/data/1377121/000110465926123351/"
r["cash"] = 1109.6e6
r["cash_note"] = "Sep 30 $834.6M + $275.0M Takeda opt-out fee and approval milestone received in cash in Oct 2026 (Q3 release)"
r["peak_basis"] = ("Royalty annuity (icotrokinra J&J 6-10%, ~7.25% at $4B; rusfertide Takeda 14-29%) as a ~$2.5B sales-equivalent at "
                   "the judged 5x multiple")
r["pos_comm_why"] = "Icotrokinra in its 2nd full US quarter (EU/JP/China approved); rusfertide launched Aug 2026; both early"
r["inputs_reviewed"] = R

# ---------------- SLS
r = IX["SLS"]
REG = "https://www.sec.gov/Archives/edgar/data/1390478/000110465926128825/"
TQ = "https://www.sec.gov/Archives/edgar/data/1390478/000139047826000020/sls-20260930.htm"
r["modality"] = "Vaccine & microbiome"
r["odds_ev"] = [
    ev("pivotal_positive", "REGAL OS 24.0 vs 14.7 mo, HR 0.59, p=0.035; single 126-pt trial, secondaries pending", REG, 4),
]
for e in cat_find(r, "SLS009 (CDK9) Ph2 1L AML topline"):
    e.update({"t": "no date guided", "lab": "TBD", "st": "und", "k": 0,
              "note": "40 pts enrolled as of Nov 5 2026, enrolment ongoing; no topline timing in the Q3 10-Q", "src": TQ})
    for k in ("s", "d"): e.pop(k, None)
r["value_driver"] = "A WT1 peptide vaccine (GPS) with a positive Ph3 OS result in CR2 AML maintenance heading to a BLA; SLS009 (CDK9) is the second shot."
r["inputs_reviewed"] = R
th = TH["theses"].get("SLS")
if th:
    th["ceo_notes"] = [{"cat": "money", "t": "The November $150M raise at $13 funds the BLA and launch preparation; an ex-US partner for GPS would add non-dilutive cash before launch spend peaks."}]

# ---------------- VALN
r = IX["VALN"]
Q3 = "https://www.sec.gov/Archives/edgar/data/1836564/000162828026075913/"
VAL = "https://www.sec.gov/Archives/edgar/data/1836564/000162828026020495/"
r["cash"] = 106.0e6
r["cash_note"] = "Sep 30 2026 EUR85.2M + EUR6.2M Nantes sale proceeds (Oct) = EUR91.4M at ~$1.16 (9M 2026 report)"
r["debt"] = 215.0e6
r["debt_note"] = "Borrowings EUR166.6M non-current + EUR18.5M current = EUR185.1M at Sep 30 2026, ~$1.16; leases (EUR22M) excluded"
r["peak_sales"] = 1.5e9
r["peak_basis"] = "Pfizer product: ~2.5M courses/yr US+EU x ~$600; Valneva gets 14-22% royalty (partners.json)"
r["odds_ev"] = [
    ev("prior_failure_same_drug", "VALOR primary missed its CI criterion (73.2%, LB 15.8 < 20); 2nd pre-specified analysis met", VAL, 0.3),
]
r["pos"] = 0.55
r["pos_override_why"] = ("Filed-stage base assumes a clean pivotal; VALOR's primary CI test failed and approval rests on the second "
                         "pre-specified analysis (LB 21.7). EMA validated the MAA; FDA path unconfirmed. Judged 55%.")
for e in cat_find(r, "Pfizer VLA15 (Lyme) regulatory filing decision"):
    e.update({"t": "Q4 2026", "e": "Pfizer update on US BLA submission for LB6V (guided Q4 2026 on Pfizer's Q3 call)", "s": "2026-10-01",
              "d": "2026-12-31", "lab": "4Q26", "p": 3, "st": "up", "src": Q3, "note": ""})
for e in cat_find(r, "Regulatory decisions on Pfizer/Valneva Lyme vaccine"):
    e.update({"t": "2027", "e": "EMA and Health Canada decisions on LB6V (Lyme), 'regulatory decisions expected in 2027'", "s": "2027-01-01",
              "d": "2027-12-31", "lab": "2027", "p": 4, "st": "up", "src": Q3, "note": "", "k": 1})
r["catalyst"] = "Pfizer US submission update (Q4 2026); EMA/Health Canada decisions on the Lyme vaccine (2027)"
r["call_reason"] = ("VALOR showed 73% efficacy but missed its primary CI criterion (LB 15.8 vs 20) and met it in the second "
                    "pre-specified analysis; EMA is reviewing and decisions are expected in 2027. Valneva earns 14-22% royalties "
                    "plus $143M of approval milestones; cash {cash} against ~$215M of debt.")
r["inputs_reviewed"] = R

# ---------------- odds framework for these tickers (pos := pos_fw unless an override reason is written)
import odds_framework as OF_
OF_.apply(D, only=set(TICKS))

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-o20 patch applied:", ", ".join(TICKS))
