"""Dec 18 2026 (wave 2, w2-a4): odds framework evidence for ACHV ANRO BDTX DMRA IAM LEGN NVCT RGNX STTK VSTM,
plus sourced factual fixes found on the way. Idempotent: every edit sets a value (or replaces text only if present).
Evidence is recorded as likelihood ratios (data/odds-framework.json); scripts/odds_framework.py turns it into pos and
is applied here for these tickers only so pos/pos_fw/pos_chain are consistent before the next build."""
import json, pathlib, importlib.util
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
TP = root / "data/theses.json"; TH = json.load(open(TP))
TODAY = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"
SRC = {
 "ACHV_Q3": SEC + "949858/000119312526455404/achv-ex99_1.htm",
 "ACHV_10Q": SEC + "949858/000119312526455463/achv-20260930.htm",
 "ANRO_Q3": SEC + "1999480/000199948026000030/exhibit991-earningsrelease.htm",
 "ANRO_DEC10": "https://finviz.com/news/432165/alto-neuroscience-announces-alignment-with-fda-on-planned-initiation-of-alto-207-phase-3-trial-pace-2-reports-positive-results-from-two-phase-1-studies-and-a-blinded-safety-data-review-from-ongoing-pace-1-trial",
 "ANRO_ACQ": SEC + "1999480/000199948025000048/",
 "BDTX_Q3": SEC + "1701541/000170154126000030/bdtx-exhibit991_q32026.htm",
 "DMRA_10Q": SEC + "1800315/000119312526447162/dmra-20260930.htm",
 "DMRA_8K": SEC + "1800315/000119312526502133/d39569d8k.htm",
 "IAM_Q3": SEC + "1997038/000119312526462184/iam-ex99_1.htm",
 "LEGN_Q3": SEC + "1801198/000180119826000026/a991earningsreleaseq32026.htm",
 "NVCT_Q3": SEC + "1875558/000110465926122360/tm2628939d1_ex99-1.htm",
 "NVCT_LIC": SEC + "1875558/000110465926076624/tm2618439d1_ex99-1.htm",
 "RGNX_Q1": SEC + "1590877/000119312526222768/rgnx-ex99_1.htm",
 "RGNX_Q3": SEC + "1590877/000119312526448559/rgnx-ex99_1.htm",
 "RGNX_121CRL": SEC + "1590877/000119312526043342/",
 "STTK_10Q": SEC + "1680367/000162828026070618/sttk-20260930.htm",
 "VSTM_10Q": SEC + "1526119/000110465926123305/vstm-20260930x10q.htm",
 "DARA": "https://ascopost.com/articles/2026/09-september/fda-approves-first-in-class-targeted-therapy-for-metastatic-pancreatic-cancer/",
 "PAXD": "https://www.businesswire.com/news/home/20250630531248/en/Alto-Neuroscience-Highlights-Peer-Reviewed-Publication-of-PAX-D-Study-in-The-Lancet-Psychiatry-Demonstrating-Robust-Clinical-Effects-of-Pramipexole-for-Patients-with-Treatment-Resistant-Depression",
}
def rep(r, k, old, new):
    if isinstance(r.get(k), str) and old in r[k]: r[k] = r[k].replace(old, new)

# ---------------- odds evidence (leads) ----------------
EV = {
 "ACHV": [{"f": "cmc_risk", "lr": 0.85, "why": "Jun 2026 CRL was CMC/labeling; 3 commercial-scale batches done at new US site Adare (Nov 10)", "src": SRC["ACHV_Q3"]}],
 "ANRO": [
   {"f": "rct_replicated", "why": "Pramipexole RCT wins: PAX-D TRD d=0.87, PRIME-PRAXOL g=0.62; CTC-501 (ALTO-207) Ph2a MDD d=1.1", "src": SRC["ANRO_Q3"]},
   {"f": "regulator_agreed", "lr": 1.2, "why": "Dec 10 2026 Type C written FDA feedback on PACE-2 Ph3 design (non-binding, not an SPA)", "src": SRC["ANRO_DEC10"]}],
 "BDTX": [
   {"f": "biomarker_selected", "why": "Enrolls only EGFR non-classical-mutant 1L NSCLC", "src": SRC["BDTX_Q3"]},
   {"f": "regulator_agreed", "why": "EOP2 Oct 1 2026: FDA feedback on CNS-ORR (accelerated) and PFS (full) endpoints, 150 mg dose", "src": SRC["BDTX_Q3"]},
   {"f": "single_arm_only", "why": "All efficacy is single-arm Ph2 (n=43); Ph3 is randomized vs osimertinib/afatinib", "src": SRC["BDTX_Q3"]},
   {"f": "mechanism_validated", "lr": 1.3, "why": "EGFR TKIs (afatinib) approved for uncommon EGFR muts; 60% ORR in line, but Ph3 must beat them", "src": SRC["BDTX_Q3"]}],
 "DMRA": [{"f": "biomarker_selected", "why": "CLARITY-101 enrolls only CALR-mutant ET/MF; antibody binds the mutant CALR tail", "src": SRC["DMRA_10Q"]}],
 "IAM": [{"f": "biomarker_selected", "why": "Ph1/1b enrolls only HER2-altered (mutant/amplified) tumors; HER2-selective TKI", "src": SRC["IAM_Q3"]}],
 "NVCT": [
   {"f": "same_molecule_ph3_elsewhere", "lr": 2.0, "why": "China Ph3 H2H beat eculizumab (Hb>=12: 59.5% vs 8.3%); China approval Jul 2026; China-only data", "src": SRC["NVCT_Q3"]},
   {"f": "mechanism_validated", "why": "Oral factor B inhibition approved in PNH (iptacopan); ciprocopan Hb data in line", "src": SRC["NVCT_LIC"]}],
 "RGNX": [
   {"f": "pivotal_positive", "lr": 4, "why": "AFFINITY met primary (93% >10% microdystrophin, p<0.0001), but single-arm n=30 on an expression endpoint", "src": SRC["RGNX_Q1"]},
   {"f": "surrogate_risk", "lr": 0.7, "why": "Accelerated approval on microdystrophin; FDA's Feb 2026 RGX-121 CRL rejected this sponsor's surrogate/external control", "src": SRC["RGNX_121CRL"]}],
 "STTK": [{"f": "financing_risk", "lr": 1.0, "why": "Checked: ~$196M cash, runway into 2029 covers the 1H28 Ph2b readout; no program efficacy data yet", "src": SRC["STTK_10Q"]}],
 "VSTM": [
   {"f": "biomarker_selected", "why": "KRAS G12D-mutant tumors only", "src": SRC["VSTM_10Q"]},
   {"f": "single_arm_only", "why": "41% cORR (n=22, 2L+ PDAC) is single-arm; TARGET-D 301 is randomized vs chemo", "src": SRC["VSTM_10Q"]},
   {"f": "regulator_agreed", "lr": 1.2, "why": "Oct 2026 FDA alignment on TARGET-D 301 1L PDAC Ph3 design (not an SPA)", "src": SRC["VSTM_10Q"]},
   {"f": "mechanism_validated", "why": "RAS(ON) inhibitor daraxonrasib approved in mPDAC (2026, OS doubled); VS-7375 ORR in line", "src": SRC["DARA"]}],
}
for t, ev in EV.items():
    I[t]["odds_ev"] = ev; I[t].pop("pos_override_why", None)
I["NVCT"]["odds_stage_override"] = "p3"  # Nuvectis owns ex-China rights: US needs a Ph3 or FDA acceptance of the China package (update due YE2026)

# ---------------- programs ----------------
for pr in I["RGNX"].get("programs") or []:
    if pr.get("name", "").startswith("sura-vec"):
        pr.update({"stage": "Phase 3", "ta": "Eye (retina)", "prevalence": 3700000, "why": "odds framework (Dec 18 2026)",
                   "odds_ev": [
                     {"f": "mechanism_validated", "why": "Sura-vec expresses an anti-VEGF fab; anti-VEGF is approved in wet AMD and BCVA held in Ph1/2", "src": SRC["RGNX_Q3"]},
                     {"f": "single_arm_only", "why": "Prior subretinal data uncontrolled; ATMOSPHERE/ASCENT are randomized vs anti-VEGF (topline pending)", "src": SRC["RGNX_Q3"]}]})
        pr.pop("pos_override_why", None)

# ---------------- factual fixes ----------------
a = I["ACHV"]
a["cfo"] = "Ben Halladay"  # Q3 2026 release (Nov 10): Halladay appointed CFO
a["debt"] = 13.1e6; a["debt_note"] = "Convertible term loan: $13.1M principal outstanding at Sep 30 2026 (10-Q); was 0"
if isinstance(a.get("inputs"), dict):
    # 110.03M basic (Nov 10 cover) + 63.06M warrants @ WAEP $3.44 by treasury method at $5.15 (20.94M) + 14.87M RSUs + 0.24M pre-funded
    a["inputs"]["fd_shares_m"] = 146.1; a["inputs"]["date"] = TODAY
    a["inputs"]["fd_note"] = "110.03M basic + 20.94M treasury-method warrants (63.06M @ $3.44 WAEP) + 14.87M RSUs + 0.24M pre-funded (10-Q Sep 30 2026)"
    if a.get("price"): a["mc"] = a["price"] * 146.1e6
for k in ("pitch", "pitch_concise"): rep(a, k, "; $667M cap vs $202M cash.", "; $202M cash (Sep 30).")

r = I["ANRO"]
rep(r, "stage_full", "two Ph3s planned: PACE-2 early 2027, PACE-3 (monotherapy) 2H 2027, pending FDA alignment",
    "PACE-2 Ph3 (n~357, adjunctive) starts early 2027 after Dec 10 FDA Type C feedback; PACE-3 (monotherapy) 2H 2027 pending FDA")

r = I["BDTX"]
for c in r.get("cat_sched") or []:
    if c.get("e") == "Ph3 plan (EGFR NSCLC)":
        c.update({"st": "done", "out": "EOP2 Oct 1: randomized Ph3 (n=300) vs osimertinib/afatinib, CNS-ORR (AA) + PFS; start 2Q27", "dd": "2026-11-10", "src": SRC["BDTX_Q3"]}); c.pop("note", None)
    if c.get("e") == "Silevertinib dose-optimized data":
        c.update({"st": "done", "out": "Updated 200 mg Ph2 (n=43): ORR 60%, mPFS 15.0 mo; 150 mg Cohort 4 only began dosing in 3Q26", "dd": "2026-11-10", "src": SRC["BDTX_Q3"]}); c.pop("note", None)
r["val_note"] = "Odds 20% (framework): EGFR-NCM selected, FDA EOP2 (Oct 1 2026) agreed CNS-ORR/PFS endpoints at 150 mg; single-arm Ph2 (60% ORR, 15.0-mo mPFS, n=43); Ph3 vs osimertinib/afatinib starts 2Q27."

r = I["DMRA"]
r["cash"] = 528.5e6 + 269.9e6
r["cash_note"] = "Sep 30 2026 $528.5M + $269.9M net Dec 16-17 offering (9.58M sh at $30 incl. option)"
if isinstance(r.get("inputs"), dict):
    r["inputs"]["fd_shares_m"] = round(79.993 + 9.583334, 4); r["inputs"]["date"] = TODAY
    if r.get("price"): r["mc"] = r["price"] * r["inputs"]["fd_shares_m"] * 1e6
rep(r, "efficacy", "$540.5M cash, runway into 2H 2029.", "Dec 2026 offering raised $269.9M net; runway into 2030.")

r = I["LEGN"]
r["ceo"] = "Ingrid Zhang"  # appointed CEO (Q3 2026 release, Nov 10)
r["call_reason"] = "Long: Carvykti is the best-selling myeloma CAR-T (Q3 net trade sales ~$710M, +36% YoY, ~$2.8B annualized) with a PFS hazard ratio of 0.26 in CARTITUDE-4."
r["pos_comm_why"] = "Q3 2026 ~$710M (+36% YoY) = ~$2.8B run-rate, 61% of the $4.65B peak and growing; anito-cel (PDUFA Dec 23) contests late lines"
r["val_note"] = "Launch odds 75%: Carvykti run-rate ~$2.8B (Q3 $710M, +36% YoY) against a $4.65B peak, still growing."
for c in r.get("cat_sched") or []:
    if c.get("e") == "LB2501 in vivo CAR-T US IND (multiple myeloma)":
        c.update({"e": "LB2501 in vivo CD19/CD20 CAR-T US IND (B-cell malignancies)", "st": "done", "out": "FDA IND cleared (reported Nov 10 2026)", "dd": "2026-11-10", "src": SRC["LEGN_Q3"]}); c.pop("note", None)
th = TH["theses"].get("LEGN")
if th:
    th["th_view"] = r["call_reason"]
    th["th_miss"] = th["th_miss"].replace("against a ~$2.6B run rate", "against a ~$2.8B run rate")
    for n in th.get("ceo_notes") or []:
        if n.get("t", "").startswith("Name a permanent CEO"):
            n["t"] = "With Ingrid Zhang now CEO, publish the J&J repayment schedule; the discount is about cash claims, not the drug."

r = I["NVCT"]
r["pos_comm"] = 0.39
r["pos_comm_why"] = "US approval ~86% (framework: Ph3-equivalent, positive China H2H Ph3, factor B validated) x ~45% of reaching a 20% PNH share vs iptacopan"
r["val_note"] = "Launch odds 39%: US approval ~86% on the China H2H Ph3 and validated factor-B mechanism (FDA path update due YE2026), x ~45% to win 20% of PNH vs oral iptacopan."

r = I["RGNX"]
rep(r, "stage_full", "met primary endpoint (Aug 2026)", "met primary endpoint (topline May 2026)")
rep(r, "efficacy", "BLA submission under accelerated approval planned for Q3 2026 (not yet filed), potential FDA decision H2 2027.",
    "BLA submission under accelerated approval slipped from Q3 2026 to Q1 2027 (not yet filed), potential approval 2H 2027.")
rep(r, "efficacy", "REGENXBIO cites recently observed FDA flexibility on its separate Hunter syndrome (RGX-121/NAVSUNLI) program as an encouraging read-through for this filing strategy.",
    "Caution: FDA's Feb 2026 CRL for RGX-121 (MPS II) questioned its external control and surrogate endpoint, and RGX-121 went on clinical hold in Aug 2026.")

r = I["STTK"]
r["stage"] = "Phase 2b"  # RECEPTIVE-CD1 randomized Ph2b initiated 3Q26 (10-Q)
r["val_note"] = "Odds 23% = Ph2 autoimmune base for an antibody (BIO 2011-20); no SL-325 efficacy data yet. TL1A Ph2 wins (tulisokibart, duvakitug) are not approvals, so no factor. Peak: 4th-5th entrant; Ph2b data 1H28."

r = I["VSTM"]
r["call_reason"] = "Long: VS-7375 shows 41% confirmed ORR in 2L+ KRAS G12D pancreatic cancer and a 1L Ph3 is coming. Dilution is the cost."
r["val_note"] = "VS-7375 (KRAS G12D): 41% cORR in 2L+ G12D PDAC (n=22), 43% in 2L+ NSCLC; FDA-aligned 1L PDAC Ph3 (TARGET-D 301); RAS(ON) daraxonrasib approval validates the target and competes. Odds 24%. AVMAPKI valued as marketed ($150M peak)."
r["pos_comm_why"] = "AVMAPKI LGSOC ~$100M run-rate; the rest is VS-7375 (odds from the framework)"

for t in EV: I[t]["inputs_reviewed"] = TODAY
I["LEGN"]["inputs_reviewed"] = TODAY

# apply the framework for these tickers so pos/pos_fw/pos_chain are set now
spec = importlib.util.spec_from_file_location("odds_framework", root / "scripts/odds_framework.py"); of = importlib.util.module_from_spec(spec); spec.loader.exec_module(of)
n_fw, n_set, rep_ = of.apply(D, only=set(EV) | {"LEGN"})
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(TP, "w"), ensure_ascii=False, indent=1)
print("w2-a4:", n_fw, "leads with evidence;", ", ".join(f"{t} {a}->{b}" for t, a, b in rep_))
