"""Dec 18 2026 (wave 2, group a3): odds framework evidence for ACAD ANNX BCYC DMAC HROW KRSA NVAX RCUS SRZN VOR.
Each unapproved lead (and BCYC's judged nuzefatide program) gets r.odds_ev (cited likelihood ratios); approved leads
(HROW, NVAX) keep judged launch odds with pos_comm_why. Overrides only with a written reason (ANNX, BCYC).
Factual fixes on the way:
- DMAC: Nov 24 2026 $86M offering (10.75M sh at $8, $80.4M net, 424B5) added to cash and shares; prevalence 160K ->
  700K (US acute ischemic strokes a year, pool table) so the framework no longer applies a rare-disease uplift;
  ReMEDy1's primary was safety, not efficacy (Int J Stroke 2026) - val_note corrected.
- BCYC: drug field named BT5528/EphA2 while moa, indication and peak are zelenectide (Nectin-4, 1L mUC); drug fixed.
- SRZN: drug field said pre-IND although the DUET Ph1b dosed its first patient (Nov 2026).
- VOR/ACAD/SRZN val_note odds figures updated to the framework result.
Idempotent. Run scripts/odds_framework.py after it (the build does)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))

ACAD_Q = "https://www.sec.gov/Archives/edgar/data/1070494/000119312526401157/d168737dex991.htm"
ANNX_DEC10 = "https://finviz.com/news/432605/annexon-announces-positive-regulatory-developments-with-european-chmp-and-us-fda-for-tanruprubart-in-guillain-barre-syndrome"
BCYC_ASCO = "https://www.sec.gov/Archives/edgar/data/1761612/000110465926065231/"
BCYC_Q3 = "https://www.sec.gov/Archives/edgar/data/1761612/000110465926119858/tm2628394d1_ex99-1.htm"
BCYC_AACR = "https://www.sec.gov/Archives/edgar/data/1761612/000110465926045198/"
DMAC_424 = "https://www.sec.gov/Archives/edgar/data/1401040/000143774926038178/dmtp20261120_424b5.htm"
DMAC_10Q = "https://www.sec.gov/Archives/edgar/data/1401040/000143774926036602/dmtp20260930_10q.htm"
REMEDY1 = "https://doi.org/10.1177/17474930251396480"

EV = {
 "ACAD": [  # remlifanserin, two ongoing Ph3s in AD psychosis after the Ph2 portion of RADIANT
   {"f": "mechanism_validated", "lr": 1.4, "why": "5-HT2A inverse agonism approved in PD psychosis (Nuplazid); pimavanserin AD-psychosis signal faded", "src": "https://doi.org/10.14283/jpad.2018.29"},
   {"f": "prior_failure_same_drug", "lr": 0.6, "why": "RADIANT Ph2 missed primary SAPS-H+D (ES 0.26, p=0.06); 30 mg flat; CGI-S nominal p=0.008", "src": ACAD_Q},
   {"f": "high_placebo", "why": "Placebo improved SAPS-H+D by -10.4 (vs -12.6 on 60 mg) at week 6", "src": ACAD_Q}],
 "ANNX": [  # tanruprubart, GBS: one positive Ph3, MAA under review, US BLA 1Q27
   {"f": "pivotal_positive", "lr": 4, "why": "Placebo-controlled Ph3 met (n=241); single trial run in Bangladesh/Philippines, so low end", "src": "https://doi.org/10.3389/fneur.2025.1572949"}],
 "BCYC": [  # zelenectide pevedotin, 1L mUC, randomized Duravelo-2
   {"f": "mechanism_validated", "why": "Nectin-4/MMAE validated: enfortumab vedotin + pembrolizumab is 1L mUC standard of care", "src": BCYC_ASCO},
   {"f": "small_effect", "why": "Duravelo-2 response rates only 'comparable to' SOC, not better; edge is tolerability", "src": BCYC_ASCO}],
 "DMAC": [  # DM199, ReMEDy2 Ph2/3 in acute ischemic stroke
   {"f": "prior_failure_same_drug", "lr": 0.7, "why": "ReMEDy1 Ph2 (n=92): no efficacy difference at day 90; only post hoc non-EVT trend", "src": REMEDY1},
   {"f": "class_failure", "why": "Acute-stroke neuroprotective/adjunct drugs keep failing Ph3 (e.g. nerinetide ESCAPE-NA1)", "src": "https://pubmed.ncbi.nlm.nih.gov/32087818/"},
   {"f": "safety_signal", "lr": 0.85, "why": "ReMEDy1 SAEs 43.5% vs 31.1%; earlier hypotension events still slow ReMEDy2 sites", "src": DMAC_10Q}],
 "KRSA": [  # KRSA-028, preclinical TfR1-shuttled anti-amyloid antibody
   {"f": "mechanism_validated", "why": "Amyloid-lowering antibodies approved for early AD (lecanemab CLARITY AD)", "src": "https://pubmed.ncbi.nlm.nih.gov/36449413/"},
   {"f": "novel_modality", "lr": 0.9, "why": "No TfR1-shuttle antibody approved yet; TfR binding adds its own safety questions", "src": "https://www.sec.gov/Archives/edgar/data/1755237/000119312526448535/"}],
 "RCUS": [  # casdatifan, PEAK-1 Ph3 (casdatifan + cabozantinib vs cabozantinib) in post-IO ccRCC
   {"f": "mechanism_validated", "lr": 2.2, "why": "HIF-2a: belzutifan approved; LITESPARK-011 (belzutifan+TKI) beat cabozantinib on PFS post-IO", "src": "https://ascopost.com/articles/2026/05-may/belzutifan-lenvatinib-outperforms-cabozantinib-after-checkpoint-inhibitors-in-advanced-renal-cell-carcinoma/"}],
 "SRZN": [  # SZN-8141, DUET Ph1b in DME
   {"f": "mechanism_validated", "lr": 1.3, "why": "Anti-VEGF arm is validated in DME (aflibercept); the Fzd4/Wnt arm has no human data", "src": "https://pubmed.ncbi.nlm.nih.gov/25012934/"}],
 "VOR": [  # telitacicept, UPSTREAM MG global Ph3
   {"f": "same_molecule_ph3_elsewhere", "why": "RemeGen's randomized placebo-controlled China Ph3 in gMG (n=114): MG-ADL -5.74 vs -0.91; approved in China for gMG",
    "src": "https://www.neurologylive.com/view/investigational-telitacicept-significantly-improves-myasthenia-gravis-outcomes-phase-3-study"},
   {"f": "high_placebo", "lr": 0.85, "why": "Global gMG trials see far more placebo response (ADAPT ~30% MG-ADL responders) than China's -0.91", "src": "https://pubmed.ncbi.nlm.nih.gov/34146511/"}],
}
for t, ev in EV.items():
    I[t]["odds_ev"] = ev; I[t].pop("odds_stage_override", None)
    if t not in ("ANNX", "BCYC"): I[t].pop("pos_override_why", None)

# overrides (framework result differs and the catalog cannot express the reason)
I["ANNX"]["pos"] = 0.45
I["ANNX"]["pos_override_why"] = ("Framework ~90% assumes regulators accept the single ex-US Ph3; the CHMP held an oral explanation "
                                 "(opinion Jan 2027) and FDA asked for IGOS observational data before a 1Q27 BLA (Dec 10 2026)")
I["BCYC"]["pos"] = 0.10
I["BCYC"]["pos_override_why"] = ("Framework ~17% assumes a sponsor runs the Ph3; Bicycle deprioritized zelenectide for internal "
                                 "development (Q3 2026 release), so approval needs a partner first")

# BCYC: lead fields describe zelenectide (Nectin-4, 1L mUC); the drug field named the EphA2 program
I["BCYC"]["drug"] = "Zelenectide pevedotin (BT8009) — Nectin-4 Bicycle drug conjugate (deprioritized for internal development) + nuzefatide pevedotin (EphA2, PDAC Ph2)"
for pr in I["BCYC"].get("programs") or []:
    if pr.get("name", "").startswith("Nuzefatide"):
        pr["odds_ev"] = [{"f": "class_failure", "lr": 0.6, "why": "EphA2 antibody approaches failed on toxicity or efficacy (company, AACR 2026); no human PDAC efficacy yet", "src": BCYC_AACR}]
        pr.pop("pos_override_why", None)

# SRZN: no longer pre-IND
I["SRZN"]["drug"] = "SZN-8141 — Wnt-modulating bispecific (Fzd4 agonist + anti-VEGF; DUET Ph1b first patient dosed Nov 2026)"
I["SRZN"]["val_note"] = ("Odds from the framework (Ph1 ophthalmology base, antibody; anti-VEGF arm validated, Wnt arm unproven): no human "
                         "data yet. Peak: DME/wAMD market ~$15B; a later Wnt+anti-VEGF entrant behind Merck's Restoret plausibly takes "
                         "~5-7% -> ~$1.0B. Ph1b data 2H27, Ph2a 2028, approval ~2032.")

# DMAC: Nov 24 2026 offering; prevalence; ReMEDy1 wording
r = I["DMAC"]
r["cash"] = 34.9e6 + 80.4e6
r["cash_note"] = "Sep 30 2026 $34.9M + $80.4M net Nov 24-25 offering (10.75M sh at $8.00; 424B5); proceeds earmarked for PE/FGR"
if isinstance(r.get("inputs"), dict):
    r["inputs"]["fd_shares_m"] = 64.7045; r["inputs"]["date"] = "2026-12-18"
if r.get("price"):
    r["mc"] = r["price"] * 64.7045e6; r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
r["prevalence"] = 700000
r["call_reason"] = "Strong short: DM199 showed no efficacy in stroke (ReMEDy1), a field with almost no Ph3 successes; the Nov raise funds preeclampsia/FGR."
r["val_note"] = ("Odds from the framework (Ph2/3 neurology base): ReMEDy1 (Ph2, primary = safety) showed no day-90 efficacy difference, "
                 "acute-stroke adjuncts keep failing Ph3, and SAEs ran higher on drug. Peak $900M: ischemic-stroke patients not given "
                 "thrombolysis/thrombectomy; ~10% uptake. Preeclampsia/FGR (early open-label signal, Nov 2026) is unvalued.")
th = TH["theses"].get("DMAC")
if isinstance(th, dict):
    th["th_view"] = r["call_reason"]

# text that quoted old odds
I["ACAD"]["val_note"] = ("Lead is remlifanserin (odds from the framework: RADIANT Ph2 narrowly missed at 60 mg with high placebo response; "
                         "two Ph3s continue). Nuplazid and Daybue are valued separately as marketed (2026 guide $760-775M and $505-520M; Q3 net income $54M).")
I["VOR"]["val_note"] = ("Odds from the framework: RemeGen's randomized placebo-controlled China Ph3 (n=114) met (MG-ADL -5.74 vs -0.91; "
                        "QMG -8.66 vs -2.27 at wk 24) and telitacicept is approved in China for gMG; global UPSTREAM MG is fully enrolled "
                        "(topline 1H27). Discounted for higher placebo response in global trials.")

# approved leads: launch odds judged
I["HROW"]["pos_comm"] = 0.65
I["HROW"]["pos_comm_why"] = "VEVYE Q3 $39.7M (+75% y/y, TRx +83%), ~$159M run-rate = 40% of the $400M peak; new national plan coverage Jan 2027"

for t in ["ACAD", "ANNX", "BCYC", "DMAC", "HROW", "KRSA", "NVAX", "RCUS", "SRZN", "VOR"]:
    I[t]["inputs_reviewed"] = "2026-12-18"

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-a3: odds evidence recorded for", ", ".join(EV), "+ BCYC nuzefatide; DMAC raise; BCYC/SRZN drug text")
