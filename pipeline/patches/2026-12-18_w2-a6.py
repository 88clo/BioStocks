"""Dec 18 2026 wave 2, group a6: odds framework evidence for AGMB ARVN CABA DSGN IMRX LRMR OKUR RNA TARA XBIT.

Records r.odds_ev (and p.odds_ev on judged programs) from filings already in our notes; scripts/odds_framework.py turns
them into pos. Where the framework differs from our judged pos by >10 points we either accept it or keep the judged value
with pos_override_why (LRMR only). Also fixes factual errors found on the way:
- TARA: Dec 16-18 2026 offering ($75.0M gross, $70.1M net; 27.0M shares + 9.6M pre-funded + 18.3M warrants @ $2.05)
  was booked as $51M cash and 88.6M shares; now $213.2M cash (9/30 $143.1M + $70.1M net) and 99.97M shares
  (86.97M outstanding after the offering + 3.40M old + 9.60M new pre-funded warrants). Adds the registrational
  TARA-002 lymphatic-malformation program (STARBORN-1, rolling BLA 2H27), which was not valued.
- LRMR: the BLA was completed Nov 9 2026 (8-K), not Nov 16 (that was the Q3 report).
- RNA, DSGN, AGMB: text that contradicted the numbers (odds, peaks, stage).
Idempotent: assigns values, never appends twice."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
tp = root / "data/theses.json"; TH = json.load(open(tp))
DAY = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"
PM = "https://pubmed.ncbi.nlm.nih.gov/"

EV = {
 "AGMB": [
   {"f": "regulator_agreed", "lr": 1.1, "why": "FDA aligned on NOV-ERA Ph2b design incl. novel endoscopic-passability primary endpoint",
    "src": SEC + "2020932/000110465926076819/"}],
 "ARVN": [
   {"f": "novel_modality", "lr": 0.9, "why": "First brain-penetrant PROTAC; a PROTAC (vepdegestrant) was approved May 2026, so only partly novel",
    "src": SEC + "1655759/000162828026029210/"}],
 "CABA": [
   {"f": "single_arm_only", "why": "Ph1/2 and the n=17 registrational myositis cohort are open-label single-arm",
    "src": SEC + "1759138/000175913826000046/"},
   {"f": "safety_signal", "lr": 0.4, "why": "Grade 5 ICANS in myositis (Dec 14 2026); all RESET trials paused, guidance withdrawn",
    "src": SEC + "1759138/000119312526495254/"}],
 "DSGN": [
   {"f": "prior_failure_same_drug", "lr": 0.7, "why": "First DT-216 formulation (P1) IND withdrawn Oct 2023: exposure too short for durable FXN",
    "src": SEC + "1807120/000119312526447258/dsgn-20260930.htm"}],
 "IMRX": [
   {"f": "single_arm_only", "why": "Only efficacy is single-arm Ph2a (n=55, mOS 17.3 mo) vs historical GnP",
    "src": SEC + "1790340/000179034026000095/"},
   {"f": "class_failure", "lr": 0.6, "why": "MEK inhibitors + gemcitabine failed randomized PDAC trials (trametinib, pimasertib)",
    "src": PM + "24915778/"}],
 "LRMR": [
   {"f": "regulator_agreed", "lr": 1.2, "why": "Type B pre-BLA alignment on package; FDA 'willing to consider' skin FXN surrogate",
    "src": SEC + "1374690/000119312526453586/"},
   {"f": "surrogate_risk", "lr": 0.6, "why": "Accelerated BLA on skin frataxin, a novel surrogate FDA has never accepted",
    "src": SEC + "1374690/000119312526453586/"},
   {"f": "safety_signal", "lr": 0.6, "why": "Anaphylaxis in 10/43 dosed (9 with prior exposure); chronic daily SC protein",
    "src": SEC + "1374690/000119312526286780/"},
   {"f": "single_arm_only", "why": "Functional data open-label n=13 vs FACOMS natural history",
    "src": SEC + "1374690/000119312526286780/"},
   {"f": "financing_risk", "why": "$128.7M cash, runway into late Q2 2027, before an approval decision",
    "src": SEC + "1374690/000119312526462054/"}],
 "OKUR": [
   {"f": "mechanism_validated", "why": "PI3Ka inhibition in PIK3CA-mut HR+ breast validated (inavolisib INAVO120 Ph3, approved)",
    "src": PM + "39476340/"}],
 "RNA": [
   {"f": "novel_modality", "why": "Heart-targeted siRNA conjugate: cardiac delivery unproven in humans (siRNA credit is liver)",
    "src": SEC + "2093101/000119312526432949/"}],
 "TARA": [
   {"f": "cmc_risk", "lr": 0.85, "why": "Biologic made from bacteria; manufacturing moved in-house (Novex assets, Nov 2026)",
    "src": SEC + "1359931/000121390026116612/ea0309353-10q_protara.htm"}],
 "XBIT": [
   {"f": "class_failure", "why": "IL-1 blockade (anakinra) gave little benefit in ankylosing spondylitis; IL-1 not a validated axSpA path",
    "src": PM + "15208175/"}],
}
for t, ev in EV.items():
    I[t]["odds_ev"] = ev

# TARA: the ongoing ADVANCED-2 BCG-unresponsive cohort is the registrational (single-arm, FDA-accepted design) trial
I["TARA"]["odds_stage_override"] = "p3"
I["TARA"]["odds_stage_why"] = "ADVANCED-2 BCG-unresponsive cohort is registrational (single-arm, Breakthrough); BLA mid-2028"

# LRMR: keep judged 55% (framework ~77% even with every negative at a cautious weight)
I["LRMR"]["pos"] = 0.55
I["LRMR"]["pos_override_why"] = (
    "Framework 77% overstates: Filed base assumes a pivotal win, here none; the novel skin-FXN surrogate is only 'considered' "
    "and functional data are external-control (FDA CRL'd Capricor and reversed uniQure AMT-130 on such packages in 2025); "
    "the protein is scored as a mAb (x1.33). 55% kept.")

# Programs
def prog(r, prefix):
    for q in r.get("programs") or []:
        if q.get("name", "").startswith(prefix): return q
    return None

q = prog(I["ARVN"], "ARV-393")
q["ta"] = "Cancer heme"
q["odds_ev"] = [{"f": "biomarker_selected", "lr": 1.3,
                 "why": "nTFHL-AI is a BCL6-dependent TFH-derived lymphoma (biology-selected); ORR 53%/CR 33% n=15",
                 "src": "https://finviz.com/news/433191/arvinas-announces-initial-data-from-phase-1-trial-of-arv-393-zaloblideg-showing-53-orr-and-33-cr-rate-in-patients-with-nodal-t-follicular-helper-cell-lymphoma-of-angioimmunoblastic-type-ntfhl-ai"}]

q = prog(I["XBIT"], "Vilamakitug, refractory")
q["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 1.2, "why": "TASKIN randomized Ph2 met prespecified 12-mo OS criterion (not powered for difference)",
     "src": SEC + "1626878/000117184326007383/xbit20260930_10q.htm"},
    {"f": "small_effect", "why": "12-mo OS 61.3% vs 55.7% overall; right-sided HR 0.38 is exploratory (n=37)",
     "src": SEC + "1626878/000117184326007383/xbit20260930_10q.htm"}]
q["pool_key"] = "crc_met"; q["ta"] = "Cancer GI"

# TARA: lymphatic-malformation program (not valued before)
r = I["TARA"]
LM = {"name": "TARA-002, macrocystic lymphatic malformations (STARBORN-1 registrational; rolling BLA 2H27)",
      "kind": "pipeline", "stage": "Phase 3", "ta": "Rare vascular", "prevalence": 60000, "peak": 75000000.0, "y": 2,
      "pool_key": "lymph_malf",
      "peak_basis": "~2K new macro/mixed-cystic LM pts/yr US+EU x ~60% x ~$60K course (judged price) = $75M",
      "note": "Interim STARBORN-1: 100% clinical success (Nov 30 2026); BTD, orphan, rare pediatric; warrants exercisable on BLA acceptance",
      "src": SEC + "1359931/000121390026124903/ea0313950-8k_protara.htm",
      "odds_ev": [
          {"f": "same_molecule_ph3_elsewhere", "why": "OK-432 (Picibanil) is the same agent; US randomized Ph2 in LM (27 centres), approved in Japan",
           "src": PM + "19117316/"},
          {"f": "regulator_agreed", "lr": 1.2, "why": "BLA plan set under Breakthrough engagement with FDA (Nov 2026)",
           "src": SEC + "1359931/000121390026116607/"},
          {"f": "single_arm_only", "lr": 0.9, "why": "STARBORN-1 is single-arm open-label (accepted design in LM)",
           "src": SEC + "1359931/000121390026124903/ea0313950-8k_protara.htm"},
          {"f": "cmc_risk", "lr": 0.85, "why": "Same in-house manufacturing transition as the bladder program",
           "src": SEC + "1359931/000121390026116612/ea0309353-10q_protara.htm"}]}
progs = [x for x in (r.get("programs") or []) if not x.get("name", "").startswith("TARA-002, macrocystic")]
progs.append(LM); r["programs"] = progs

# TARA balance sheet: Dec 2026 offering
r["cash"] = 213.2e6
r["cash_note"] = "9/30 $143.1M + $70.1M net from Dec 16-18 2026 offering ($75.0M gross; 424B5 / 8-K)"
r.setdefault("inputs", {})["fd_shares_m"] = 99.97
r["shares_note"] = ("86.97M outstanding after the Dec 2026 offering + 3.40M old + 9.60M new pre-funded warrants; "
                    "excludes 18.3M common warrants @ $2.05 (exercisable to 30 days after LM BLA acceptance)")
r["mc"] = round(r["price"] * 99.97e6, 2)
r["pitch"] = r["pitch_concise"] = ("Near cash after the Dec 2026 $75M raise, with Breakthrough status, a 43% 12-month CR in "
    "BCG-unresponsive bladder cancer, ~55% in BCG-naive (n=31), and a registrational lymphatic-malformation filing in 2H27.")
r["val_note"] = ("Approval odds from the framework (Ph3-equivalent, registrational single-arm cohort): BCG-unresponsive CR 63% "
    "any time, 43% at 12 months (KM 49%) clears what FDA approved pembrolizumab (~19% at 12 mo) and nadofaragene (~24%) on; "
    "Inlexzo's 82% caps share, which the peak carries. BLA mid-2028. Lymphatic malformations valued as a separate program.")
src_bal = SEC + "1359931/000121390026130655/ea0315838-424b5_protara.htm"
r["inputs"]["src_bal"] = src_bal

# LRMR: BLA completion date
r = I["LRMR"]
r["call_reason"] = r["pitch"] = r["pitch_concise"] = (
    "BLA completed Nov 9 (acceptance early 2027, approval targeted mid-2027) on a surrogate; $129M cash and runway into "
    "late Q2 2027 force a raise.")
r["ol_sum"] = r["ol_sum_hand"] = ("The Friedreich ataxia BLA was completed Nov 9 on a frataxin surrogate, priced at ~25% odds "
    "vs our 55% (anaphylaxis in 10 of 43), and a raise is coming.")
r["val_note"] = ("Odds 55% (judged, framework 77% overridden): BLA on a novel frataxin surrogate FDA will only 'consider'; "
    "functional data uncontrolled (n=13); 10 of 43 patients had anaphylaxis; acceptance due early 2027.")

# RNA: text contradicted numbers (11% x $210M; 'preclinical'; 'Verify ticker')
r = I["RNA"]
r["call_reason"] = ("Long on cash: {cash} of cash (incl. the Oct $50M placement and $15M BMS milestone) against a {cap} cap; "
                    "ATR-1072 dosed its first PRKAG2 patient Oct 27 2026, with first data in 2H 2027.")
r["val_note"] = ("Odds ~10% from the framework: Ph1/2 just started (first patient Oct 27 2026), only mouse efficacy, and "
                 "heart-targeted siRNA delivery is unproven in humans. Peak $147M: ~490 PRKAG2 patients x $300K.")

# DSGN: odds and peak text
r = I["DSGN"]
r["val_note"] = ("Odds ~9% from the framework (Ph1/2 rare neurology base 12%, less for the first DT-216 formulation's "
    "withdrawn IND): +65% FXN mRNA at 4 weeks in ~20 patients is target engagement, not benefit; Larimar's surrogate BLA "
    "is the read-through. Peak $875M: ~15K US+EU FA x ~33% x $175K, competing with Skyclarys and nomlabofusp.")

# AGMB: val_note contradicted peak_basis
r = I["AGMB"]
r["val_note"] = ("Peak $2.0B: fibrostenosing Crohn's has no drug (surgery is the answer); ~33K treated US+EU x $60K net. "
    "Odds ~20% from the framework (Ph2 base, FDA-aligned Ph2b endpoint); Ph2a efficacy was exploratory trends only.")
if "AGMB" in TH:
    TH["AGMB"]["th_cat"] = ("NOV-ERA Ph2b (first patient Oct 13 2026; week-24 passability readout not yet guided). We would cut "
                            "if gut-restricted exposure fails to show fibrosis biomarker change.")

for t in EV: I[t]["inputs_reviewed"] = DAY
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-a6: odds evidence for", ", ".join(EV), "+ ARV-393, XBIT mCRC, TARA LM programs")
