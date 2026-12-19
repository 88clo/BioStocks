"""Dec 18 2026 wave-2 full review, group o21 (Watch/Avoid): ANL BHVN CORT ELVN HELP KMDA MENS OCGN PVLA SMMT VANI.
Each name was rebuilt from its latest SEC filings (10-Q / 6-K / 8-K Ex.99.1) before comparing with our inputs; only
sourced errors are changed. Evidence for the odds framework is recorded as odds_ev (run scripts/odds_framework.py after).
Idempotent: every edit sets values or replaces rows by key.

Main fixes
- SMMT: HARMONi-3 squamous cohort hit PFS (HR 0.70 vs pembrolizumab+chemo, n=603; Nov 30 8-K) and was missing; lead was
  still the CRL'd EGFRm post-TKI BLA. Lead re-based to 1L squamous NSCLC; non-squamous, EGFRm and non-lung Ph3s are programs.
- HELP: $125M offering (Dec 2, 15.625M shares at $8, ~$116.2M net) missing from cash and shares; APPROACH row closed.
- MENS: cash was the Dec 2025 figure ($1.2M); Jun 30 2026 is $0.3M; debt omitted the $22.0M accrued guarantee obligation.
- ELVN: peak $3.5B exceeded the whole 2L+ CML pool; val_note/call_reason quoted other numbers. Ph3 stage override.
- PVLA: therapy area was Cardio (it is a rare skin/vascular-anomaly topical); call_reason began with ':'; NDA row closed.
- OCGN: OCU410ST (Stargardt, Ph2/3, topline 2Q27) and OCU410 (GA, Ph3 dosing) were not valued.
- VANI: $5.1M insider placement (Nov 16) missing; SLIM-1 row closed; peak_basis contradicted the peak.
- BHVN: BHV-1300 is a small-molecule degrader per the company (tagged bispecific); BHV-1300 Ph3 start row closed.
- CORT: Korlym run-rate and guidance text corrected; pos_comm_why added; relacorilant Cushing's program staged Filed.
- KMDA: approved portfolio had pos 0.9 and no pos_comm_why/peak_basis; moa described only AAT.
- ANL: AN4035 (pan-RAS(ON) ADC, Ph1 dosing since Sep 2026) not valued.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
R = "2026-12-18"

def cat_upsert(r, key, row):
    """replace the first cat_sched row whose 'e' starts with key, else append"""
    cs = r.get("cat_sched") or []
    for i, e in enumerate(cs):
        if e.get("e", "").startswith(key): cs[i] = row; break
    else: cs.append(row)
    r["cat_sched"] = cs

def cat_done(r, key, out, dd, src):
    for e in r.get("cat_sched") or []:
        if e.get("e", "").startswith(key): e.update({"st": "done", "out": out, "dd": dd, "src": src}); e.pop("note", None); e.pop("k", None)

def cat_drop(r, key):
    r["cat_sched"] = [e for e in r.get("cat_sched") or [] if not e.get("e", "").startswith(key)]

def prog_upsert(r, key, prog):
    ps = r.get("programs") or []
    for i, x in enumerate(ps):
        if str(x.get("name", "")).startswith(key): ps[i] = prog; break
    else: ps.append(prog)
    r["programs"] = ps

def set_shares(r, m):
    r.setdefault("inputs", {})["fd_shares_m"] = m; r["mc"] = r["price"] * m * 1e6

# ---------------- ANL
SRC_ANL_Q = "https://www.sec.gov/Archives/edgar/data/1944552/000121390026078874/ea029827801ex99-1.htm"
SRC_ANL_4035 = "https://www.sec.gov/Archives/edgar/data/1944552/000121390026097850/ea030480101ex99-1.htm"
SRC_DARAX = "https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-daraxonrasib-metastatic-pancreatic-adenocarcinoma"
r = IX["ANL"]
r["odds_ev"] = [{"f": "mechanism_validated", "why": "pan-RAS(ON) inhibition validated: daraxonrasib FDA-approved in metastatic PDAC (Aug 2026)", "src": SRC_DARAX}]
r.pop("pos_override_why", None)
prog_upsert(r, "AN4035", {"name": "AN4035 (CEACAM5-targeted pan-RAS(ON) inhibitor ADC) in RAS-addicted solid tumors, Ph1 (+cetuximab)",
    "kind": "pipeline", "peak": 600e6, "pos": 0.05, "y": 7, "stage": "Phase 1",
    "note": "first patient dosed Sep 2026 (Australia), US IND cleared; Lilly/Merck KGaA supply cetuximab",
    "odds_ev": [{"f": "mechanism_validated", "lr": 1.5, "why": "pan-RAS(ON) payload class validated by daraxonrasib approval; ADC delivery untested", "src": SRC_DARAX},
                {"f": "novel_modality", "lr": 0.85, "why": "first pan-RAS(ON) inhibitor-payload ADC in the clinic", "src": SRC_ANL_4035}]})
r["inputs_reviewed"] = R

# ---------------- BHVN
SRC_BH_Q3 = "https://www.sec.gov/Archives/edgar/data/1935979/000193597926000093/a2026q3bhvnearningsprex991.htm"
r = IX["BHVN"]
r["modality"] = "Small molecule"   # company: "investigational small-molecule extracellular IgG degrader" (Q3 2026 release)
cat_done(r, "BHV-1300 Graves' Ph3 start", "Ph3 initiated June 2026; >50 US/Canada sites enrolling", "2026-06-30", SRC_BH_Q3)
cat_upsert(r, "Opakalim RISE 3 topline", {"t": "2H26", "e": "Opakalim RISE 3 topline (SK-licensed; Biohaven royalty + $150M milestones)",
    "s": "2026-07-01", "d": "2026-12-31", "lab": "2H26", "p": 2, "st": "up", "note": "guided 2H26 (Q3 release); no readout as of Dec 18"})
r["catalyst"] = "Troriluzole SCA PDUFA 1Q27 (AdCom planned); BHV-1400 IgAN Ph3 start (guided 4Q26); BHV-1300 Graves' Ph3 enrolling"
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "BHV-1300 Graves' evidence is an open-label Ph1b (TRAb lowering, T3/T4 normalization)", "src": SRC_BH_Q3},
    {"f": "novel_modality", "lr": 0.85, "why": "first extracellular (MoDE, ASGPR-shuttling) IgG degrader in a pivotal trial", "src": SRC_BH_Q3}]
for x in r.get("programs") or []:
    if x["name"].startswith("BHV-1400"):
        x["odds_ev"] = [{"f": "novel_modality", "lr": 0.85, "why": "first TRAP Gd-IgA1 degrader; Ph1b only, pivotal Ph3 to start", "src": SRC_BH_Q3}]
    if x["name"].startswith("Troriluzole"):
        x["stage"] = "Filed"
        x["odds_ev"] = [
            {"f": "single_arm_only", "lr": 0.6, "why": "efficacy case rests on comparisons with an external natural-history control", "src": SRC_BH_Q3},
            {"f": "prior_failure_same_drug", "why": "Nov 4 2025 CRL on the same NDA; resubmission adds supportive analyses only", "src": SRC_BH_Q3}]
        x["pos"] = 0.35
        x["pos_override_why"] = "second cycle after a CRL on the same external-control evidence with an AdCom; filed base assumes a first-cycle NDA"
r["inputs_reviewed"] = R

# ---------------- CORT
SRC_CO_Q3 = "https://www.sec.gov/Archives/edgar/data/1088856/000162828026069494/cort110326ex991pressrelease.htm"
r = IX["CORT"]
r["pos_comm"] = 0.75
r["pos_comm_why"] = "Lifyorli $91.4M in Q3 (+92% q/q, ~$365M run-rate, 2,300 patients since Apr 1 launch) vs $1.2B peak; EU approval pending"
r["val_note"] = ("The lead is Lifyorli (relacorilant, approved in platinum-resistant ovarian cancer), valued at its own peak. "
                 "Korlym + authorized generic ($249.1M in Q3; total 2026 revenue guide $1.1-1.2B) and relacorilant in Cushing's are separate.")
for x in r.get("programs") or []:
    if x["name"].startswith("Korlym"):
        x["name"] = "Korlym + authorized generic (hypercortisolism; $249.1M in Q3 2026, ~$1.0B run-rate; generic pressure)"
        x["peak"] = 1.0e9
    if x["name"].startswith("relacorilant in Cushing"):
        x["stage"] = "Filed"
        x["odds_ev"] = [{"f": "mechanism_validated", "why": "GR antagonism approved in Cushing's (Korlym/mifepristone)", "src": SRC_CO_Q3}]
        x["pos"] = 0.8
        x["pos_override_why"] = "resubmission after a CRL on the original NDA; filed base assumes first cycle; PDUFA extension for labeling unverified"
r["inputs_reviewed"] = R

# ---------------- ELVN
SRC_EL_Q3 = "https://www.sec.gov/Archives/edgar/data/1672619/000119312526449819/elvn-ex99_1.htm"
SRC_EL_JUN = "https://www.sec.gov/Archives/edgar/data/1672619/000119312526266731/d202685dex991.htm"
r = IX["ELVN"]
r["drug"] = "Relcobatinib (ELVN-001) — oral active-site BCR-ABL inhibitor"
r["peak_sales"] = 1.9e9
r["peak_basis"] = "2L+ CML ~31K US+EU+JP (pool 24K US+EU5) x ~35% x ~$170K blended; Scemblix comparator"
r["yrs_appr"] = 4
r["odds_stage_override"] = "p3"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 2.0, "why": "BCR-ABL TKIs approved across lines; MMR is the accepted approval endpoint", "src": SRC_EL_Q3},
    {"f": "regulator_agreed", "why": "FDA aligned on final ENABLE-2 design (MMR wk24 for AA, wk96 for full)", "src": SRC_EL_Q3},
    {"f": "single_arm_only", "lr": 0.9, "why": "ENABLE Ph1 is single-arm (61% MMR at 80 mg; 161 enrolled)", "src": SRC_EL_JUN}]
r.pop("pos_override_why", None)
r["call_reason"] = ("ENABLE-2 Ph3 (n~450 vs 2G TKIs, MMR at week 24 primary) starts before YE26 after 61% MMR at 80 mg in ENABLE "
                    "(161 enrolled); Scemblix and generic TKIs compete.")
r["val_note"] = "Peak $1.9B (2L+ CML pool, ~35% share); odds from the framework with the Ph1 serving as Ph2 and an FDA-aligned Ph3."
r["inputs_reviewed"] = R

# ---------------- HELP
SRC_HE_TOP = "https://www.sec.gov/Archives/edgar/data/1833141/000095010326017524/dp256929_ex9901.htm"
SRC_HE_OFF = "https://www.sec.gov/Archives/edgar/data/1833141/000095010326018633/dp257902_ex9901.htm"
SRC_HE_SUP = "https://www.sec.gov/Archives/edgar/data/1833141/000095010326018736/dp258073_suppl.htm"
r = IX["HELP"]
r["cash"] = 262.3e6
r["cash_note"] = "Sep 30 $171.1M + Dec 3 offering ~$116.2M net (15.625M sh at $8) − ~$25M est. Oct-Nov burn"
set_shares(r, 95.497)
r["inputs"]["events"] = "Dec 3 2026: $125M offering closed (15.625M sh at $8); 95.497M shares after (prospectus supplement)."
cat_done(r, "HLP003 (deuterated psilocybin) APPROACH", "Positive: MADRS −7.6 vs placebo wk6 (p<0.0001), remission 50.9% vs 18.2%", "2026-11-16", SRC_HE_TOP)
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("EMBRACE second pivotal"): e["t"] = "4Q27"
r["net_price"] = 10000
r["peak_basis"] = "~100K courses/yr (clinic-capacity-limited, Spravato-like) x ~$10K drug net = $1.0B"
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 4, "why": "APPROACH (n=222) MADRS −7.6 vs placebo, p<0.0001; unblinding likely inflates; EMBRACE must replicate", "src": SRC_HE_TOP},
    {"f": "safety_signal", "lr": 0.85, "why": "three treatment-related serious AEs on HLP003 in APPROACH", "src": SRC_HE_TOP}]
r.pop("pos_override_why", None)
r["inputs_reviewed"] = R
th = TH["theses"].get("HELP")
if th:
    for n in th.get("ceo_notes") or []:
        if n.get("cat") == "money":
            n["t"] = "Raised $125M at $8 on Dec 2 after APPROACH; cash now funds EMBRACE (4Q27). Keep the next raise for after EMBRACE."

# ---------------- KMDA
SRC_KM_Q3 = "https://www.sec.gov/Archives/edgar/data/1567529/000121390026117189/ea031017901ex99-2.htm"
r = IX["KMDA"]
r["pos"] = 1.0
r["pos_comm"] = 0.85
r["pos_comm_why"] = "Marketed portfolio: 2026 revenue guide raised to $205-208M; double-digit 2027 growth guided; $350M needs ~11%/yr to 2031"
r["peak_basis"] = "2026 revenue guide $205-208M growing ~11%/yr (double-digit 2027 guide) to ~$350M"
r["moa"] = "Plasma-derived hyperimmune immunoglobulins (rabies, CMV, VZV, HBV, anti-D) and AAT; Israeli distribution incl. biosimilars"
r["ta"] = "Infectious"
r["inputs_reviewed"] = R

# ---------------- MENS
SRC_MN_H1 = "https://www.sec.gov/Archives/edgar/data/1954488/000121390026130503/ea031550801ex99-1.htm"
SRC_MN_MDA = "https://www.sec.gov/Archives/edgar/data/1954488/000121390026130503/ea031550801ex99-2.htm"
r = IX["MENS"]
r["cash"] = 0.332e6
r["debt"] = 28.1e6
r["debt_note"] = "Jun 30 2026: bank + related/third-party loans $6.05M + $22.0M accrued guarantee obligation (Taizhou share buyback)"
r.setdefault("inputs", {}).update({"bs_date": "2026-06-30", "date": R, "conf": "high", "src": SRC_MN_H1})
set_shares(r, 76.028)
r["peak_basis"] = "~40K patients x $1.5K net = $60M (generic-dominated BPH; botanical)"
cat_drop(r, "2029 MCS-2 API comparability")
cat_drop(r, "MCS-2 API comparability / strategy (post US Ph3 failure")
r["catalyst"] = "New Ph1 PK and Ph3 with API-2 before any NDA resubmission (timeline unclear per company)"
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "why": "US pivotal Ph3 missed its ITT primary endpoint; NDA withdrawn", "src": SRC_MN_MDA},
    {"f": "cmc_risk", "lr": 0.7, "why": "switch to API-2 needs new PK and Ph3; FDA cited CMC and other deficiencies", "src": SRC_MN_MDA},
    {"f": "financing_risk", "lr": 0.7, "why": "$0.3M cash at Jun 30 2026 against $28M of liabilities", "src": SRC_MN_H1}]
r.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# ---------------- OCGN
SRC_OC_Q3 = "https://www.sec.gov/Archives/edgar/data/1372299/000110465926122401/tm2628896d1_ex99-1.htm"
SRC_OC_10Q = "https://www.sec.gov/Archives/edgar/data/1372299/000162828026069835/ocgn-20260930.htm"
r = IX["OCGN"]
r["debt_note"] = "$130M 6.75% convertible senior notes due 2034 (May 2026) + $1.8M other; Avenue loan repaid"
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "OCU400 efficacy so far from a small Ph1/2 without randomized control", "src": SRC_OC_Q3},
    {"f": "novel_modality", "lr": 0.85, "why": "gene-agnostic modifier (NR2E3) gene therapy; no approved precedent", "src": SRC_OC_Q3},
    {"f": "financing_risk", "lr": 0.9, "why": "10-Q going-concern doubt; Nasdaq bid-price deficiency (Nov 2026)", "src": SRC_OC_10Q}]
r.pop("pos_override_why", None)
cat_drop(r, "OCU400 liMeliGhT Ph3 topline (retinitis pigmentosa)")
prog_upsert(r, "OCU410ST", {"name": "OCU410ST in Stargardt disease (Ph2/3 GARDian3, n=63; topline 2Q27, BLA to follow)",
    "kind": "pipeline", "peak": 400e6, "pos": 0.3, "y": 2, "stage": "Phase 2/3", "pool_key": "stargardt", "prevalence": 30000,
    "note": "one-time subretinal; ~1.3K/yr x $300K", "odds_ev": [
        {"f": "novel_modality", "lr": 0.85, "why": "modifier (RORA) gene therapy; no approved precedent", "src": SRC_OC_Q3}]})
prog_upsert(r, "OCU410 in geographic", {"name": "OCU410 in geographic atrophy (Ph3 ArMaDa3, n=240, first patient dosed 2H26)",
    "kind": "pipeline", "peak": 800e6, "pos": 0.3, "y": 5, "stage": "Phase 3", "pool_key": "ga", "prevalence": 1500000,
    "note": "one-time subretinal vs monthly/bimonthly complement injections; ~4K/yr x $200K", "odds_ev": [
        {"f": "novel_modality", "lr": 0.85, "why": "one-time modifier gene therapy in GA; no approved precedent", "src": SRC_OC_Q3}]})
r["inputs_reviewed"] = R

# ---------------- PVLA
SRC_PV_Q3 = "https://www.sec.gov/Archives/edgar/data/1583648/000119312526448594/pvla-ex99_1.htm"
SRC_PV_VM = "https://www.sec.gov/Archives/edgar/data/1583648/000119312526496727/pvla-ex99_1.htm"
r = IX["PVLA"]
r["ta"] = "Derm"   # rare skin disease / vascular anomaly topical (company), not cardiovascular
r["call_reason"] = ("NDA accepted with Priority Review, PDUFA Feb 28 2027; would be the first therapy for >30K diagnosed US patients "
                    "with microcystic LMs; cutaneous VM Ph3 (VIRTA) dosing since Dec 15.")
cat_done(r, "QTORIN rolling NDA completion", "NDA accepted, Priority Review, PDUFA Feb 28 2027", "2026-11-05", SRC_PV_Q3)
# lead: Filed with no recorded evidence beyond the filing -> framework base rate (no odds_ev on purpose)
import sys; sys.path.insert(0, str(root / "scripts")); from odds_framework import compute
_c = compute(r.get("stage"), r["ta"], r.get("modality"), r.get("drug"), r.get("prevalence"))
r["pos"] = _c["pos_base"]; r["pos_base"] = _c["pos_base"]
progs = [x for x in r.get("programs") or [] if not x["name"].startswith(("QTORIN rapamycin in cutaneous venous", "QTORIN rapamycin in clinically significant angiokeratomas"))]
progs += [
    {"name": "QTORIN rapamycin in cutaneous venous malformations (Ph3 VIRTA, single-arm n~40; sNDA 505(b)(2))",
     "kind": "pipeline", "peak": 800e6, "pos": 0.4, "y": 3, "stage": "Phase 3", "prevalence": 75000,
     "note": ">75K diagnosed US; TOIVA Ph2 73% improved on cVM-IGA", "odds_ev": [
        {"f": "same_molecule_ph3_elsewhere", "lr": 1.6, "why": "same gel positive Ph3 (SELVA) in microcystic LM, a related vascular malformation", "src": SRC_PV_Q3},
        {"f": "single_arm_only", "why": "VIRTA and TOIVA are single-arm, clinician-rated IGA", "src": SRC_PV_VM}]},
    {"name": "QTORIN rapamycin in clinically significant angiokeratomas (Ph2 LOTU; topline 2H27)",
     "kind": "pipeline", "peak": 300e6, "pos": 0.2, "y": 5, "stage": "Phase 2", "prevalence": 50000,
     "note": ">50K diagnosed US; Fast Track", "odds_ev": [
        {"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "same gel positive Ph3 (SELVA) in microcystic LM", "src": SRC_PV_Q3}]}]
r["programs"] = progs
r["inputs_reviewed"] = R

# ---------------- SMMT
SRC_SM_H3 = "https://www.sec.gov/Archives/edgar/data/1599298/000159929826000097/a2026_prx1130xharmoni-3s.htm"
SRC_SM_CRL = "https://www.sec.gov/Archives/edgar/data/1599298/000159929826000092/ivonescimabcrlscenariopr.htm"
SRC_SM_Q3 = "https://www.sec.gov/Archives/edgar/data/1599298/000159929826000088/a2026_prx1105xq32026earn.htm"
r = IX["SMMT"]
r["indication"] = ("1L metastatic squamous NSCLC (HARMONi-3 squamous cohort: PFS HR 0.70 vs pembrolizumab+chemo); "
                   "non-squamous, EGFRm post-TKI (CRL) and non-lung Ph3s valued separately")
r["pool_key_fixed"] = "nsclc"
r["prevalence"] = 45000
r["net_price"] = 150000
r["peak_sales"] = 2.0e9
r["peak_basis"] = "1L sq NSCLC ~45K/yr US+EU5 (~25% of pool) x 35% x ~9 mo x $150K/yr + JP/RoW"
r["catalyst"] = "HARMONi-3 squamous OS interim (1H27) and non-squamous PFS analysis (1H27); regulatory talks on a squamous filing"
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 3, "why": "HARMONi-3 sq (n=603) PFS HR 0.70, consistent Asia/West; OS only a favorable interim trend", "src": SRC_SM_H3},
    {"f": "same_molecule_ph3_elsewhere", "lr": 1.6, "why": "Akeso China-only Ph3s (HARMONi-2/-6/-A) showed significant PFS and OS benefit", "src": SRC_SM_H3},
    {"f": "surrogate_risk", "lr": 0.6, "why": "FDA's Nov 2026 CRL: PFS without significant OS does not support approval", "src": SRC_SM_CRL}]
r.pop("pos_override_why", None)
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("Post-CRL path"): e.pop("k", None)
cat_upsert(r, "HARMONi-3 squamous topline", {"t": "Nov 30 2026", "e": "HARMONi-3 squamous topline (1L NSCLC vs pembrolizumab+chemo)",
    "s": "2026-11-30", "d": "2026-11-30", "lab": "Nov 30", "p": 5, "st": "done", "dd": "2026-11-30",
    "out": "Positive: PFS HR 0.70, mPFS +4.0 mo; OS interim favorable trend", "src": SRC_SM_H3})
cat_upsert(r, "HARMONi-3 squamous OS interim", {"t": "1H27", "e": "HARMONi-3 squamous OS interim analysis (decides FDA path)", "k": 1,
    "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 4, "st": "up", "src": SRC_SM_Q3})
cat_upsert(r, "HARMONi-3 non-squamous PFS", {"t": "1H27", "e": "HARMONi-3 non-squamous PFS analysis (~1,000 pts)",
    "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 4, "st": "up", "src": SRC_SM_Q3})
prog_upsert(r, "Ivonescimab 1L non-squamous", {"name": "Ivonescimab 1L non-squamous NSCLC (HARMONi-3 nsq cohort; HARMONi-7 PD-L1-high)",
    "kind": "pipeline", "peak": 3.0e9, "pos": 0.45, "y": 2, "stage": "Phase 3", "prevalence": 110000,
    "note": "~110K/yr US+EU5 x 25% x ~9 mo x $150K", "odds_ev": [
        {"f": "same_molecule_ph3_elsewhere", "why": "HARMONi-3 squamous cohort positive; China Ph3s with OS benefit", "src": SRC_SM_H3},
        {"f": "surrogate_risk", "lr": 0.6, "why": "FDA requires significant OS (Nov 2026 CRL)", "src": SRC_SM_CRL}]})
prog_upsert(r, "Ivonescimab EGFRm post-TKI", {"name": "Ivonescimab EGFRm post-TKI NSCLC (HARMONi; CRL Nov 2026, OS not significant)",
    "kind": "pipeline", "peak": 400e6, "pos": 0.25, "y": 3, "stage": "Phase 3", "prevalence": 15000,
    "note": "path needs OS; post-hoc OS HR 0.76", "odds_ev": [
        {"f": "prior_failure_same_drug", "why": "BLA got a CRL: OS improvement not statistically significant", "src": SRC_SM_CRL}]})
prog_upsert(r, "Ivonescimab non-lung", {"name": "Ivonescimab non-lung Ph3s (CRC HARMONi-GI3, bladder GU1, HNSCC, BTC, TNBC with AZ/Daiichi)",
    "kind": "pipeline", "peak": 2.0e9, "pos": 0.3, "y": 5, "stage": "Phase 3",
    "note": "judged bundle", "odds_ev": [
        {"f": "same_molecule_ph3_elsewhere", "lr": 1.5, "why": "six positive Ph3s incl. BTC (HARMONi-GI1, China) with OS benefit", "src": SRC_SM_H3}]})
r["call_reason"] = ("HARMONi-3 squamous beat pembrolizumab+chemo on PFS (HR 0.70, Nov 30), but the Nov 14 CRL shows the FDA wants "
                    "significant OS, so the 1H27 OS interim and non-squamous PFS decide it; ~$2.6B cash with AstraZeneca's $2.0B.")
r["inputs_reviewed"] = R
th = TH["theses"].get("SMMT")
if th:
    th["th_view"] = r["call_reason"]
    th["th_cat"] = ("HARMONi-3 squamous OS interim and non-squamous PFS (both 1H 2027). We would cut if squamous OS misses "
                    "significance, since the FDA rejected PFS-only data in November.")

# ---------------- VANI
SRC_VA_PP = "https://www.sec.gov/Archives/edgar/data/1266806/000175392626002153/ex991_2.htm"
SRC_VA_FAQ = "https://www.sec.gov/Archives/edgar/data/1266806/000175392626002226/ex991_1.htm"
r = IX["VANI"]
r["cash"] = 16.2e6
r["cash_note"] = "Sep 30 $14.6M + $5.1M insider placement (Nov 23) − ~$3.5M est. Oct-Nov burn; runway into 3Q27 (company)"
set_shares(r, 95.35)
r["inputs"]["events"] = "Nov 23 2026: 5,049,506 shares at $1.01 to directors (Reg D). Cortigent-ClearOne merger pending."
r["peak_basis"] = "6-month semaglutide implant: ~150K obese/T2D patients x ~$10K/yr net = $1.5B"
cat_done(r, "SLIM-1 topline", "Weight −0.79% vs −0.82% Wegovy at 4 wks (n=10/arm); no treatment-related AEs on implant", "2026-11-12", SRC_VA_FAQ)
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 2.0, "why": "semaglutide approved for obesity; the risk is the delivery implant", "src": SRC_VA_FAQ},
    {"f": "novel_modality", "lr": 0.75, "why": "first 6-month GLP-1 implant; sustained release not yet shown in humans", "src": SRC_VA_FAQ},
    {"f": "financing_risk", "lr": 0.8, "why": "cash runs into 3Q27 only, before Ph2 data", "src": SRC_VA_PP}]
r.pop("pos_override_why", None)
r["inputs_reviewed"] = R
th = TH["theses"].get("VANI")
if th:
    th["th_cat"] = "Start of the NPM-139 Ph2 weight-maintenance trial (2027) and Novo Nordisk's evaluation. We would cover if Novo takes a license."

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-o21 review applied: ANL BHVN CORT ELVN HELP KMDA MENS OCGN PVLA SMMT VANI")
