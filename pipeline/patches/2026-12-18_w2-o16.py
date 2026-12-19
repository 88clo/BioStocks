"""Dec 18 2026 wave 2 full review (w2-o16): AMLX AVTX CLYM EBS GOSS IVVD MANE NRXP PRME SIGA TYRA ZYME.
Protocol: an independent view from primary sources (Q3 2026 8-K Ex.99.1 releases, 10-Qs, later 8-Ks on EDGAR), then
reconciled with our inputs; only real, sourced errors are changed. Odds: r.odds_ev / p.odds_ev from the closed catalog
(scripts/odds_framework.py computes pos); approved leads keep a judged pos_comm with pos_comm_why. Idempotent.
Main fixes: GOSS share count (pre-funded warrants from the Aug/Dec private placement: 6.1M -> 20.7M), cash (+$125M Dec 7
second closing), debt at face ($84.1M) and stage (NDA accepted, PDUFA Sep 17 2027); ZYME lead valued as Jazz/BeOne royalty
(was valued as if Zymeworks sold Ziihera) plus YUPELRI profit share and the TRELEGY milestone; PRME Nov 2026 raise (41.07M
shares, $134.7M net, confirmed) and moa; IVVD +21.3M pre-funded warrant shares; TYRA lead split into IR NMIBC +
achondroplasia + LG-UTUC with the right pool; SIGA modality (small molecule); CLYM116 (anti-APRIL, IgAN) valued; AVTX stage
(post-Ph2, was read as Ph3 by the framework); MANE net price vs generic oral minoxidil; NRXP lead is a generic ketamine ANDA,
NRX-100 depression NDA valued separately.
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
from odds_framework import compute  # noqa: E402

p = root / "data/data.json"; D = json.load(open(p))
R = {r["ticker"]: r for r in D}
SEC = "https://www.sec.gov/Archives/edgar/data/"
PM = "https://pubmed.ncbi.nlm.nih.gov/"

def shares(t, fd, note=None):
    r = R[t]; inp = r.setdefault("inputs", {})
    inp["fd_shares_m"] = fd; inp["date"] = "2026-12-18"
    if note: inp["events"] = note
    if r.get("price"): r["mc"] = r["price"] * fd * 1e6
    if r.get("cash") and r.get("mc"): r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)

def progs(t, add, drop=()):
    r = R[t]; P = [x for x in (r.get("programs") or []) if x.get("name") not in drop]
    names = {x.get("name") for x in P}
    for x in add:
        if x["name"] in names: P = [y if y.get("name") != x["name"] else x for y in P]
        else: P.append(x)
    r["programs"] = P

def base(stage, ta, mod, prev, drug=""):
    return compute(stage, ta, mod, drug, prev, [{"f": "financing_risk", "lr": 1.0}])["pos_base"]

def cat_done(t, match, out, dd, src):
    for c in R[t].get("cat_sched") or []:
        if match in c.get("e", ""):
            c.update({"st": "done", "out": out, "dd": dd, "src": src}); c.pop("note", None)

def cat_add(t, c):
    cs = R[t].setdefault("cat_sched", [])
    if not any(x.get("e") == c["e"] for x in cs): cs.append(c)

def cat_drop(t, match):
    R[t]["cat_sched"] = [c for c in (R[t].get("cat_sched") or []) if match not in c.get("e", "")]

# ---------------- AMLX ----------------
amlx_q3 = SEC + "1658551/000119312526448525/amlx-ex99_1.htm"
r = R["AMLX"]
r["odds_ev"] = [
    {"f": "pivotal_positive", "why": "LUCIDITY Ph3 (n=78): -55% level 2/3 hypoglycemia vs placebo, p=0.000003; all secondaries met", "src": amlx_q3},
    {"f": "regulator_agreed", "why": "Primary endpoint FDA-agreed; Breakthrough Therapy designation for PBH", "src": amlx_q3}]
r["cash_note"] = "Sep 30 2026 $768.1M (incl. ~$545M Aug offering); $30M avexitide capacity prepayment to PolyPeptide Nov 2026 (8-K Nov 24)"
progs("AMLX", [{"name": "AMX0114 (calpain-2 ASO, ALS; Ph1 LUMINA cohort 4)", "kind": "pipeline", "stage": "Phase 1", "y": 7,
    "peak": 5.0e8, "pos": base("Phase 1", "Neuro", "Antisense oligonucleotide", 30000, "antisense"),
    "note": "Base rate (no efficacy data yet); ALS ~30K US; judged peak $500M", "src": amlx_q3}])

# ---------------- AVTX ----------------
avtx_q3 = SEC + "1534120/000153412026000056/ex-9913q2026earningsrelease.htm"
avtx_10q = SEC + "1534120/000153412026000057/avtx-20260930.htm"
r = R["AVTX"]
r["odds_stage_override"] = "p2"   # stage text 'Phase 2 completed / Phase 3 planned' was read as Phase 3
r["odds_ev"] = [{"f": "rct_ph2_positive", "why": "LOTUS RCT (n=253): HiSCR75 42.2%/42.9% vs 25.6% placebo, both doses (p=0.018/0.015)", "src": avtx_q3}]
shares("AVTX", 58.68, "Nov 2 cover 57.82M (after 1.4M pre-funded warrants exercised and 2.5M Series C-1 converted) + 0.86M as-converted Series C/C-1 still outstanding (10-Q)")
r["call_reason"] = ("Abdakibart met its HS Ph2 primary endpoint at both doses (HiSCR75 ~42% vs 25.6% placebo); FDA feedback on the "
    "Ph3 plan is due by YE2026, and the company trades below its {cash} of cash.")
cat_drop("AVTX", "Ph3 program start 1H 2027")   # duplicate of the dated 1H27 Ph3 start entry
progs("AVTX", [{"name": "Abdakibart CPPD disease Ph2 (randomized, start 1H27)", "kind": "pipeline", "stage": "Phase 2", "y": 6,
    "peak": 5.0e8, "pos": base("Phase 2", "Immuno", "Antibody & protein", 1000000),
    "note": "No approved therapy; IL-1 blockade used off-label; base rate (trial not started); judged peak", "src": SEC + "1534120/000153412026000059/ex-991cppdrelease.htm"}])

# ---------------- CLYM ----------------
clym_q3 = SEC + "1768446/000119312526448556/clym-ex99_1.htm"
clym_asn = SEC + "1768446/000119312526430997/clym-ex99_1.htm"
clym_april = SEC + "1768446/000119312526430681/clym-ex99_1.htm"
r = R["CLYM"]
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.5, "why": "B-cell depletion works in pMN: rituximab RCT (MENTOR, NEJM 2019); no CD19 approval yet", "src": PM + "31269364/"},
    {"f": "single_arm_only", "why": "PrisMN is open-label dose escalation: 200 mg -70% PLA2R, 5/13 immunologic remission at wk12", "src": clym_asn}]
r["call_reason"] = ("Budoprutug's open-label 200 mg pMN cohort cut PLA2R antibodies 70% (5/13 immunologic remission at week 12), and "
    "CLYM116 (anti-APRIL, Q12W) is in a Ph2 in IgAN with data in 1H27; both are early, and pMN competes with cheap off-label rituximab.")
cat_done("CLYM", "PrisMN membranous cohorts", "200 mg: PLA2R -70%, 5/13 immunologic remission at wk12; 600 mg deeper B-cell depletion (ASN Oct 24)", "2026-10-24", clym_asn)
cat_done("CLYM", "CLYM116 IgAN Ph1", "HV Ph1: >90% free APRIL suppression to wk12, Gd-IgA1 -70% (Oct 23); NAVIGATE-2 Ph2 dosing", "2026-10-23", clym_april)
progs("CLYM", [{"name": "CLYM116 (anti-APRIL sweeper mAb, IgAN; NAVIGATE-2 Ph2, data 1H27)", "kind": "pipeline", "stage": "Phase 2", "y": 5,
    "ta": "Immuno kidney", "modality": "Antibody & protein", "prevalence": 150000, "pool_key": "igan", "peak": 7.0e8, "pos": 0.45,
    "odds_ev": [{"f": "mechanism_validated", "lr": 2.0, "why": "Anti-APRIL sibeprenlimab cut proteinuria in a Ph3 RCT (NEJM 2026)", "src": PM + "41211929/"}],
    "note": "IgAN ~350K US+EU5; late entrant behind sibeprenlimab/atacicept, Q12W dosing; ~2% share x $100K; low-mid single-digit royalty to Mabworks (ex-China rights)",
    "src": clym_q3}])

# ---------------- EBS ----------------
ebs_q3 = SEC + "1367644/000136764426000110/ebs202609-30ex99er.htm"
R["EBS"]["pos_comm_why"] = "FY26 guide cut Nov 2 to $600-645M revenue, adj. EBITDA $110-140M; Q3 revenue -52% on OTC NARCAN; biodefense lumpy"
R["EBS"]["debt_note"] = "Debt $507.7M on the Sep 30 2026 balance sheet after the $75M senior-note repurchase (Q3 release)"

# ---------------- GOSS ----------------
goss_acc = SEC + "1728117/000172811726000129/goss-20261130.htm"
goss_2nd = SEC + "1728117/000172811726000132/goss-20261207.htm"
goss_10q = SEC + "1728117/000172811726000114/goss-20260930.htm"
goss_q3 = SEC + "1728117/000172811726000116/goss-20261110xexx991xearni.htm"
r = R["GOSS"]
r["stage"] = "NDA accepted (standard review); PDUFA Sep 17 2027"
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "lr": 0.3, "why": "Pivotal PROSERA missed its prespecified alpha (6MWD +13.3m, p=0.032 vs 0.025); single-trial NDA", "src": goss_q3},
    {"f": "small_effect", "why": "+13.3m placebo-adjusted 6MWD vs ~+41m for sotatercept, the add-on standard", "src": goss_q3}]
r["cash"] = 176.2e6
r["cash_note"] = "Sep 30 2026 $51.2M + $125.0M gross second closing Dec 7 (11.94M pre-funded warrants at $10.47; 8-K Dec 8)"
r["debt"] = 84.1e6
r["debt_note"] = "Face: $18.9M 5% 2027 converts + $65.2M 7.5% 2030 secured converts (springing maturity Mar 2 2027) (10-Q)"
shares("GOSS", 20.704, "Common 6.116M (Sep 30) + exchange pre-funded 0.418M + initial-closing pre-funded 2.234M (178.7M pre-split /80) + Dec 7 pre-funded 11.937M; "
    "6.68M FDA-approval warrants at $14.96 (+$100M) excluded")
r["catalyst"] = "FDA decision on seralutinib NDA (PAH), PDUFA Sep 17 2027; approval unlocks ~$100M of warrants"
cat_add("GOSS", {"t": "Sep 17 '27", "e": "Seralutinib PAH NDA PDUFA date", "k": 1, "s": "2027-09-17", "d": "2027-09-17", "lab": "Sep 17 '27", "p": 5, "st": "up", "src": goss_acc})
for c in r.get("cat_sched") or []:
    if c.get("e", "").startswith("FDA decision on NDA filing acceptance"): c.pop("k", None)
r["call_reason"] = ("FDA accepted the seralutinib NDA (PDUFA Sep 17 2027) despite PROSERA missing its prespecified alpha (+13.3m 6MWD, "
    "p=0.032); the Dec 7 $125M closing funds the review, and the share count is ~20.7M once pre-funded warrants are counted.")

# ---------------- IVVD ----------------
ivvd_decl = SEC + "1832038/000119312526471002/ivvd-ex99_1.htm"
ivvd_10q = SEC + "1832038/000119312526462034/ivvd-20260930.htm"
r = R["IVVD"]
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 3, "why": "DECLARATION interim (n=2,359) met all titer/PK/safety endpoints; clinical events still blinded", "src": ivvd_decl},
    {"f": "surrogate_risk", "lr": 0.6, "why": "Accelerated approval on neutralizing titers only, broad population, CBER review", "src": ivvd_decl}]
shares("IVVD", 316.97, "295.63M at Sep 30 + 21.34M Aug 2025 pre-funded warrants exercised Nov 2026 (10-Q subsequent events)")
r["call_reason"] = ("DECLARATION met all its titer-based interim endpoints (Nov 23) and a BLA for accelerated approval is planned for 1Q27; "
    "approval rests on immunobridging, and with {cash} of cash and the PEMGARDA EUA ending mid-2027, funding is the constraint.")
r["val_note"] = ("Odds from the framework: positive pivotal interim (titers, predicted 70-90% protection) discounted for a surrogate-only basis "
    "and CBER review; uptake of COVID antibodies outside the immunocompromised is unproven, so the peak is small ($250M).")

# ---------------- MANE ----------------
mane_304 = SEC + "1827635/000182763526000036/exhibit991datarelease101926.htm"
mane_302 = SEC + "1827635/000182763526000038/exhibit991datarelease11926.htm"
r = R["MANE"]
r["odds_ev"] = [{"f": "pivotal_positive", "lr": 8, "why": "Two registration trials positive: 302 Part A and 304 (n=536), TAHC +28.6/+36.4 vs +6.6, p<0.0001", "src": mane_304}]
r["net_price"] = 2000
r["peak_sales"] = 1.0e9
r["peak_basis"] = "~500K US patients (1% of 50M men) x $2K net cash-pay; must compete with ~$15/month generic oral minoxidil"
r["call_reason"] = ("Studies 302 and 304 were both positive (304: +36.4 hairs/cm2 BID vs +6.6 placebo at month 6) with no cardiac AESIs; "
    "approval looks likely, but a branded pill must be priced against ~$15/month generic oral minoxidil.")
cat_done("MANE", "Study 304 confirmatory", "Positive: TAHC +28.6 (QD) / +36.4 (BID) vs +6.6 placebo at M6, p<0.0001; no cardiac AESIs", "2026-10-19", mane_304)

# ---------------- NRXP ----------------
nrxp_anda = SEC + "1719406/000143774926034284/ex_1035048.htm"
nrxp_10q = SEC + "1719406/000143774926037198/nrxp20260930_10q.htm"
r = R["NRXP"]
r["drug"] = "Preservative-free ketamine (ANDA, generic) + NRX-100 (IV ketamine, depression NDA) + NRX-101"
r["indication"] = "Hospital anesthesia/pain (generic ketamine, ANDA approved Oct 30 2026); NRX-100 for suicidal depression pending"
r["peak_basis"] = "Judged: share of the US generic ketamine injection market (shortage list) for a BFS preservative-free vial"
r["pos_comm_why"] = "Generic ANDA approved Oct 30 2026, first shipments guided Jan 2027; generic pricing, no launch data yet"
r["call_reason"] = ("The approved product is a generic preservative-free ketamine (ANDA, Oct 30 2026; anesthesia use); the depression claim "
    "needs the NRX-100 NDA (rolling, guided YE2026). Revenue today is ~$1.2M a quarter of clinic services, with going-concern doubt.")
progs("NRXP", [
    {"name": "NRX-100 (IV ketamine, suicidal depression; rolling NDA guided YE2026)", "kind": "pipeline", "stage": "Phase 3", "y": 2,
     "ta": "Psych", "peak": 1.0e8, "pos": 0.6, "odds_stage_override": "p3",
     "odds_ev": [{"f": "mechanism_validated", "why": "Esketamine cut MDD symptoms in patients with suicidal ideation (ASPIRE I Ph3 RCT)", "src": PM + "32412700/"},
                 {"f": "financing_risk", "lr": 0.8, "why": "Going-concern doubt; $19.8M cash at Sep 30 2026", "src": nrxp_10q}],
     "note": "Branded IV ketamine competes with off-label generic ketamine infusions: judged peak $100M"},
    {"name": "NRX-101 (D-cycloserine/lurasidone + TMS; DARPA-funded Ph3)", "kind": "pipeline", "stage": "Phase 3", "y": 4, "ta": "Psych",
     "peak": 1.5e8, "pos": base("Phase 3", "Psych", "Small molecule", 3000000), "note": "Base rate; $11.25M DARPA contract (Oct 2026); judged peak", "src": nrxp_anda}])

# ---------------- PRME ----------------
prme_q3 = SEC + "1894562/000162828026073372/q320268-kex991xpressrelease.htm"
prme_uw = SEC + "1894562/000162828026073131/prme-20261110.htm"
r = R["PRME"]
r["moa"] = "In vivo prime editing (LNP to liver) correcting the ATP7B H1069Q mutation"
r["cash"] = 195.9e6
r["cash_note"] = "Sep 30 2026 $61.2M (ex $13.7M restricted) + $134.7M net Nov 2026 offering (41.07M shares at $3.50 incl. full option)"
shares("PRME", 222.99, "Oct 31 cover 181.92M + 41.07M Nov 2026 offering shares (35.71M + 5.36M option, exercised in full; Q3 release)")
r["peak_sales"] = 7.5e8
r["peak_basis"] = "H1069Q Wilson ~40% of ~25K US+EU5 patients, stable on cheap chelators: ~500 treated/yr x $1.5M"
r["odds_ev"] = [{"f": "novel_modality", "why": "First in vivo prime editor in humans (PM577a first patient dosed Oct 2026)", "src": prme_q3}]
r["catalyst"] = "PM577a Wilson Ph1/2 initial data (2027); PM359 CGD BLA 1H27; PM647 AATD Ph1/2 start"
r["call_reason"] = ("PM577a (in vivo prime editing, Wilson) dosed its first patient in Oct 2026 with data in 2027; Wilson patients are "
    "mostly controlled on generic chelators, which caps a $1.5M one-time therapy. PM359 (CGD) BLA is planned for 1H27.")
cat_add("PRME", {"t": "1H27", "e": "PM359 (p47phox CGD) BLA submission", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": prme_q3})
progs("PRME", [
    {"name": "PM647 (in vivo prime editor, AATD PiZZ; IND cleared Sep 2026)", "kind": "pipeline", "stage": "Phase 1/2", "y": 6,
     "ta": "Metabolic protein", "modality": "Gene therapy & editing", "prevalence": 100000, "peak": 1.0e9, "pos": 0.25,
     "odds_ev": [{"f": "novel_modality", "why": "In vivo prime editing unproven in humans; base editing (Beam) ahead in PiZZ", "src": prme_q3}],
     "note": "~100K PiZZ in the US; one-time therapy behind base/RNA editors; judged peak"},
    {"name": "PM359 (ex vivo prime-edited HSC, p47phox CGD; BLA planned 1H27)", "kind": "pipeline", "stage": "Phase 1/2", "y": 2,
     "ta": "Blood", "modality": "Gene therapy & editing", "prevalence": 1500, "peak": 5.0e7, "pos": 0.35,
     "odds_ev": [{"f": "single_arm_only", "why": "n=2 single-arm data under RMAT; BLA path still being agreed with FDA", "src": prme_q3}],
     "note": "Tiny population; approval would also earn a rare pediatric priority review voucher (not valued here)"}])

# ---------------- SIGA ----------------
siga_ca = SEC + "1010086/000114036126046463/ef20086917_ex99-1.htm"
r = R["SIGA"]
r["modality"] = "Small molecule"   # tecovirimat is an oral small molecule, not a protein
r["pos_comm"] = 0.5
r["pos_comm_why"] = "19C US contract exhausted (final IV order delivered 2026); new US award timing unknown; Canada $62M awarded 2026"
cat_add("SIGA", {"t": "Dec 2 '26", "e": "Canada PHAC oral TPOXX contract (up to $47M, $27M firm by Feb 2028)", "s": "2026-12-02", "d": "2026-12-02",
    "lab": "Dec 2", "p": 3, "st": "done", "out": "Awarded; with Oct CDND $15M, $62M of Canadian contracts in 2026", "dd": "2026-12-02", "src": siga_ca})

# ---------------- TYRA ----------------
tyra_q3 = SEC + "1863127/000119312526454474/tyra-ex99_1.htm"
r = R["TYRA"]
r["indication"] = "FGFR3-altered low-grade intermediate-risk NMIBC (+ achondroplasia, LG-UTUC as programs)"
r["pool_key_fixed"] = "nmibc"
r["peak_sales"] = 9.0e8
r["peak_basis"] = "FGFR3+ LG IR-NMIBC adjuvant oral: ~6K US+EU pts on drug x $150K net (achondroplasia, UTUC valued separately)"
r["odds_ev"] = [
    {"f": "biomarker_selected", "why": "Enrolls FGFR3-altered tumors only", "src": tyra_q3},
    {"f": "mechanism_validated", "why": "FGFR inhibition improved OS in FGFR-altered urothelial cancer (erdafitinib THOR Ph3)", "src": PM + "37870920/"},
    {"f": "single_arm_only", "why": "SURF302 ablative Ph2 is single-arm: 60 mg ORR 79%, CR 64% (n=14)", "src": tyra_q3}]
shares("TYRA", 84.54, "69.08M common (Nov 6 cover) + 15.46M pre-funded warrants outstanding at Sep 30 (10-Q)")
r["call_reason"] = ("SURF302 showed a 79% response and 64% CR rate at 60 mg in FGFR3+ low-grade IR-NMIBC (n=14, single-arm) without "
    "FGFR1/2 toxicity; a Ph3 adjuvant study starts in 2027, with achondroplasia data (behind oral infigratinib) also in 2027.")
cat_done("TYRA", "SURF302 bladder", "60 mg QD: ORR 79%, BOR CR 64% (n=14); no hyperphosphatemia; 70 mg cohort enrolling", "2026-09-09", tyra_q3)
cat_done("TYRA", "SURF302 IR-NMIBC initial data conference call", "Reported Sep 2026 (see SURF302 entry)", "2026-09-09", tyra_q3)
cat_drop("TYRA", "SURF301 mUC pivotal progress")   # mUC is no longer in the 3x3 strategy (Q3 release)
progs("TYRA", [
    {"name": "Dabogratinib achondroplasia (BEACH301 Ph2; initial data 2027)", "kind": "pipeline", "stage": "Phase 2", "y": 5,
     "ta": "Metabolic protein", "modality": "Small molecule", "prevalence": 10000, "peak": 6.0e8, "pos": 0.47,
     "odds_ev": [{"f": "mechanism_validated", "lr": 2.0, "why": "Oral FGFR1-3 inhibitor infigratinib raised growth in a Ph3 RCT (NEJM 2026)", "src": PM + "42370681/"}],
     "note": "~25K children US+EU5; infigratinib (PDUFA Feb 2027) and Voxzogo first: ~10% share x $250K"},
    {"name": "Dabogratinib LG-UTUC (SURF303 Ph2, pivotal intent; data 2027)", "kind": "pipeline", "stage": "Phase 2", "y": 4,
     "peak": 3.0e8, "pos": 0.21, "prevalence": 5000,
     "odds_ev": [{"f": "biomarker_selected", "why": "FGFR3-altered only", "src": tyra_q3},
                 {"f": "mechanism_validated", "why": "FGFR inhibition validated in FGFR-altered urothelial cancer (THOR)", "src": PM + "37870920/"},
                 {"f": "single_arm_only", "why": "Single-arm; 1 CR reported so far", "src": tyra_q3}],
     "note": "Small rare population (LG-UTUC); judged peak"}])

# ---------------- ZYME ----------------
zyme_q3 = SEC + "1937653/000193765326000067/ex991q32026_earningsxrelea.htm"
zyme_10q = SEC + "1937653/000193765326000068/zyme-20260930.htm"
r = R["ZYME"]
r["peak_sales"] = 2.0e9
r["peak_basis"] = "Ziihera product sales (Jazz/BeOne book them): 1L HER2+ GEA + BTC ~$2B (same as our JAZZ program); we get royalties"
r["pos_comm"] = 0.6
r["pos_comm_why"] = "1L GEA approved Aug 2026 (OS HR 0.65), NCCN preferred; Ziihera $21M in Q3; T-DXd competes"
r["cash_note"] = "Sep 30 2026 cash $100.5M + $250M Jazz milestone collected Oct 2026 (receivable at Sep 30); TRELEGY $100M milestone valued as a program"
r["debt_note"] = "Non-recourse: Royalty Pharma Ziihera royalty-backed note (Mar 2026) + $350M OMERS YUPELRI notes = $600M (Q3 release)"
shares("ZYME", 68.7, "~68.7M at Nov 11 2026 (buyback 8-K Nov 16); $200M buyback authorized")
r["call_reason"] = ("A royalty company now: 10-20% of Ziihera (1L GEA OS HR 0.65; $250M milestone received), 35% of US YUPELRI profit "
    "via Theravance, and partner milestones, against $600M of non-recourse notes; FY26 adj. EBITDA guided $176-190M.")
progs("ZYME", [
    {"name": "YUPELRI 35% US profit share + ex-US royalties (Theravance, closed Sep 23 2026)", "kind": "marketed", "royalty": True,
     "peak": 6.5e7, "pos": 1.0, "yrs_left": 12, "rev": 6.5e7,
     "note": "US YUPELRI ~$286M/yr (Q3 $71.5M); acquisition fair value $415.4M (10-Q); 75% serves the OMERS notes (in debt)", "src": zyme_10q},
    {"name": "TRELEGY 2026 sales milestone from Royalty Pharma ($100M, Theravance)", "kind": "marketed", "royalty": True,
     "peak": 1.0e8, "pos": 0.95, "yrs_left": 1, "rev": 1.0e8, "note": "Acquisition-date fair value $96.7M (10-Q)", "src": zyme_10q},
    {"name": "ZW191 (FRα ADC, platinum-resistant ovarian; Ph1 ORR 64.5% at 6.4 mg/kg)", "kind": "pipeline", "stage": "Phase 1", "y": 6,
     "ta": "Cancer gyn", "modality": "ADC", "peak": 8.0e8, "pos": 0.09,
     "odds_ev": [{"f": "mechanism_validated", "why": "FRα ADC mirvetuximab improved OS in PROC (MIRASOL Ph3)", "src": PM + "38055253/"},
                 {"f": "single_arm_only", "why": "Ph1 dose expansion, single-arm", "src": zyme_q3}],
     "note": "Wholly owned, partnering sought; judged peak"}])
P = root / "data/partners.json"; PJ = json.load(open(P))
PJ["ZYME"] = {"program": "Ziihera (zanidatamab)", "books_sales": "Jazz (US/EU/Japan); BeOne (Asia ex-Japan)", "terr": 0, "roy_in": 0.15,
    "milestones": 190000000, "src": "Q3 2026 release (Nov 9 2026)", "date": "2026-11-09",
    "why": "Jazz pays tiered 10-20% royalties (midpoint 15%), BeOne up to 19.5%; up to $190M of ex-US GEA regulatory milestones remain. The Royalty Pharma note is in debt."}
json.dump(PJ, open(P, "w"), ensure_ascii=False, indent=1)

for t in ("AMLX", "AVTX", "CLYM", "EBS", "GOSS", "IVVD", "MANE", "NRXP", "PRME", "SIGA", "TYRA", "ZYME"):
    R[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False)

T = root / "data/theses.json"; TJ = json.load(open(T))
if "AVTX" in TJ["theses"]:
    TJ["theses"]["AVTX"]["th_view"] = ("Abdakibart met its HS Ph2 primary endpoint at both doses (HiSCR75 ~42% vs 25.6% placebo) and the "
        "company trades below its {cash} of cash.")
json.dump(TJ, open(T, "w"), ensure_ascii=False, indent=1)
print("w2-o16 review applied")
