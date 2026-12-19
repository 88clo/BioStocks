"""Dec 18 2026 wave 2, group o12: full review of ADRX AUPH CGTX DRTS GENB IOVA LXEO NERV PLX SABS TRVI XLO.
Each name was rebuilt from its Q3 2026 8-K/6-K earnings exhibit, 10-Q and later 8-Ks (SEC EDGAR) before comparing with our
inputs; only sourced errors are changed. Odds evidence is recorded in r.odds_ev / p.odds_ev (scripts/odds_framework.py sets pos).
Idempotent: every field is assigned, programs are replaced by name, catalyst rows are rebuilt.
After applying, run scripts/odds_framework.py (pos from evidence) and scripts/build_pipeline_programs.py.

Main fixes
- AUPH: drug/indication said zetomipzomib (Kezar, closed May 11 2026) is the 'primary pipeline focus'; the Q3 10-Q describes only
  aritinercept as in development. Call reason quoted +23% growth (Q3 LUPKYNIS +12% y/y, 9M +18%); peak $650M -> $500M on the
  run-rate ($310-315M FY26 product guide); $55M finance lease added as debt; a stale 'Q3 2026 late' catalyst replaced.
- NERV: $60M 'debt' is the non-recourse Royalty Pharma seltorexant royalty liability (repaid only by Janssen royalties) -> 0;
  share count 75.3M counted out-of-the-money preferred warrants ($2.11/sh) without their cash -> 52.5M; RP milestones (up to $95M) added.
- SABS: peak $3.0B contradicted its own basis ($1.25B); in-the-money Series B warrants (90.5M @ $1.75 expiring at SAFEGUARD
  enrollment, 49.65M @ $2.19) now counted with their cash; topline moved to late 4Q27/early 1Q28 (Dec 17 8-K); modality fixed.
- IOVA: peak $2.25B for 2L+ melanoma implied ~5K US patients a year (half the pool) -> $1.3B; lifileucel NSCLC (sBLA 2027),
  frontline melanoma (TILVANCE-301) and sarcoma (SARATOGA) were not valued -> judged programs.
- TRVI: lead peak $1.5B included refractory chronic cough (only Ph2b) at the IPF Ph3 odds -> lead (IPF + non-IPF ILD cough)
  $800M on the IPF pool, RCC a separate Ph2 program.
- DRTS: ReSTART topline is 1Q27 (Q3 release); GBM (REGAIN) and pancreatic (IMPACT) valued as programs; cash +$20M Tolmar milestone.
- CGTX: peak $94.5M (5.2K patients, unsourced) -> $700M for DLB psychosis (no approved drug; ~75% of ~1M US DLB).
- ADRX: shares/cash missing the Oct 1 over-allotment; agazisiran (CFB siRNA, 3 Ph2s) not valued -> program; HAE peak trimmed.
- GENB: cash +$30M Zealand upfront; bogus '2H27 Ph3 init' row removed; '2H 2027 topline' in call reason is not guided.
- LXEO: cash $219.1M (Q3 release); SUNRISE-FA 2H26 data row done (Nov 2026 ICAR); LX2020 program odds recorded.
- XLO: peak basis described vilastobart, not the lead XTX501; XTX501 first-patient row done; call reason about vilastobart.
- PLX: catalyst text and peak basis cleaned (RELEASE Ph2 topline 2H27).
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
R = "2026-12-18"
E = "https://www.sec.gov/Archives/edgar/data/"
PM = "https://pubmed.ncbi.nlm.nih.gov/"


def ev(f, why, src, lr=None):
    d = {"f": f, "why": why[:100], "src": src}
    if lr is not None: d["lr"] = lr
    return d


def set_progs(r, new, drop=()):
    names = {x["name"] for x in new} | set(drop)
    keep = [x for x in (r.get("programs") or []) if x.get("name") not in names and not any(str(x.get("name", "")).startswith(d) for d in drop)]
    r["programs"] = keep + new


def fd(r, v):
    r.setdefault("inputs", {})["fd_shares_m"] = v
    r["mc"] = r["price"] * v * 1e6


# ---------------- ADRX
r = IX["ADRX"]; S = E + "1802369/000119312526458321/adrx-ex99_1.htm"; SP = E + "1802369/000119312526458321/adrx-ex99_2.htm"
fd(r, 111.193)
r["cash"] = 963.3e6
r["cash_note"] = "Sep 30 2026 $901.0M + ~$62.3M net from the Oct 1 over-allotment (3.94M sh); runway into 2030 (Q3 release)"
r["peak_sales"] = 800e6
r["peak_basis"] = "~1.5K US x $400K + ~1K EU5 x $200K; a late (6th+) HAE prophylaxis entrant, q3-6 month dosing"
r["odds_ev"] = [
    ev("mechanism_validated", "PKK knockdown validated: donidalorsen (PKK antisense) positive Ph3 OASIS-HAE", PM + "38819395/", 2.0),
    ev("regulator_agreed", "FDA input on Ph3 endpoint (attacks before day 22 excluded); Fast Track Aug 2026", SP, 1.2),
]
set_progs(r, [{
    "name": "Agazisiran (CFB siRNA) IgAN / C3G / PNH", "kind": "pipeline", "stage": "Phase 2", "y": 5, "peak": 1.5e9, "pos": 0.2,
    "ta": "Kidney", "prevalence": 150000,
    "note": "Wholly owned; 3 Ph2s, IgAN 9-month UPCR mid-2027, C3G/PNH 2H27 (Q3 release); Ph1 up to 99.9% AP inhibition",
    "odds_ev": [ev("mechanism_validated", "Factor B inhibition validated: iptacopan positive Ph3 in IgAN (APPLAUSE) and approved", PM + "39453772/", 2.0)],
}])
r["val_note"] = ("HAE peak $0.8B (crowded prophylaxis market); agazisiran (CFB) valued as a Ph2 program at $1.5B; "
                 "AbbVie collaboration ($335M upfront, other targets) milestones not counted.")
r["inputs_reviewed"] = R

# ---------------- AUPH
r = IX["AUPH"]; S = E + "1600620/000160062026000074/exhibit991_q32026earningsr.htm"; Q = E + "1600620/000160062026000075/auph-20260930.htm"
r["drug"] = "LUPKYNIS (voclosporin)"
r["indication"] = ("Lupus nephritis (LUPKYNIS, commercial, US); pipeline: aritinercept (BAFF/APRIL) Ph1 in four autoimmune "
                   "indications; zetomipzomib (Kezar, acquired May 2026) not listed as in development in the Q3 10-Q")
r["peak_sales"] = 500e6
r["peak_basis"] = "LUPKYNIS US ~$315M in 2026 (+12% y/y in Q3) growing to ~$500M; generic entry not before Dec 2036"
r["pos_comm"] = 0.8
r["pos_comm_why"] = "Q3 sales $79.4M (+12% y/y, 9M +18%); FY26 guide $310-315M; $500M needs ~10%/yr for 5 yrs"
r["debt"] = 55.2e6
r["debt_note"] = "Finance lease liabilities $16.2M current + $39.0M long-term (dedicated manufacturing capacity), Sep 30 2026"
r["call_reason"] = ("LUPKYNIS grew 12% y/y in Q3 ($79.4M; FY26 guide $310-315M) with generics barred until Dec 2036 (Teva settlement); "
                    "profitable, $487M cash and buybacks; aritinercept (BAFF/APRIL) is early.")
r["catalyst"] = "FY2026 results vs $310-315M LUPKYNIS guide (early 2027); aritinercept Ph1 data (no date guided)"
r["cat_sched"] = [
    {"t": "ongoing", "e": "LUPKYNIS (lupus nephritis) sales", "st": "und"},
    {"t": "1Q27", "e": "FY2026 results vs $310-315M LUPKYNIS product-sales guide (raised Oct 30)", "k": 1, "s": "2027-02-01",
     "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": S},
    {"t": "ongoing", "e": "Aritinercept (BAFF/APRIL) clinical development in four indications; PRESERVE Ph4", "st": "und"},
]
r["inputs_reviewed"] = R

# ---------------- CGTX
r = IX["CGTX"]; S = E + "1455365/000110465926122952/tm2629072d1_ex99-1.htm"; SO = E + "1455365/000110465926117948/tm2628101d1_ex99-1.htm"
SM = E + "1455365/000110465926021904/"
r["indication"] = "Dementia with Lewy bodies psychosis (Ph3 FDA-aligned, not started); early Alzheimer's (START Ph2, 2H27)"
r["peak_sales"] = 700e6
r["net_price"] = 18000
r["prevalence"] = 1000000
r["peak_basis"] = "DLB ~1M US, ~75% with psychosis; ~30K US + ~10K EU5 on drug x ~$18K; no approved DLB drug"
r["odds_ev"] = [
    ev("rct_ph2_positive", "SHIMMER Ph2 (n=130) exploratory RCT: 86% slowing on NPI-12 vs placebo", SM, 1.3),
    ev("regulator_agreed", "FDA aligned on Ph3 dose, duration, NPI-2 primary endpoint (Oct 22 2026)", SO, 1.3),
    ev("financing_risk", "Cash $31.5M, runway to 4Q27; Ph3 unfunded; Nasdaq bid-price deficiency", S, 0.8),
]
r["call_reason"] = ("Zervimesine's DLB signal is exploratory (SHIMMER n=130, 86% slowing on NPI-12) and the FDA-aligned Ph3 in "
                    "DLB psychosis is unfunded: cash $31.5M lasts to 4Q27.")
r["inputs_reviewed"] = R
TH["theses"]["CGTX"] = {"th_view": "Zervimesine's DLB signal is exploratory (SHIMMER n=130) and the FDA-aligned Ph3 in DLB psychosis is unfunded (cash $31.5M).",
                        "th_cat": "Ph3 start (no date guided) and START AD Ph2 topline (2H 2027). The financing terms for the Ph3 decide dilution."}

# ---------------- DRTS
r = IX["DRTS"]; S = E + "1871321/000121390026122234/ea031235801ex99-1.htm"; ST = E + "1871321/000121390026130685/ea031592501ex99-1.htm"
SG = E + "1871321/000121390026120072/ea031236301ex99-1.htm"
r["cash"] = 115.7e6
r["cash_note"] = "Sep 30 2026 $95.7M (cash + short-term deposits, excl. $4.1M restricted) + $20M Tolmar milestone payable Dec 18 2026"
r["debt"] = 6.6e6
r["debt_note"] = "Long-term loan $6.6M (Sep 30 2026); leases and the $66M non-cash warrant liability excluded"
r["peak_sales"] = 350e6
r["peak_basis"] = "Recurrent cSCC ~80K US+EU5 a year; ~9K treated (~11%) x ~$40K a procedure"
r["odds_ev"] = [ev("single_arm_only", "ReSTART cSCC pivotal is single-arm (ORR-based device PMA)", S, 0.8)]
set_progs(r, [
    {"name": "Alpha DaRT recurrent glioblastoma (REGAIN)", "kind": "pipeline", "stage": "Phase 1/2", "y": 4, "peak": 250e6, "pos": 0.1,
     "ta": "Cancer brain", "note": "8/8 alive, 6/6 RANO responses (5 CR) at 6.9 mo; FDA allowed expansion to 20 pts (Nov 15 2026)",
     "odds_ev": [ev("single_arm_only", "Single-arm pilot, n=8; radiation necrosis vs recurrence not yet resolved", SG, 0.8)]},
    {"name": "Alpha DaRT pancreatic cancer add-on (IMPACT)", "kind": "pipeline", "stage": "Phase 1/2", "y": 6, "peak": 800e6, "pos": 0.05,
     "ta": "Cancer pancreas", "note": "48-pt pilot with 1L chemo fully enrolled; initial data early 2027 (Q3 release); ~105K US+EU5 PDAC/yr",
     "odds_ev": [ev("single_arm_only", "Single-arm pilot add-on to chemo; no randomized data", S, 0.8)]},
])
r["call_reason"] = ("ReSTART (cSCC pivotal) reads out 1Q27 toward a PMA; GBM (REGAIN: 8/8 alive, 6/6 responses) and pancreatic "
                    "(IMPACT, 48 pts, data early 2027) are valued as early programs; Tolmar paid $20M on the first US prostate patient.")
r["catalyst"] = "ReSTART cSCC pivotal topline 1Q27 then FDA submission; REGAIN GBM and IMPACT pancreatic data early 2027"
r["cat_sched"] = [
    {"t": "1Q27", "e": "ReSTART cSCC pivotal topline, then potential FDA submission", "k": 1, "s": "2027-01-01", "d": "2027-03-31",
     "lab": "1Q27", "p": 3, "st": "up", "src": S},
    {"t": "1Q27", "e": "REGAIN recurrent GBM additional interim data; IMPACT pancreatic initial data", "s": "2027-01-01", "d": "2027-03-31",
     "lab": "1Q27", "p": 2, "st": "up", "src": S},
    {"t": "12/18/26", "e": "First US recurrent prostate patients treated (ReFOCUS); $20M Tolmar milestone", "s": "2026-12-18", "d": "2026-12-18",
     "lab": "Dec '26", "p": 2, "st": "done", "out": "First two patients treated; $20M milestone payable", "dd": "2026-12-18", "src": ST},
]
r["inputs_reviewed"] = R
TH["theses"]["DRTS"] = {"th_view": "Half right: cSCC is the first filing (ReSTART topline 1Q27), but GBM and pancreatic are where the larger value could be; both are still pilots.",
                        "th_cat": "ReSTART cSCC pivotal topline (1Q27); IMPACT pancreatic initial data (early 2027)."}

# ---------------- GENB
r = IX["GENB"]; S = E + "2100782/000119312526456921/ck0002100782-ex99_1.htm"
r["cash"] = 434.2e6
r["cash_note"] = "Sep 30 2026 $404.2M + $30M Zealand upfront received Oct 2026; runway into 1H28 (Q3 release)"
r["peak_basis"] = "Severe asthma ~4.5M US+EU5; ~50K on drug (~1%) x ~$40K; COPD upside not counted"
r["odds_ev"] = [
    ev("mechanism_validated", "Anti-TSLP validated: tezepelumab cut exacerbations in Ph3 NAVIGATOR and is approved", PM + "33979488/", 2.0),
    ev("surrogate_risk", "Ph3 dose/interval chosen on Ph1 biomarker data; no Ph2 exacerbation data", S, 0.8),
]
r["call_reason"] = ("GB-0895 (anti-TSLP every 26 weeks) is in two Ph3s with no topline date guided; it went to Ph3 on Ph1 biomarker "
                    "data, in a class tezepelumab already validated and leads.")
r["catalyst"] = "SOLAIRIA-1/2 Ph3 (52-week exacerbation endpoint) enrolling; topline timing not guided"
r["cat_sched"] = [{"t": "TBD", "e": "SOLAIRIA-1/2 Ph3 topline (severe asthma; 52-week exacerbation rate); timing not guided", "k": 1, "st": "und", "src": S}]
r["inputs_reviewed"] = R

# ---------------- IOVA
r = IX["IOVA"]; S = E + "1425205/000110465926123030/tm2628901d1_ex99-1.htm"; Q = E + "1425205/000119312526448809/iova-20260930.htm"
fd(r, 464.685)
r["peak_sales"] = 1.3e9
r["peak_basis"] = "2L+ melanoma: ~2.2K US x ~$450K + ex-US ~$0.3B; other indications valued as programs"
r["pos_comm"] = 0.75
r["pos_comm_why"] = "US Amtagvi $102M in Q3 (+77% y/y, +12% q/q); $1.3B needs ~2x today's US patients plus ex-US"
r["share_note"] = "462.66M common (Oct 27) + 2.03M from convertible preferred (Series A 0.10M, Series B 1.93M), 10-Q"
set_progs(r, [
    {"name": "Lifileucel 2L non-squamous NSCLC (IOV-LUN-202)", "kind": "pipeline", "stage": "Phase 3", "y": 2, "peak": 800e6, "pos": 0.5,
     "ta": "Cancer lung", "note": "24.6% ORR in 69 pts vs docetaxel ~13%; sBLA planned 2027; ~1.8K US pts x ~$450K",
     "odds_ev": [ev("pivotal_positive", "Registrational cohorts: 24.6% ORR in 69 pts, durable; Fast Track", S, 3),
                 ev("single_arm_only", "Single-arm accelerated-approval package in 2L NSCLC; confirmatory trial needed", S, 0.7)]},
    {"name": "Lifileucel + pembrolizumab frontline melanoma (TILVANCE-301)", "kind": "pipeline", "stage": "Phase 3", "y": 3, "peak": 600e6,
     "pos": 0.5, "ta": "Cancer skin", "note": "Incremental to 2L; Ph2 IOV-COM-202 ORR 62.5% (n=24); ORR interim for sBLA",
     "odds_ev": [ev("mechanism_validated", "Lifileucel approved in 2L melanoma; Ph2 combo ORR 62.5%, CR 29.2% (n=24)", S, 1.5)]},
    {"name": "Lifileucel UPS / DDLPS sarcoma (SARATOGA)", "kind": "pipeline", "stage": "Phase 2", "y": 3, "peak": 400e6, "pos": 0.2,
     "ta": "Cancer sarcoma", "note": "Registrational single-arm ~40+40 pts; confirmed ORR 55.6% (5/9); FDA aligned on AA path",
     "odds_ev": [ev("regulator_agreed", "FDA aligned on registrational design and accelerated approval path; FTD", S, 1.3),
                 ev("single_arm_only", "Single-arm; efficacy so far in 9 patients", S, 0.8)]},
])
r["call_reason"] = ("Amtagvi US sales reached ~$102M in Q3 (+77% y/y; FY26 guide $410-420M, ~60% gross margin); the NSCLC sBLA "
                    "(24.6% ORR in 69 pts) is planned for 2027 and UK/Swiss approvals could come 1Q27; cash ~$382M.")
r["inputs_reviewed"] = R

# ---------------- LXEO
r = IX["LXEO"]; S = E + "1907108/000119312526462015/lxeo-ex99_1.htm"; Q = E + "1907108/000119312526462020/lxeo-20260930.htm"
SJ = E + "1907108/000119312526270275/lxeo-ex99_1.htm"
r["cash"] = 219.1e6
r["cash_note"] = "Cash, equivalents and marketable securities $219.1M at Sep 30 2026; runway into 2028 (Q3 release)"
r["odds_ev"] = [
    ev("regulator_agreed", "SUNRISE-FA 2 protocol/SAP finalized with FDA feedback for accelerated approval", SJ, 1.3),
    ev("surrogate_risk", "LVMI surrogate; open-label, 13 treated vs 13 untreated controls", SJ, 0.8),
    ev("cmc_risk", "AAV manufacturing with reduced PPQ batches for a 2028 BLA", SJ, 0.9),
]
set_progs(r, [{
    "name": "LX2020 (PKP2 arrhythmogenic cardiomyopathy)", "kind": "pipeline", "stage": "Phase 1/2", "y": 4, "peak": 1.2e9, "pos": 0.2,
    "prevalence": 60000,
    "note": "High dose NSVT -80%, PVC -44% (n=7); RMAT; FDA open to NSVT surrogate; pivotal start 2H27 (Nov 16 2026)",
    "odds_ev": [ev("single_arm_only", "Uncontrolled Ph1/2, n=7 at the high dose", S, 0.8),
                ev("regulator_agreed", "FDA open to NSVT as primary surrogate for accelerated approval; design not final", S, 1.2),
                ev("surrogate_risk", "NSVT surrogate; confirmatory evidence strategy still to be agreed", S, 0.85)],
}], drop=("LX2020",))
r["call_reason"] = ("LX2006 pivotal SUNRISE-FA 2 (n=26, 6-month LVMI topline) supports a 1H28 BLA; LX2020 (PKP2) cut NSVT 80% at "
                    "the high dose and heads to a pivotal study in 2H27; cash $219M lasts into 2028.")
r["catalyst"] = "SUNRISE-FA 2 topline (LVMI at 6 months) 2H27; LX2020 pivotal design 1H27, start 2H27"
r["cat_sched"] = [
    {"t": "Nov '26", "e": "SUNRISE-FA updated LVMI / frataxin data", "s": "2026-11-01", "d": "2026-11-30", "lab": "Nov '26", "p": 2,
     "st": "done", "out": "Cardiac and neurologic benefit up to 36 months; mFARS vs matched UNIFAI controls (ICAR 2026)", "dd": "2026-11-15", "src": Q},
    {"t": "1H27", "e": "LX2020 pivotal design, SAP and confirmatory strategy finalized", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27",
     "p": 2, "st": "up", "src": S},
    {"t": "2H 2027", "e": "SUNRISE-FA 2 topline (LVMI at 6 months; BLA 1H28)", "k": 1, "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27",
     "p": 2, "st": "up", "src": Q},
]
r["inputs_reviewed"] = R

# ---------------- NERV
r = IX["NERV"]; S = E + "1598646/000119312526450877/d192598dex991.htm"; Q = E + "1598646/000119312526451797/nerv-20260930.htm"
r["debt"] = 0
r["debt_note"] = "The $60M 'liability related to sale of future royalties' is non-recourse (repaid only by Janssen royalties to Royalty Pharma)"
fd(r, 52.46)
r["share_note"] = ("49.84M common (Nov 3) + 2.62M on preferred conversion; tranche A (32.3M sh, $68.3M) and B (18.9M sh, $40M) "
                   "warrants strike ~$2.11, out of the money at $1.90 and tied to a C19 win")
r["peak_basis"] = "~40K US patients x $25K net = $1.0B; negative symptoms have no approved drug"
r["val_note"] = "Peak $1.0B (~40K patients x $25K); odds from the framework after the 2024 CRL and the missed C07 Ph3."
r["odds_ev"] = [
    ev("prior_failure_same_drug", "Ph3 C07 missed its primary endpoint; FDA CRL Feb 26 2024", Q, 0.4),
    ev("rct_ph2_positive", "Ph2b C03 positive on negative symptoms (older, single trial)", Q, 1.4),
    ev("high_placebo", "Negative-symptom trials carry high placebo response", S, 0.8),
]
set_progs(r, [{
    "name": "Seltorexant milestones from Royalty Pharma (Janssen)", "kind": "pipeline", "stage": "Phase 3", "y": 2, "peak": 1.0e9, "pos": 0.5,
    "ta": "Psych",
    "partner": {"terr": 0, "roy_in": 0, "milestones": 47.5e6, "dev_share": 0, "books_sales": "Janssen", "src": Q,
                "why": "Royalty sold to Royalty Pharma 2021; up to $95M milestones on Ph3 completion, approvals, sales (half counted)"},
    "note": "Janssen MDD3001 met all endpoints (2024); MDD3002 stopped 2022; MDD3003, MDD3011 ongoing",
    "odds_ev": [ev("pivotal_positive", "MDD3001 Ph3 met all primary and secondary endpoints (May 2024)", Q, 4),
                ev("prior_failure_same_drug", "MDD3002 Ph3 stopped at interim (Jul 2022)", Q, 0.6)],
}])
r["call_reason"] = ("Roluperidone's confirmatory Ph3 (C19, n=380) reads out 2H27 after the 2024 CRL and a missed Ph3 (C07); negative "
                    "symptoms have no approved drug, and $80M of warrants are tied to a C19 win.")
r["inputs_reviewed"] = R
TH["theses"]["NERV"] = {"th_view": "Roluperidone targets negative symptoms of schizophrenia (no approved drug), but it already missed one Ph3 and got a CRL; C19 must confirm.",
                        "th_cat": "MIN-101C19 Part A topline (2H 2027). A miss on the negative-symptom factor score ends the program."}

# ---------------- PLX
r = IX["PLX"]; S = E + "1006281/000110465926124761/plx-ex99d1.htm"
r["peak_basis"] = "PRX-115 if it works: ~10K US+EU5 uncontrolled-gout pts (~3%) x ~$100K; Elfabrio/Elelyso valued separately"
r["odds_ev"] = [ev("mechanism_validated", "PEG-uricase validated: pegloticase met urate endpoint in Ph3 RCTs and is approved", PM + "21846852/", 2.0)]
r["catalyst"] = "PRX-115 Phase 2 RELEASE topline 2H 2027"
r["cat_sched"] = [
    {"t": "2H 2027", "e": "PRX-115 Phase 2 RELEASE topline (uncontrolled gout)", "k": 1, "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27",
     "p": 2, "st": "up", "src": S},
    {"t": "ongoing", "e": "Elfabrio (Fabry) / Elelyso supply; FY26 revenue guide $78-83M", "st": "und"},
]
r["inputs_reviewed"] = R

# ---------------- SABS
r = IX["SABS"]; S = E + "1833214/000119312526500300/sabs-ex99_1.htm"; Q = E + "1833214/000119312526448600/sabs-20260930.htm"
r["modality"] = "Antibody & protein"
r["peak_sales"] = 1.25e9
r["net_price"] = 50000
r["peak_basis"] = "New-onset stage 3 T1D ~114K US+EU5 a year; ~25K treated x ~$50K a course = $1.25B"
fd(r, 290.8)
r["cash"] = 472.3e6
r["cash_note"] = ("Sep 30 2026 $205.3M + in-the-money Series B warrants: 90.5M sh @ $1.75 ($158.4M, expire at SAFEGUARD "
                  "enrollment) and 49.65M sh @ $2.1875 ($108.6M); counted with the shares")
r["share_note"] = "91.14M common + 4.50M Series A + 52.26M Series B pref + 2.75M pre-funded + 140.15M ITM warrants; Tranche C ($6.30) excluded"
r["odds_ev"] = [
    ev("mechanism_validated", "Low-dose rabbit ATG preserved C-peptide vs placebo in TrialNet RCT (n=89, p=0.0003)", PM + "30012675/", 1.8),
    ev("novel_modality", "Human ATG from transchromosomic cattle; no randomized human data yet", S, 0.85),
]
r["catalyst"] = "SAFEGUARD (177 randomized) topline late 4Q27 / early 1Q28; PRISE-hATG Ph3 enrolling"
r["cat_sched"] = [
    {"t": "4Q27-1Q28", "e": "SAFEGUARD Ph2b topline (12-month C-peptide; 177 randomized)", "k": 1, "s": "2027-11-01", "d": "2028-03-31",
     "lab": "4Q27/1Q28", "p": 2, "st": "up", "src": S},
    {"t": "4Q26", "e": "SAFEGUARD full enrollment", "s": "2026-10-01", "d": "2026-12-31", "lab": "4Q26", "p": 3, "st": "done",
     "out": "SAFEGUARD enrollment complete, 177 randomized", "dd": "2026-12-17", "src": S},
    {"t": "4Q26", "e": "PRISE-hATG first patient dosed", "s": "2026-10-01", "d": "2026-12-31", "lab": "4Q26", "p": 3, "st": "done",
     "out": "First patient dosed in PRISE-hATG", "dd": "2026-12-01", "src": E + "1833214/000119312526483076/"},
]
r["call_reason"] = ("SAFEGUARD (177 randomized; 12-month C-peptide) reads out late 4Q27/early 1Q28; low-dose rabbit ATG preserved "
                    "C-peptide in a TrialNet RCT, and in-the-money warrants (~$267M) fund the program.")
r["inputs_reviewed"] = R

# ---------------- TRVI
r = IX["TRVI"]; S = E + "1563880/000119312526453670/trvi-ex99_1.htm"; Q = E + "1563880/000119312526453674/trvi-20260930.htm"
r["pool_key_fixed"] = "ipf"
r["indication"] = "Chronic cough in IPF (Ph3 OCEAN-1/2) and non-IPF ILD (Ph2 1Q27); refractory chronic cough (Ph2b LAKE) valued separately"
r["prevalence"] = 140000
r["peak_sales"] = 800e6
r["peak_basis"] = "IPF + non-IPF ILD cough: ~32K US+EU5 on drug (~11% of ~290K IPF) x ~$25K; RCC separate"
r["odds_ev"] = [
    ev("rct_ph2_positive", "Ph2b CORAL met primary: 24h cough frequency cut at all 3 doses (week 6)", Q, 2.0),
    ev("regulator_agreed", "End-of-Phase 2 meeting completed; two Ph3s (OCEAN-1/2) per FDA path", Q, 1.3),
    ev("high_placebo", "Cough-frequency trials show sizeable placebo reductions", Q, 0.9),
]
set_progs(r, [{
    "name": "Haduvio refractory chronic cough (LAKE Ph2b)", "kind": "pipeline", "stage": "Phase 2", "y": 4, "peak": 750e6, "pos": 0.15,
    "ta": "Lung", "prevalence": 2000000,
    "note": "RIVER Ph2a: 57% placebo-adjusted cut in 24h cough; LAKE SSRE early 1Q27, topline 2H27; ~30K pts x $25K",
    "odds_ev": [ev("rct_ph2_positive", "RIVER Ph2a crossover RCT met primary (57% placebo-adjusted)", Q, 1.5),
                ev("high_placebo", "RCC trials have high placebo response (gefapixant CRLs)", Q, 0.8)],
}])
r["call_reason"] = ("Haduvio's IPF-cough Ph3s are running (OCEAN-2 topline 2H27, OCEAN-1 1H28) on a positive Ph2b (CORAL); "
                    "refractory chronic cough is a separate Ph2b bet (LAKE re-sizing 1Q27); cash $299M lasts into 2030.")
r["catalyst"] = "LAKE RCC sample-size re-estimation early 1Q27; OCEAN-2 IPF cough Ph3 and LAKE topline 2H27; OCEAN-1 1H28"
r["cat_sched"] = [
    {"t": "1Q27", "e": "LAKE RCC Ph2b sample-size re-estimation outcome (early 1Q27)", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27",
     "p": 2, "st": "up", "src": S},
    {"t": "2H27", "e": "OCEAN-2 IPF-cough Ph3 topline (12-week)", "k": 1, "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 3,
     "st": "up", "src": S},
    {"t": "2H27", "e": "LAKE RCC Ph2b topline", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": S},
    {"t": "1H28", "e": "OCEAN-1 IPF-cough Ph3 topline (52-week)", "s": "2028-01-01", "d": "2028-06-30", "lab": "1H28", "p": 2, "st": "up", "src": S},
]
r["inputs_reviewed"] = R

# ---------------- XLO
r = IX["XLO"]; S = E + "1840233/000119312526454449/xlo-ex99_1.htm"
r["peak_basis"] = "XTX501 (PD-1/masked IL-2) if it works: ~8K NSCLC pts (~3% of ~270K US+EU5) x ~$170K"
r["odds_ev"] = [ev("class_failure", "PEG-IL-2 + PD-1 (bempeg + nivolumab) failed Ph3 PIVOT IO 001", PM + "37651676/", 0.6)]
r["call_reason"] = ("The lead is now XTX501 (PD-1/masked IL-2; first patient dosed, NSCLC data 4Q27); vilastobart spending is winding "
                    "down, and Gilead's IL-12 option follows a 1H27 data package.")
r["catalyst"] = "XTX501 initial Ph1 data in metastatic NSCLC 4Q27; Gilead IL-12 option data package 1H27"
r["cat_sched"] = [
    {"t": "3Q26", "e": "XTX501 (PD-1/masked IL-2) Ph1/2 first patient dosed", "s": "2026-07-01", "d": "2026-11-10", "lab": "2H26", "p": 2,
     "st": "done", "out": "First patient dosed in Ph1/2 (NSCLC and select solid tumors)", "dd": "2026-11-10", "src": S},
    {"t": "1H 2027", "e": "Efarindodekin (IL-12) option data package to Gilead", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2,
     "st": "up", "src": S},
    {"t": "Q4 2027", "e": "XTX501 initial Ph1 data in metastatic NSCLC", "k": 1, "s": "2027-10-01", "d": "2027-12-31", "lab": "4Q27", "p": 3,
     "st": "up", "src": S},
    {"t": "4Q27", "e": "XTX602 (CLDN18.2) and XTX701 (PSMAxSTEAP1) masked TCE INDs", "s": "2027-10-01", "d": "2027-12-31", "lab": "4Q27",
     "p": 1, "st": "up", "src": S},
]
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-o12 patch applied: 12 names")
