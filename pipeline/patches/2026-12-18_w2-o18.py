"""Dec 18 2026 wave 2, group o18: full review of ANAB BBIO CNXU EIKN GYRE JBIO MBX NTRB PRQR SLDB URGN.
Each name rebuilt from its latest 10-Q / 8-K (Q3 2026 releases and post-quarter filings on EDGAR) before comparing
with our inputs; only sourced errors are changed. Idempotent. After applying, run scripts/odds_framework.py (sets pos from
the recorded evidence) and scripts/build_pipeline_programs.py (judged rows below replace the default rows they name).

- ANAB: debt $12.6M (leases only) -> $282.6M: the ~$270M remaining Sagard non-recourse royalty monetization (paid from
  Jemperli royalties until ~H2 2027; Q3 release) was missing although the full royalty is modeled. moa/lot/diff_detail
  described rosnilimab (spun out to First Tracks Apr 20 2026); the default pipeline rows valued rosnilimab, ANB033 and
  ANB101 (~$219M) that ANAB no longer owns -> suppressed. Imsidolimab (Vanda, 10% royalty) got a CMC-only CRL Dec 11:
  added as a royalty program. Launch odds 0.55 recorded with a reason; stale PDUFA text removed.
- BBIO: $933.9M Series A convertible preferred (Sixth Street/HCR, Jul 2026, 7%, senior to common) was not in debt.
  BBP-418 approved Nov 23 (Welgemda; PRV issued) -> approved program + PRV; encaleret ADH1 PDUFA May 8 2027 row added;
  encaleret chronic hypoparathyroidism Ph3 (RECLAIM-HP, topline early 2028) added as a program.
- CNXU: the planned 510(k) is for the CXU collagen scaffold in wound care first (10-Q/S-1: wound care, aesthetics later;
  a facial filler would need a PMA). Indication, pool (venous-leg-ulcer proxy) and peak reset; cash adds $6.5M raised
  Sep 4-Oct 15 (warrants $1.75M, units/special warrants $4.75M).
- EIKN: odds from evidence (single-arm, systemic TLR agonist class history); stale 2H26 rows closed; melanoma
  TeLuRide-006 interim 1H27 added.
- GYRE: default row valued ETUARY (already marketed) as a $1.2B Ph2/3 program -> judged label expansions; stale text.
- JBIO: odds from evidence (APRIL class approved); duplicate Ph3 row removed; text no longer says Short under a Watch call.
- MBX: odds from evidence; peak text made consistent (net price); MBX 4291 judged after Dec 9 12-week data; stale row.
- NTRB: revenue ($0.39M/q) missing; line-of-therapy text was wrong; odds from evidence.
- PRQR: QR-1123 (old eye program, not on the pipeline) default row suppressed; Dec 9 full AX-0810 Ph1 marked done.
- SLDB: odds from evidence; call text said zero safety events (10-Q: two treatment-related SAEs disclosed); 53 dosed.
- URGN: RTW prepaid forward obligation ($133.1M) missing from debt; call text quoted Q1; UGN-104 default $800M row was
  Jelmyto's successor (Jelmyto ~$90M/yr is already in sales) -> suppressed; launch odds recorded.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt)); T = TH["theses"]
R = "2026-12-18"
E = "https://www.sec.gov/Archives/edgar/data/"
SRC = {
    "ANAB_Q3": E + "1370053/000119312526458461/", "ANAB_CRL": E + "1370053/000119312526495615/anab-20261214.htm",
    "BBIO_Q3": E + "1743881/000174388126000033/", "BBIO_10Q": E + "1743881/000174388126000034/bbio-20260930.htm",
    "BBIO_APP": E + "1743881/000174388126000050/",
    "CNXU_10Q": E + "2066836/000106299326004935/form10q.htm", "CNXU_PP": E + "2066836/000106299326005431/form8k.htm",
    "CNXU_S1": E + "2066836/000106299326006205/forms1.htm",
    "EIKN_Q3": E + "1861123/000119312526456794/", "EIKN_ESMO": E + "1861123/000119312526430860/",
    "GYRE_Q3": E + "1124105/000119312526449985/", "GYRE_APP": E + "1124105/000114036126048350/",
    "JBIO_Q3": E + "1798749/000119312526459287/", "VERA_APP": E + "1831828/000119312526297211/vera-20260707.htm",
    "MBX_Q3": E + "1776111/000119312526453553/", "MBX_1Y": E + "1776111/000119312526268477/",
    "MBX_4291": E + "1776111/000119312526491549/", "MBX_RAISE": E + "1776111/000119312526494446/mbx-20261210.htm",
    "NTRB_10Q": E + "1676047/000121390026127694/ea0313821-10q_nutriband.htm",
    "PRQR_Q3": E + "1612940/000110465926125900/", "PRQR_P1": E + "1612940/000110465926135984/",
    "SLDB_10Q": E + "1707502/000119312526447178/sldb-20260930.htm",
    "URGN_Q3": E + "1668243/000143774926034769/", "URGN_10Q": E + "1668243/000143774926034780/urgn20260930_10q.htm",
}


def set_progs(r, drop_keys, add):
    """Replace programs whose name starts with any of drop_keys (case-insensitive), then append `add` (idempotent)."""
    keep = [x for x in (r.get("programs") or [])
            if not any(str(x.get("name", "")).lower().startswith(k.lower()) for k in drop_keys)]
    r["programs"] = keep + add


def sched(r, rows, drop=()):
    """Drop rows whose event text starts with any of `drop`, then upsert `rows` by event text."""
    cs = [e for e in (r.get("cat_sched") or []) if not any(str(e.get("e", "")).startswith(d) for d in drop)]
    for row in rows:
        for e in cs:
            if e.get("e") == row["e"]:
                e.clear(); e.update(row); break
        else:
            cs.append(row)
    r["cat_sched"] = cs


# ---------------- ANAB
r = IX["ANAB"]
r["debt"] = 282.6e6
r["debt_note"] = ("$12.6M leases + ~$270M remaining Sagard non-recourse royalty monetization (book $249.8M), repaid "
                  "from Jemperli royalties by ~H2 2027 (Q3 FY27 release Nov 12 2026)")
r["moa"] = "Royalties: dostarlimab (anti-PD-1 blocker, GSK Jemperli) and imsidolimab (anti-IL-36R, Vanda)"
r["moa_short"] = "Royalty on anti-PD-1 dostarlimab (Jemperli) + anti-IL-36R imsidolimab"
r["lot"] = "Jemperli: 1L dMMR/MSI-H and all-comer endometrial (with chemo); dMMR rectal (monotherapy)"
r["diff_detail"] = ("Royalty company: 8-25% tiered royalty on Jemperli (Q3 sales $365M, +20% y/y) and 10% on imsidolimab "
                    "(CMC CRL Dec 11). Pipeline (rosnilimab, ANB033, ANB101) left with First Tracks on Apr 20 2026.")
r["pos_comm"] = 0.55
r["pos_comm_why"] = ("Jemperli runs at ~$1.46B/yr (+20%) vs GSK's >$2.7B peak guide; needs rectal/colon (AZUR) growth; "
                     "Tesaro suit not in odds")
r["catalyst"] = "GSK/Tesaro litigation judgment (Q4 2026-Q1 2027); imsidolimab BLA resubmission after CMC CRL (Vanda)"
sched(r, [
    {"t": "", "e": "PDUFA: imsidolimab", "s": "2026-12-11", "d": "2026-12-11", "lab": "Dec '26", "p": 4, "st": "done",
     "out": "CRL Dec 11 (Vanda): two manufacturing issues at a third-party site, no clinical deficiencies; ANAB 10% royalty",
     "dd": "2026-12-11", "src": SRC["ANAB_CRL"]},
    {"t": "4Q26-1Q27", "e": "GSK/Tesaro litigation judgment Q4 2026-Q1 2027; Jemperli royalty growth", "k": 1,
     "s": "2026-10-01", "d": "2027-03-31", "lab": "4Q26-1Q27", "p": 4, "st": "up",
     "note": "post-trial hearing Oct 20 2026; Anaptys seeks reversion of Jemperli rights", "src": SRC["ANAB_Q3"]},
    {"t": "2027", "e": "Imsidolimab BLA resubmission (Vanda; CMC CRL)", "s": "2027-01-01", "d": "2027-12-31",
     "lab": "2027", "p": 2, "st": "up", "note": "timing not guided", "src": SRC["ANAB_CRL"]},
], drop=("Imsidolimab GPP PDUFA Dec 12 2026",))
set_progs(r, ["Rosnilimab", "ANB033", "ANB101", "Imsidolimab"], [
    {"name": "Rosnilimab", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "spun out to First Tracks Biotherapeutics Apr 20 2026; listed only to stop the default row"},
    {"name": "ANB033", "peak": 0, "pos": 0, "kind": "pipeline", "note": "First Tracks (spun out Apr 20 2026)"},
    {"name": "ANB101", "peak": 0, "pos": 0, "kind": "pipeline", "note": "First Tracks (spun out Apr 20 2026)"},
    {"name": "Imsidolimab royalty (Vanda; GPP; 10% of net sales)", "peak": 150e6, "pos": 0.88, "y": 1, "stage": "Filed",
     "ta": "Derm", "prevalence": 3000, "kind": "pipeline",
     "partner": {"terr": 0, "roy_tiers": [[0, 0.10]], "dev_share": 0, "books_sales": "Vanda"},
     "peak_basis": "GPP is ultra-rare (low thousands of US/EU patients); judged ~$150M product peak; ANAB gets 10%",
     "odds_ev": [{"f": "cmc_risk", "lr": 0.6, "why": "CRL Dec 11: third-party facility inspection + vial closure validation",
                  "src": SRC["ANAB_CRL"]}],
     "note": "milestones (up to $35M) go to First Tracks, not ANAB"},
])
r["call_reason"] = ("A pure Jemperli royalty: Q3 sales $365M (+20%), rectal cancer approved in October, GSK guides >$2.7B "
                    "peak; ~$270M of royalties still go to Sagard until ~H2 2027 and the Tesaro ruling is due by Q1 2027.")
r["th_view"] = r["call_reason"]
r["ol_sum"] = r["ol_sum_hand"] = ("Jemperli royalties (sales $365M a quarter, +20%) support most of the $1.5B; the "
                                  "pipeline left with First Tracks, so the swing factors are the Tesaro ruling and Sagard payoff.")
r["inputs_reviewed"] = R
if "ANAB" in T:
    T["ANAB"]["th_view"] = r["call_reason"]
    T["ANAB"]["th_cat"] = ("Tesaro litigation ruling (Q4 2026 to Q1 2027); imsidolimab got a manufacturing CRL on Dec 11. "
                           "We are wrong if the court cuts the royalty rate, which would remove most of the upside.")
    T["ANAB"]["ceo_notes"] = [{"cat": "money", "t": "With ~$270M still owed to Sagard (repaid from royalties by ~H2 2027) "
                               "against $153M of cash, return royalty cash to shareholders once the litigation is resolved, "
                               "not rebuild a pipeline."}]

# ---------------- BBIO
r = IX["BBIO"]
r["debt"] = 4298.9e6
r["debt_note"] = ("Converts $2,477M (2027/2029/2031/2033 notes) + deferred royalty obligations $884M + $933.9M Series A "
                  "convertible preferred (Sixth Street/HCR, Jul 2026, 7%, senior to common); 10-Q Sep 30 2026")
r["pos_comm_why"] = ("Attruby $253M Q3 (+$31M q/q, ~$1.0B run-rate); $6.4B peak needs a large share of a tafamidis-led "
                     "market facing generics")
set_progs(r, ["BBP-418", "encaleret", "infigratinib", "Welgemda", "Rare pediatric PRV"], [
    {"name": "infigratinib (achondroplasia; PROPEL 3 positive, NEJM; PDUFA Feb 4 2027)", "peak": 1.5e9, "pos": 0.92,
     "y": 1, "stage": "Filed", "ta": "Metabolic", "kind": "pipeline", "pool_key": "achon",
     "odds_ev": [{"f": "mechanism_validated", "lr": 1.5,
                  "why": "Countering FGFR3 overactivity raises growth: vosoritide (CNP) approved in achondroplasia",
                  "src": SRC["BBIO_Q3"]}]},
    {"name": "encaleret (ADH1; CALIBRATE Ph3 positive; PDUFA May 8 2027)", "peak": 600e6, "pos": 0.89, "y": 1,
     "stage": "Filed", "ta": "Metabolic", "kind": "pipeline", "odds_note": "framework base rate (Filed, metabolic, rare); no further evidence"},
    {"name": "encaleret (chronic hypoparathyroidism; RECLAIM-HP Ph3, topline early 2028)", "peak": 700e6, "pos": 0.73,
     "y": 3, "stage": "Phase 3", "ta": "Metabolic", "kind": "pipeline", "pool_key": "hypopara", "prevalence": 80000,
     "peak_basis": "~5K of ~170K US+EU5 hypopara pts (pool) on an oral option x ~$140K net",
     "odds_ev": [{"f": "same_molecule_ph3_elsewhere",
                  "why": "Encaleret met its Ph3 (CALIBRATE) in ADH1, same calcium-sensing-receptor mechanism",
                  "src": SRC["BBIO_Q3"]}]},
    {"name": "Welgemda (BBP-418; LGMD2I/R9; approved Nov 23 2026)", "peak": 500e6, "pos": 0.8, "y": 1,
     "stage": "Approved", "kind": "pipeline",
     "pos_comm_why": "first LGMD therapy, traditional approval; >500 US pts identified, EU MAA 1H28",
     "peak_basis": "US+EU LGMD2I ~5K+ pts (EU >4K), judged ~1.5K treated x ~$330K"},
    {"name": "Rare pediatric PRV (Welgemda approval)", "peak": 150e6, "pos": 0.9, "kind": "marketed", "royalty": True,
     "yrs_left": 1, "note": "voucher issued Nov 23 2026; recent vouchers sold for ~$150M (judged)"},
])
r["catalyst"] = "Infigratinib PDUFA Feb 4 2027; encaleret ADH1 PDUFA May 8 2027; Welgemda (BBP-418) launch; Attruby ramp"
sched(r, [
    {"t": "May 8 '27", "e": "encaleret ADH1 PDUFA 5/8/27", "s": "2027-05-08", "d": "2027-05-08", "lab": "May 8 '27",
     "p": 5, "st": "up", "src": SRC["BBIO_Q3"]},
    {"t": "early 2028", "e": "encaleret chronic hypoparathyroidism Ph3 (RECLAIM-HP) topline", "s": "2028-01-01",
     "d": "2028-06-30", "lab": "1H28", "p": 3, "st": "up", "src": SRC["BBIO_Q3"]},
], drop=("Nov 27, 2026 PDUFA: BBP-418",))
for e in r["cat_sched"]:
    if e.get("e", "").startswith("infigratinib PDUFA"): e["k"] = 1
    if e.get("e", "").startswith("BBP-418 LGMD2I/R9 FDA decision"): e["k"] = 0; e["src"] = SRC["BBIO_APP"]
r["call_reason"] = ("Attruby Q3 revenue of $253.2M (+~$145M y/y) is a real launch; Welgemda was approved Nov 23 (plus a "
                    "priority review voucher) and two more Priority Review PDUFAs follow (Feb 4, May 8), with tafamidis "
                    "holding share.")
r["val_note"] = ("Infigratinib (PROPEL 3 positive, NEJM; PDUFA Feb 4), encaleret (ADH1 PDUFA May 8; hypopara Ph3 topline "
                 "early 2028) and Welgemda (approved Nov 23) are valued as programs. Debt includes the $934M convertible "
                 "preferred. Launch odds 55%: Attruby is taking share, but a $6.4B peak needs a large slice of a "
                 "tafamidis-led market facing generics later this decade.")
r["inputs_reviewed"] = R

# ---------------- CNXU
r = IX["CNXU"]
r["indication"] = "Wound care first (CXU collagen scaffold, 510(k) planned 1Q27); aesthetic soft-tissue uses later"
r["pool_key_fixed"] = "vlu"
r["prevalence"] = 1700000
r["net_price"] = 2000
r["peak_sales"] = 100e6
r["peak_basis"] = "Chronic wounds (VLU proxy 1.7M US): ~3% (50K) x ~$2K/course among many collagen matrices"
r["cash"] = 8.475e6
r["cash_note"] = ("Jul 31 2026 $1.97M (10-Q) + Sep 4 warrant exercises $1.75M + Oct 15 units/special warrants $4.75M; "
                  "excludes $0.25M insider escrow")
r["odds_ev"] = [{"f": "financing_risk", "lr": 0.7, "why": "~$8M cash, 9-month burn $10.1M; 510(k) slipped from Jun 2026",
                 "src": SRC["CNXU_10Q"]}]
r["pos"] = 0.35
r["pos_override_why"] = ("510(k) device vs a collagen predicate, not a drug: drug base rates do not apply; no human data, "
                         "filing slipped, thin cash")
r["val_note"] = ("Device, not a drug: odds are for 510(k) clearance of a collagen wound scaffold (judged 35%), not drug "
                 "development rates. Peak $100M: crowded collagen wound-matrix market, small company.")
r["call_reason"] = "Short: CXU is a preclinical collagen wound scaffold with no 510(k) filed yet and cash of {cash}."
r["inputs_reviewed"] = R
if "CNXU" in T:
    T["CNXU"]["th_view"] = r["call_reason"]

# ---------------- EIKN
r = IX["EIKN"]
r["odds_ev"] = [
    {"f": "single_arm_only", "lr": 0.7, "why": "ORR 63.1% (n=65) single-arm vs ~48-58% for pembro-chemo alone historically",
     "src": SRC["EIKN_ESMO"]},
    {"f": "class_failure", "lr": 0.6, "why": "Systemic TLR agonists have failed in Ph3 (TLR9 tilsotolimod ILLUMINATE-301)",
     "src": "https://clinicaltrials.gov/study/NCT03445533"},
]
sched(r, [
    {"t": "2H26", "e": "EIK1001 TeLuRide-005 full data", "s": "2026-07-01", "d": "2026-12-31", "lab": "2H26", "p": 2,
     "st": "done", "out": "ESMO Oct 26: pooled ORR 63.1% (n=65), squamous 72.4%, non-squamous 55.6%; single-arm",
     "dd": "2026-10-26", "src": SRC["EIKN_ESMO"]},
    {"t": "2H26", "e": "Ph3 plan (1L NSCLC)", "s": "2026-07-01", "d": "2026-12-31", "lab": "2H26", "p": 2, "st": "done",
     "out": "TeLuRide-008 registrational Ph2/3 first patient dosed Jul 27 2026", "dd": "2026-07-27", "src": SRC["EIKN_Q3"]},
    {"t": "1H27", "e": "TeLuRide-006 (EIK1001 + pembro, melanoma) Ph2/3 interim for advancement to Ph3", "s": "2027-01-01",
     "d": "2027-06-30", "lab": "1H27", "p": 3, "st": "up", "src": SRC["EIKN_Q3"]},
])
r["catalyst"] = "TeLuRide-006 melanoma interim 1H27; TeLuRide-008 1L NSCLC dose-selection interim 2H27"
r["inputs_reviewed"] = R

# ---------------- GYRE
r = IX["GYRE"]
set_progs(r, ["ETUARY"], [
    {"name": "ETUARY (pirfenidone) label expansions: pneumoconiosis Ph3, RILI Ph2/3 (China)", "peak": 70e6, "pos": 0.69,
     "y": 2, "stage": "Phase 3", "ta": "Respiratory", "kind": "pipeline", "prevalence": 500000,
     "peak_basis": "Gyre's 69.7% of ~$100M added China sales; ETUARY IPF (~$125M/yr) is already in revenue",
     "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "why": "Pirfenidone approved for IPF (ETUARY, China 2011)",
                  "src": SRC["GYRE_Q3"]}]},
])
r["catalyst"] = "CONPRAY (hydronidone) China launch 1H27; NRDL application summer 2027; MASH fibrosis path"
for e in r.get("cat_sched") or []:
    if e.get("e") == "CONPRAY China launch": e["k"] = 1; e["src"] = SRC["GYRE_APP"]
    if e.get("e", "").startswith("Hydronidone China NDA decision"): e["k"] = 0
sched(r, [{"t": "summer 2027", "e": "CONPRAY NRDL listing application", "s": "2027-06-01", "d": "2027-09-30",
           "lab": "3Q27", "p": 2, "st": "up", "src": SRC["GYRE_APP"]}])
if "GYRE" in T:
    T["GYRE"]["th_miss"] = ("At {cap} the market discounts China-only value and the 69.7% ownership of the operating "
                            "subsidiary; CONPRAY is approved, so the question is launch uptake and NRDL pricing.")
    T["GYRE"]["th_cat"] = ("CONPRAY launch (1H27) and NRDL application (summer 2027). We would cut on slow uptake or a "
                           "deep NRDL price cut.")
r["inputs_reviewed"] = R

# ---------------- JBIO
r = IX["JBIO"]
r["odds_ev"] = [{"f": "mechanism_validated", "why": "APRIL blockade approved in IgAN: atacicept (Vera) Jul 7 2026, sibeprenlimab",
                 "src": SRC["VERA_APP"]}]
r["peak_basis"] = "4th-5th APRIL-class entrant, quarterly dosing: ~12K IgAN pts US+EU5 x ~$125K net"
sched(r, [
    {"t": "4Q26", "e": "JADE301 (anti-IFN-beta) Ph1 start in dermatomyositis", "s": "2026-10-01", "d": "2026-12-31",
     "lab": "4Q26", "p": 1, "st": "up", "src": SRC["JBIO_Q3"]},
    {"t": "2027", "e": "JADE201 (anti-BAFF-R) Ph1 RA interim data", "s": "2027-01-01", "d": "2027-12-31", "lab": "2027",
     "p": 2, "st": "up", "src": SRC["JBIO_Q3"]},
], drop=("Ph3 initiation (IgAN)",))
r["call_reason"] = ("JADE101 has only healthy-volunteer IgA data (patient JUNIPER interim Q2 2027) while atacicept and "
                    "sibeprenlimab are already approved in IgA nephropathy; the EVERGREEN Ph3 starts in Q4 2026.")
r["val_note"] = ("Odds from the framework: Ph2 base with APRIL blockade validated by two approvals (atacicept Jul 2026, "
                 "sibeprenlimab). Peak $1.5B: a fourth or fifth entrant with quarterly dosing taking ~15% of the class.")
r["inputs_reviewed"] = R
if "JBIO" in T:
    T["JBIO"]["th_view"] = r["call_reason"]

# ---------------- MBX
r = IX["MBX"]
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 1.5, "why": "Avail randomized Ph2 (n=64): 63% responders at wk 12, 57% at 1 yr on drug",
     "src": SRC["MBX_1Y"]},
    {"f": "mechanism_validated", "why": "PTH replacement approved for hypoparathyroidism (Ascendis' Yorvipath)",
     "src": SRC["MBX_1Y"]},
]
r["net_price"] = 160000
r["peak_basis"] = "~10K of ~170K US+EU5 chronic hypopara pts (pool) x ~$160K net (PTH-replacement pricing)"
r["val_note"] = ("Odds from the framework: Ph3 base with a positive randomized Ph2 and PTH replacement validated by "
                 "Yorvipath. Peak $1.6B: weekly dosing could win ~10K patients at ~$160K net against Yorvipath, "
                 "eneboparatide and oral encaleret. MBX 4291 (monthly GLP-1/GIP) is valued as a separate program. "
                 "Cash includes the Dec 2026 offering ($375.6M net).")
r["call_reason"] = ("Canvuparatide's Ph2 (63% responders at week 12, 57% at one year) supports the Ph3 oPTimize now "
                    "enrolling against an entrenched Yorvipath; monthly MBX 4291 showed up to 10.6% weight loss at 12 "
                    "weeks (Dec 9) and MBX raised $376M net at $76.")
set_progs(r, ["MBX 4291"], [
    {"name": "MBX 4291 (monthly GLP-1/GIP prodrug, obesity; Ph2b start 2H27)", "peak": 2.5e9, "pos": 0.29, "y": 6,
     "stage": "Phase 1", "ta": "Metabolic", "kind": "pipeline", "prevalence": 100000000,
     "peak_basis": "Late monthly incretin entrant: ~250K US+EU pts x ~$10K net (crowded class)",
     "odds_ev": [{"f": "mechanism_validated", "lr": 2.0, "why": "GLP-1/GIP co-agonism approved (tirzepatide); 12-wk "
                  "Ph1 up to 10.6% vs 0.3% placebo", "src": SRC["MBX_4291"]}]},
])
sched(r, [], drop=("MBX 4291 12-week MAD data",))
r["inputs_reviewed"] = R

# ---------------- NTRB
r = IX["NTRB"]
r["rev_q"] = 393860.0
r["lot"] = "Chronic opioid-treated pain on transdermal fentanyl"
r["peak_basis"] = "~1.7M US fentanyl-patch pts; ~0.75% (12.8K) on a branded abuse-deterrent patch x $12K"
r["odds_ev"] = [
    {"f": "same_molecule_ph3_elsewhere", "lr": 3.0,
     "why": "Built on Kindeva's FDA-approved fentanyl patch (505(b)(2)); needs a human abuse-potential study",
     "src": SRC["NTRB_10Q"]},
    {"f": "financing_risk", "lr": 0.7, "why": "$3.9M cash (Oct 31) vs an unfunded HAP study and NDA",
     "src": SRC["NTRB_10Q"]},
]
r["val_note"] = ("505(b)(2) on an approved fentanyl patch, so odds sit above a new-drug preclinical base; cash $3.9M. "
                 "3.0M Series A preferred convert 1:1 on approval (+23% shares, not modeled).")
r["inputs_reviewed"] = R

# ---------------- PRQR
r = IX["PRQR"]
r["indication"] = "Cholestatic liver disease (biliary atresia first; NTCP RNA editing)"
r["peak_basis"] = "Biliary atresia + other cholestatic disease, judged ~1.5K treated x ~$250K (orphan pricing)"
r["odds_ev"] = [{"f": "novel_modality", "lr": 0.9, "why": "First ADAR RNA-editing oligo in the clinic; no RNA-editing "
                 "drug approved", "src": SRC["PRQR_P1"]}]
set_progs(r, ["QR-1123"], [
    {"name": "QR-1123", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "old ophthalmology asset, not on ProQR's Nov 2026 pipeline (Axiomer only); stops the default row"},
])
sched(r, [
    {"t": "Dec '26", "e": "Dec 2026 full AX-0810 Ph1 dataset", "s": "2026-12-01", "d": "2026-12-31", "lab": "Dec '26",
     "p": 4, "st": "done", "out": "Dec 9: target engagement at all 3 doses (best 6 mg/kg), lasting to wk 8; no SAEs",
     "dd": "2026-12-09", "src": SRC["PRQR_P1"]},
    {"t": "1H27", "e": "AX-0810 pediatric biliary atresia IIT (China) initial data", "s": "2027-01-01",
     "d": "2027-06-30", "lab": "1H27", "p": 3, "st": "up", "src": SRC["PRQR_Q3"]},
], drop=("2027 AX-0810 (RNA editing) registration-enabling",))
for e in r["cat_sched"]:
    if e.get("e") == "early Jan 2027 AX-0811 data": e["k"] = 1
r["catalyst"] = "AX-0811 Ph1 target-engagement data early Jan 2027; biliary atresia IIT data 1H27; Ph2 start mid-2027"
r["call_reason"] = ("AX-0810 is ProQR's NTCP-targeting Axiomer RNA editor for cholestatic disease; full Ph1 (Dec 9) "
                    "showed target engagement on three bile-acid markers in healthy volunteers, no patient data yet; "
                    "next-gen AX-0811 reads out in January.")
r["inputs_reviewed"] = R

# ---------------- SLDB
r = IX["SLDB"]
r["odds_ev"] = [
    {"f": "class_failure", "why": "Both randomized micro-dystrophin Ph3s missed function primaries (EMBARK; Pfizer CIFFREO)",
     "src": "https://clinicaltrials.gov/study/NCT05096221"},
    {"f": "regulator_agreed", "why": "FDA aligned on IMPACT design and endpoint (Type C, Feb 2026)", "src": SRC["SLDB_10Q"]},
]
r["peak_basis"] = "One-time DMD gene therapy, 3rd to market: ~700 treated/yr US+EU x ~$2.0M"
r["call_reason"] = ("53 boys dosed with SGT-003 by Nov 3 on a steroid-only regimen (two treatment-related SAEs disclosed); "
                    "IMPACT Ph3 dosing since April and a late-Q4 FDA Type C meeting on an accelerated approval path.")
sched(r, [
    {"t": "1Q27", "e": "SGT-212 (Friedreich's ataxia) FALCON initial data", "s": "2027-01-01", "d": "2027-03-31",
     "lab": "1Q27", "p": 2, "st": "up", "src": SRC["SLDB_10Q"]},
    {"t": "1H27", "e": "SGT-501 (CPVT) ARTEMIS initial safety data", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27",
     "p": 1, "st": "up", "src": SRC["SLDB_10Q"]},
])
for e in r["cat_sched"]:
    if e.get("e", "").startswith("FDA meeting on accelerated approval"):
        e["src"] = SRC["SLDB_10Q"]; e["note"] = "Type C meeting late Q4 2026; update after formal minutes"
r["ol_sum"] = ("SGT-003's next-generation capsid roughly doubled micro-dystrophin by day 360 and the Phase 3 is dosing; "
               "the FDA's view on accelerated approval is the next test.")
r["inputs_reviewed"] = R

# ---------------- URGN
r = IX["URGN"]
r["debt"] = 322.5e6
r["debt_note"] = ("Pharmakon term loan $189.4M (book; $200M drawn Feb 2026) + RTW prepaid forward obligation $133.1M "
                  "(9.5%/3% of Jelmyto/UGN-104 sales to a $300M cap, $59.5M paid); 10-Q Sep 30 2026")
r["pos_comm"] = 0.65
r["pos_comm_why"] = "ZUSDURI $68.0M Q3 (+35% q/q), ~$270M run-rate vs $800M peak; 662 prescribers, ~50% repeat"
r["call_reason"] = ("ZUSDURI sold $68.0M in Q3 (+35% q/q; 1,538 sites, half of prescribers repeat) with next-gen UGN-103 "
                    "under review (PDUFA Jun 14 2027); Jelmyto is slipping (~$90M FY26) and debt is $322M incl. RTW.")
r["pitch_concise"] = "Revenue of $68.0M (+35% QoQ, 1,538 sites) and a PDUFA on Jun 14; $91M cash against $322M of debt (incl. RTW) is the risk."
r["ol_sum"] = ("Zusduri is launching well ($68M, +35% q/q), but $91M of cash against $322M of debt and royalty "
               "obligations makes next June's FDA decision a financing event too.")
set_progs(r, ["UGN-104"], [
    {"name": "UGN-104", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "Jelmyto successor in LG-UTUC (Ph3 enrollment completes ~YE26); Jelmyto (~$90M/yr) is already in sales"},
])
r["inputs_reviewed"] = R

TH["theses"] = T
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("o18 patch applied")
