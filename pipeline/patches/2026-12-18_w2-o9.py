"""Dec 18 2026, wave 2 group o9: full review of ADAG ATHE CGEM DBVT FHTX INCY LGVN NAMS PEPG RTSN TNGX WWB.
Own view first from SEC filings (Q3 2026 8-K/6-K exhibits, 10-Q/20-F/424B4), then reconciled with our inputs. Idempotent.
Main fixes: four share counts (ATHE ADS ratio 12, DBVT pre-funded warrants, LGVN 1-for-10 split, ADAG ADS ratio + Sanofi
preferred), two cash figures (WWB IPO, RTSN IPO greenshoe), stale default programs zeroed, odds evidence on every lead.
Also writes partner terms for WWB and RTSN (royalties paid out) into data/partners.json (only these two keys)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
pp = root / "data/partners.json"; PA = json.load(open(pp))
REV = "2026-12-18"

SRC = {
 "ADAG_H1": "https://www.sec.gov/Archives/edgar/data/1818838/000110465926094468/adag-20260812xex99d1.htm",
 "ADAG_ENR": "https://www.sec.gov/Archives/edgar/data/1818838/000110465926124143/tm2629316d1_ex99-1.htm",
 "ADAG_F3": "https://www.sec.gov/Archives/edgar/data/1818838/000110465926139158/tm2631557-1_f3.htm",
 "ATHE_20F": "https://www.sec.gov/Archives/edgar/data/1131343/000143774926029135/athe20260630_20f.htm",
 "ATHE_4C": "https://www.sec.gov/Archives/edgar/data/1131343/000143774926034060/ex_1034667.htm",
 "ATHE_MDS": "https://www.sec.gov/Archives/edgar/data/1131343/000143774926031946/ex_1022075.htm",
 "CGEM_Q3": "https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm",
 "CGEM_049": "https://www.sec.gov/Archives/edgar/data/1789972/000119312526495209/cgem-ex99_1.htm",
 "DBVT_10Q": "https://www.sec.gov/Archives/edgar/data/1613780/000162828026067930/dbvt-20260930.htm",
 "DBVT_Q3": "https://www.sec.gov/Archives/edgar/data/1613780/000119312526436411/d137106dex991.htm",
 "DBVT_ACC": "https://www.sec.gov/Archives/edgar/data/1613780/000119312526480744/d149498dex991.htm",
 "FHTX_OCT": "https://www.sec.gov/Archives/edgar/data/1822462/000162828026064102/exhibit991foghornpressrele.htm",
 "FHTX_10Q": "https://www.sec.gov/Archives/edgar/data/1822462/000162828026071873/fhtx-20260930.htm",
 "FHTX_TERM": "https://www.sec.gov/Archives/edgar/data/1822462/000162828026079689/fhtx-20261214.htm",
 "INCY_Q3": "https://www.sec.gov/Archives/edgar/data/879169/000087916926000063/incy-q32026xexx991.htm",
 "INCY_PN": "https://www.fiercepharma.com/pharma/incyte-after-1st-povorcitinib-nod-europe-takes-ph-3-prurigo-nodularis-win-fda",
 "LGVN_10Q": "https://www.sec.gov/Archives/edgar/data/1721484/000119312526458450/lgvn-20260930.htm",
 "LGVN_Q3": "https://www.sec.gov/Archives/edgar/data/1721484/000121390026119052/ea031194401ex99-1.htm",
 "LGVN_REST": "https://www.sec.gov/Archives/edgar/data/1721484/000121390026123218/ea0313290-8k_longeveron.htm",
 "NAMS_Q3": "https://www.sec.gov/Archives/edgar/data/1936258/000119312526446219/nams-ex99_1.htm",
 "PEPG_Q3": "https://www.sec.gov/Archives/edgar/data/1835597/000119312526454469/pepg-ex99_1.htm",
 "PEPG_DECK": "https://www.sec.gov/Archives/edgar/data/1835597/000119312526470938/pepg-ex99_1.htm",
 "RTSN_10Q": "https://www.sec.gov/Archives/edgar/data/2002988/000110465926129357/rtsn-20260930x10q.htm",
 "RTSN_Q3": "https://www.sec.gov/Archives/edgar/data/2002988/000110465926129354/rtsn-ex99d1.htm",
 "TNGX_Q3": "https://www.sec.gov/Archives/edgar/data/1819133/000119312526452635/tngx-ex99_1.htm",
 "TNGX_ESMO": "https://www.sec.gov/Archives/edgar/data/1819133/000119312526429423/d151613dex991.htm",
 "WWB_424": "https://www.sec.gov/Archives/edgar/data/2145089/000119312526461203/d111653d424b4.htm",
 "WWB_6K": "https://www.sec.gov/Archives/edgar/data/2145089/000119312526463922/d166930d6k.htm",
}

def shares(t, fd_m, note, src, ads=None):
    r = R[t]; inp = r.setdefault("inputs", {})
    inp.update({"fd_shares_m": fd_m, "date": REV, "conf": "high", "events": note, "src": src})
    if ads: r["ads_ratio"] = ads
    r["mc"] = r["price"] * fd_m * 1e6
    if r.get("cash"): r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)

def progs(t, add, drop=()):
    r = R[t]; names = {x["name"] for x in add}
    P = [x for x in (r.get("programs") or []) if x.get("name") not in drop and x.get("name") not in names]
    r["programs"] = P + add

def cat(tk, match, **kw):
    for c in R[tk].get("cat_sched") or []:
        if c.get("e") == match:
            if kw.get("st") == "done": c.pop("note", None)
            c.update(kw)

def ev(f, why, src, lr=None):
    e = {"f": f, "why": why, "src": src}
    if lr is not None: e["lr"] = lr
    return e

# ---------------- ADAG
r = R["ADAG"]
r["debt"] = 5.7e6
r["debt_note"] = "RMB bank borrowings $5.7M at Jun 30 2026 (H1 2026 release)"
r["cash_note"] = "$127.9M at Jun 30 2026 (semiannual reporter); Nov 20 Sanofi preferred tranche (part of $25.0M over 2025-26) roughly offsets H2 burn"
shares("ADAG", 78.67, "83.93M ordinary (Jun 30) + 14.41M ordinary from Sanofi Series A preferred (F-3 Dec 18) = 98.34M ordinary / 1.25 per ADS",
       SRC["ADAG_F3"], ads=1.25)
r["odds_ev"] = [
    ev("single_arm_only", "Efficacy is single-arm Ph1b/2 (31% ORR at 20 mg/kg, n=26); the randomized Ph2 compares two doses, no control", SRC["ADAG_H1"]),
    ev("class_failure", "CTLA-4/PD-1 combos have mostly failed randomized MSS-CRC trials; no-liver-met selection softens it", SRC["ADAG_H1"], 0.6),
    ev("regulator_agreed", "FDA agreed Ph3: SOC control, OS primary, no monotherapy arm (Jul 2025, restated Nov 2026)", SRC["ADAG_ENR"]),
]
r["call_reason"] = ("Muzastotug + pembrolizumab: 31% ORR at 20 mg/kg in no-liver-met MSS CRC, single-arm; the 60-patient randomized "
    "dose trial reads out 1H27 and sets the Ph3 dose; cash ~$128M (Jun 30) vs a ~{cap} cap.")

# ---------------- ATHE
r = R["ATHE"]
shares("ATHE", 18.9, "~227M ordinary (218.5M at Aug 21 per 20-F + 8.4M option shortfall shares, Q1 FY27 4C) / 12 per ADS after the May 2026 50:1 consolidation",
       SRC["ATHE_20F"], ads=12)
r["cash_note"] = "A$41.3M at Sep 30 2026 (Appendix 4C), ~US$27M"
r["odds_ev"] = [
    ev("rct_ph2_positive", "Randomized Ph2 (n=77): 50 mg slowed UMSARS-I (-4.64, p=0.03) but imaging primary missed, 75 mg n.s.", SRC["ATHE_MDS"], 1.3),
    ev("regulator_agreed", "EOP2 minutes: one ~200-pt 12-month Ph3 (50 mg vs placebo, UMSARS-I primary) can support an NDA", SRC["ATHE_4C"]),
    ev("financing_risk", "Ph3 unfunded: A$41.3M cash; partnering/funding process under way", SRC["ATHE_4C"], 0.8),
]
r["val_note"] = "ATH434 Ph3 is designed and FDA-aligned but unfunded; odds include financing risk."
r["call_reason"] = ("ATH434 slowed MSA decline in a 77-patient Ph2 (secondary endpoint; imaging primary missed) and FDA agreed a single "
    "Ph3; the trial is unfunded with A$41.3M of cash, so a partner or raise comes first.")
R["ATHE"]["cat_sched"] = [c for c in r.get("cat_sched") or [] if c.get("e") != "ATH434 MSA Ph3 initiation"]

# ---------------- CGEM
r = R["CGEM"]
r["odds_ev"] = [
    ev("single_arm_only", "CLN-978 efficacy is open-label Ph1 (10/14 SLE hSLEDAI responders); multi-dose data not yet out (Dec 2026)", SRC["CGEM_Q3"]),
    ev("mechanism_validated", "B-cell depletion is approved in RA (rituximab) and lupus nephritis (obinutuzumab); TCE immune reset unproven", SRC["CGEM_Q3"], 1.5),
]
progs("CGEM", [
    {"name": "Zipalertinib (Taiho; 50/50 US profit share) 2L + 1L EGFR ex20ins NSCLC", "peak": 3.5e8, "pos": 0.93, "y": 1, "stage": "Filed",
     "kind": "pipeline", "pool_key": "nsclc_egfr", "ta": "Cancer lung", "modality": "Small molecule",
     "partner": {"terr": 1, "split": 0.5, "dev_share": 0.5, "milestones": 1.3e8, "books_sales": "Taiho",
                 "src": SRC["CGEM_Q3"], "why": "Cullinan: 50/50 US profit share, $30M (2L) + $100M (1L) on US approvals; ex-US Taiho"},
     "odds_ev": [ev("regulator_agreed", "2L NDA under review (PDUFA Feb 27 2027); 1L NDA under RTOR after REZILIENT3 met PFS", SRC["CGEM_Q3"])],
     "note": "US peak ~$350M (product); Cullinan's half of profit via partner terms; milestones on approval"},
    {"name": "CLN-049 (FLT3xCD3 TCE, R/R AML; potentially registrational Ph2)", "peak": 5.0e8, "pos": 0.11, "y": 4, "stage": "Phase 2",
     "kind": "pipeline", "ta": "Cancer blood myeloid",
     "odds_ev": [ev("single_arm_only", "Ph1: CR/CRh 26% (5/19) at 12 ug/kg; Ph2 is a single-arm expansion", SRC["CGEM_049"]),
                 ev("regulator_agreed", "Positive EOP1 (Jul 2026) aligned the registrational Ph2 design", SRC["CGEM_Q3"])],
     "note": "R/R AML ~10K US/yr + EU; ~1K pts x $500K course; menin and FLT3 drugs compete"},
    {"name": "CLN-619 (MICA/B; not in Q3 2026 portfolio)", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "not listed among Cullinan's programs in the Q3 2026 release; listed only to stop the default row"},
], drop=("Zipalertinib (Taiho; Cullinan 50% of US profit) 2L + 1L EGFR ex20ins NSCLC", "Zipalertinib US approval milestones (2L $30M, 1L $100M)"))
r["call_reason"] = ("CLN-978's lupus/RA signals are early and open-label (71% hSLEDAI response in 14 SLE patients; multi-dose data due "
    "Dec 2026); zipalertinib (50% US profit, $130M approval milestones) has a Feb 27 2027 PDUFA; cash {cash}.")
TH["theses"]["CGEM"]["th_view"] = r["call_reason"]
cat("CGEM", "Zipalertinib 1L combo NDA completion (EGFR ex20ins NSCLC)", note="initiated Oct 2026 under RTOR; completion guided Nov 2026, not confirmed in filings as of Dec 18")

# ---------------- DBVT
r = R["DBVT"]
shares("DBVT", 91.41, "314.39M ordinary (10-Q cover Oct 26) + 142.65M pre-funded warrant shares (10-Q) = 457.0M ordinary / 5 per ADS",
       SRC["DBVT_10Q"], ads=5)
r["odds_ev"] = [
    ev("cmc_risk", "FDA Warning Letter (Apr 2026) to CMO Fareva; PAI scheduled after remediation", SRC["DBVT_Q3"], 0.7),
    ev("prior_failure_same_drug", "Viaskin Peanut got a CRL in 2020 (patch adhesion); VITESSE was designed to address it", SRC["DBVT_ACC"], 0.7),
    ev("financing_risk", "$165.7M cash, Q3 net loss $64.5M; funded into 3Q27, before the Sep 29 2027 PDUFA", SRC["DBVT_10Q"], 0.9),
]
r["pos_override_why"] = ("Allergy filed-stage base (100%) rests on very few BLAs and the cap leaves the CMO warning letter and 2020 CRL "
    "unpriced; ~78% first-cycle odds kept")
r["call_reason"] = ("VITESSE cleared the bar (46.6% vs 14.8%); the BLA is on standard review (PDUFA Sep 29 2027) with the CMO under an FDA "
    "warning letter, and cash lasts only into 3Q27; counting pre-funded warrants the cap is ~{cap}.")

# ---------------- FHTX
r = R["FHTX"]
progs("FHTX", [{"name": "FHD-286 (BRG1/BRM; discontinued)", "peak": 0, "pos": 0, "kind": "pipeline",
                "note": "independent development discontinued (10-Q Q3 2026); listed only to stop the default row"}])
r["call_reason"] = ("Near cash ($156M, runway into 2H29): FHD-909 was stopped in Oct 2026 and Lilly terminated the collaboration "
    "(effective Feb 12 2027); the EP300 degrader is preclinical (IND 2027).")
r["val_note"] = "Lead is preclinical: base-rate odds (3%), no clinical evidence to record."

# ---------------- INCY
r = R["INCY"]
r["odds_ev"] = [ev("regulator_agreed", "EC approved povorcitinib (Povofortay) for HS in Nov 2026 on the STOP-HS data; US decision 1Q27", SRC["INCY_PN"], 1.6)]
progs("INCY", [
    {"name": "Ruxolitinib XR (Jakafi XR, approved; in Jakafi sales)", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "Jakafi XR is marketed (Q3 2026 sales line 'Jakafi/Jakafi XR'); listed only to stop the default row"},
    {"name": "INCA033989 (mutCALR mAb; Ph3 ET, MF Ph3 starting)", "peak": 2.0e9, "pos": 0.5, "y": 3, "stage": "Phase 3", "kind": "pipeline",
     "ta": "Cancer blood myeloid", "modality": "Antibody & protein",
     "odds_ev": [ev("biomarker_selected", "CALR-mutant ET/MF only", SRC["INCY_Q3"]),
                 ev("single_arm_only", "Efficacy so far from the Ph1 only", SRC["INCY_Q3"])],
     "note": "CALR-mut ~25-35% of ET/MF; 2L ET + MF US/EU"},
    {"name": "INCB161734 (KRAS G12D; Ph3 1L PDAC, Ph3 CRC 2027)", "peak": 1.0e9, "pos": 0.5, "y": 3, "stage": "Phase 3", "kind": "pipeline",
     "ta": "Cancer GI", "modality": "Small molecule",
     "odds_ev": [ev("biomarker_selected", "KRAS G12D-mutant PDAC/CRC", SRC["INCY_Q3"]),
                 ev("single_arm_only", "Ph1 data only (high ORR with chemo, ESMO 2026)", SRC["INCY_Q3"]),
                 ev("mechanism_validated", "RAS inhibition approved in PDAC (daraxonrasib)", SRC["TNGX_ESMO"], 1.5)],
     "note": "G12D ~40% of PDAC; daraxonrasib already approved, so share-limited"},
    {"name": "INCA33890 (TGFbR2xPD-1; Ph3 1L MSS CRC, topline 2029)", "peak": 2.0e9, "pos": 0.24, "y": 4, "stage": "Phase 3", "kind": "pipeline",
     "ta": "Cancer GI", "modality": "Bispecific & multispecific",
     "odds_ev": [ev("single_arm_only", "Ph1 1L MSS CRC data with chemo+bev, uncontrolled", SRC["INCY_Q3"]),
                 ev("class_failure", "IO add-ons have mostly failed randomized MSS-CRC trials", SRC["INCY_Q3"])],
     "note": "1L MSS mCRC is a large market; class risk high"},
    {"name": "Latarcibart (VWD prophylaxis; Ph3 VIVID-6, topline early 2029)", "peak": 8.0e8, "pos": 0.78, "y": 4, "stage": "Phase 3",
     "kind": "pipeline", "ta": "Blood", "modality": "Antibody & protein",
     "note": "acquired with Vega ($1.25B upfront, Jul 2026); framework base (Ph3 hematology 72% x mab x rare = 78%), no efficacy data in our sources"},
    {"name": "Monjuvi 1L DLBCL (filed; US approval expected 1Q27)", "peak": 4.0e8, "pos": 0.94, "y": 1, "stage": "Filed", "kind": "pipeline",
     "ta": "Cancer heme lymphoma", "modality": "Antibody & protein",
     "note": "incremental to Monjuvi; framework base (filed oncology 92% x mab = 94%), frontMIND not in our sources"},
])
cat("INCY", "Povorcitinib EU HS decision and PN Ph3 (STOP-PN1/2) Q4 2026; asthma Ph2 by YE", st="done", dd="2026-12-03",
    out="EC approved povorcitinib for HS (Nov 2026); STOP-PN1/2 both met primary endpoints (Dec 3); asthma Ph2 not reported as of Dec 18",
    src=SRC["INCY_PN"])
cat("INCY", "Povorcitinib HS approval (US/EU) — first oral for HS", st="done", dd="2026-11-30", out="EU approved (Nov 2026); US decision 1Q27", src=SRC["INCY_PN"])
r["call_reason"] = ("Povorcitinib is EU-approved in HS (Nov 2026), US decision 1Q27, and won both PN Ph3s (Dec 3); the base is "
    "Jakafi $827M + Opzelura $255M a quarter, with mutCALR, KRAS G12D and TGFbR2xPD-1 in Ph3.")

# ---------------- LGVN
r = R["LGVN"]
shares("LGVN", 5.53, "3.373M Class A+B (10-Q cover Nov 10, after the Aug 26 1-for-10 split) + 2.156M as-converted Series A preferred ($5.20)",
       SRC["LGVN_10Q"])
r["odds_ev"] = [
    ev("prior_failure_same_drug", "ELPIS II Ph2b missed its RVEF primary (p=0.83); MACE secondary 1 vs 8 (p=0.043)", SRC["LGVN_Q3"]),
    ev("financing_risk", "$7.2M cash, runway into 1Q27; strategic review, CEO out and restructuring (Nov 2026)", SRC["LGVN_REST"], 0.7),
]
r["call_reason"] = ("ELPIS II missed its primary endpoint; an FDA meeting on next steps is requested but not held, the CEO left and "
    "cash is {cash} with runway into 1Q27 under a strategic review.")
TH["theses"]["LGVN"]["th_view"] = r["call_reason"]

# ---------------- NAMS
r = R["NAMS"]
r["odds_ev"] = [
    ev("pivotal_positive", "BROADWAY/BROOKLYN/TANDEM Ph3 met LDL-C endpoints; EC approved Sep 2026", SRC["NAMS_Q3"]),
    ev("class_failure", "Earlier CETP inhibitors failed CVOTs (torcetrapib harm, dalcetrapib/evacetrapib futility)", SRC["NAMS_Q3"]),
    ev("surrogate_risk", "US filing waits on PREVAIL MACE (interim 4Q26, result 1Q27), not LDL alone", SRC["NAMS_Q3"]),
]
cat("NAMS", "Obicetrapib (CETP) EU/UK/CH approval decisions", st="done", dd="2026-09-21",
    out="EC approved Ubeslo/Evlarco Sep 2026 (Menarini launches Germany YE26, UK 2027); UK/CH not reported", src=SRC["NAMS_Q3"])

# ---------------- PEPG
r = R["PEPG"]
r["odds_ev"] = [
    ev("rct_ph2_positive", "10 mg/kg cohort (6 drug vs 2 placebo): splicing 46.5% vs 6.8%, function trends; tiny n", SRC["PEPG_Q3"], 1.2),
    ev("safety_signal", "US partial clinical hold since Mar 2026 on mouse findings; no US patients dosed", SRC["PEPG_DECK"], 0.85),
]
progs("PEPG", [{"name": "EDO51 (DMD; not in Nov 2026 pipeline)", "peak": 0, "pos": 0, "kind": "pipeline",
                "note": "Q3 2026 release and Nov 2026 deck cover DM1 only; listed only to stop the default row"}])

# ---------------- RTSN
r = R["RTSN"]
r["cash"] = 54.3e6
r["cash_note"] = "Pro forma Sep 30 2026: $9.2M + $45.1M net IPO incl. full greenshoe (4,312,500 sh at $12)"
r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
r["peak_basis"] = "~280K uncontrolled-HTN patients x $1.5K net = $420M; low-teens royalty to Sanofi/Kadmon"
r["odds_ev"] = [
    ev("rct_ph2_positive", "Two small placebo-controlled crossover Ph2s (n=40) hit BP p<0.05; magnitudes undisclosed", SRC["RTSN_10Q"], 1.2),
    ev("class_failure", "First-generation PDE5 inhibitors failed to give meaningful BP reductions (company's own account)", SRC["RTSN_10Q"], 0.7),
]
PA["RTSN"] = {"program": "RTN-001", "books_sales": "Retension", "terr": 1, "split": 1, "roy_out": 0.12, "src": SRC["RTSN_10Q"], "date": "2026-11-18",
              "why": "Low-teens royalty on net sales (and on sublicense revenue) owed to Kadmon/Sanofi under the Redux sublicense."}

# ---------------- TNGX
r = R["TNGX"]
r["odds_stage_override"] = "p2"
r["odds_ev"] = [
    ev("single_arm_only", "Ph1/2 combo data are single-arm (ORR 82%, n=22, 2L/3L)", SRC["TNGX_ESMO"]),
    ev("biomarker_selected", "MTAP-deleted, RAS-mutant PDAC only", SRC["TNGX_ESMO"]),
    ev("regulator_agreed", "FDA interactions set the 1L Ph3 (vs chemo, ORR+PFS dual primary)", SRC["TNGX_ESMO"]),
    ev("mechanism_validated", "Combination backbone daraxonrasib is FDA-approved in PDAC; PRMT5 itself unproven", SRC["TNGX_ESMO"], 1.5),
]
progs("TNGX", [{"name": "TNG260 (CoREST; deprioritized Oct 2026)", "peak": 0, "pos": 0, "kind": "pipeline",
                "note": "Oct 2026 reprioritization to PRMT5 only; listed only to stop the default row"}])
cat("TNGX", "Vopimetostat Ph3 1L PDAC design", st="done", dd="2026-10-23", out="Ph3 1L MTAP-del PDAC vs chemo, ORR+PFS dual primary, start 1H27", src=SRC["TNGX_ESMO"])
cat("TNGX", "lung monotherapy data", s="2027-01-01", d="2027-01-31", lab="Jan '27", t="Jan '27", note="moved to January 2027 (Q3 release)")
cat("TNGX", "TNG456 (brain-penetrant PRMT5) Ph1/2 initial data — separate program", s="2027-01-01", d="2027-01-31", lab="Jan '27", t="Jan '27", note="moved to January 2027 (Q3 release)")
cat("TNGX", "Erasca partnership (vopimetostat + ERAS-0015 pan-RAS) Ph1/2 initiation", st="done", dd="2026-11-09", out="enrollment initiated Nov 2026", src=SRC["TNGX_Q3"])
r["call_reason"] = ("Vopimetostat + daraxonrasib ORR 82% (18/22) in 2L/3L MTAP-del PDAC, single-arm; the 1L Ph3 vs chemo starts 1H27 "
    "and must show vopimetostat adds to an already-approved RAS drug.")

# ---------------- WWB
r = R["WWB"]
r["cash"] = 409.8e6
r["cash_note"] = "$181.8M at Sep 30 2026 + ~$228.0M net from the Nov 16 IPO (11.84M sh incl. greenshoe) and $50M Sanofi placement"
shares("WWB", 60.99, "59.58M common after IPO with full greenshoe + 1.41M Sanofi pre-funded warrants (424B4, 6-K Nov 16)", SRC["WWB_6K"])
r["odds_ev"] = [
    ev("mechanism_validated", "TSLP blockade is approved in severe asthma (tezepelumab); WIN378 is a half-life-extended anti-TSLP", SRC["WWB_424"], 2.0),
    ev("rct_ph2_positive", "POLARIS-1 Ph2 interim (n=147): placebo-adj FEV1 up to +267 mL (p=0.033); Ph3 primary is exacerbations", SRC["WWB_424"], 1.5),
]
PA["WWB"] = {"program": "WIN378", "books_sales": "Windward Bio", "terr": 1, "split": 1, "roy_out": 0.09, "src": SRC["WWB_424"], "date": "2026-11-12",
             "why": "Kelun/HBM license (ex-Greater China): tiered low-single to low-double-digit royalties (~9%), up to $320M dev and $600M sales milestones (not modeled)."}
r["call_reason"] = ("WIN378 targets a validated pathway (TSLP) twice a year; Ph2 interim FEV1 +267 mL placebo-adjusted, week-24 primary "
    "1H27, Ph3 exacerbation topline 1H29; cash ~$410M after the IPO.")

for t in ("ADAG", "ATHE", "CGEM", "DBVT", "FHTX", "INCY", "LGVN", "NAMS", "PEPG", "RTSN", "TNGX", "WWB"):
    R[t]["inputs_reviewed"] = REV
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
json.dump(PA, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o9 review applied")
