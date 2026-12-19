"""Dec 18 2026, wave 2 group o15: full review of ALXO AVIR CLLS DYN GNLX IVA MAIA NRIX PRLD SGP TVTX ZNTL.
Each name rebuilt from its latest SEC filings (Q3 2026 releases / 10-Q / 6-K, 8-Ks to Dec 18), then compared with ours.
Evidence for the odds framework is recorded in r.odds_ev / p.odds_ev (scripts/odds_framework.py turns it into pos).
Idempotent: every value is set absolutely; programs are replaced by name; catalysts matched by text."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pp = root / "data/partners.json"; PT = json.load(open(pp))
TODAY = "2026-12-18"

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def shares(t, fd_m, why):
    r = IX[t]
    if isinstance(r.get("inputs"), dict):
        r["inputs"]["fd_shares_m"] = round(fd_m, 4); r["inputs"]["date"] = TODAY; r["inputs"]["shares_note"] = why
    if r.get("price"): r["mc"] = r["price"] * fd_m * 1e6

def prog(t, name, **kw):
    r = IX[t]; P = [q for q in (r.get("programs") or []) if not str(q.get("name", "")).startswith(name)]
    P.append(dict(name=name, **kw)); r["programs"] = P

def cat(_t, match, **kw):
    for e in IX[_t].get("cat_sched") or []:
        if match in str(e.get("e", "")): e.update(kw)

def add_cat(t, e):
    S = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S): S.append(e)

def drop_cat(t, exact):
    IX[t]["cat_sched"] = [e for e in IX[t].get("cat_sched") or [] if e.get("e") != exact]

SEC = "https://www.sec.gov/Archives/edgar/data/"

# ---- ALXO ----------------------------------------------------------------------------------------------------------------
# Evorpacept is a SIRPa-Fc fusion protein, not a vaccine. ASPEN-06 (Nat Med 2026): ITT ORR 40.3% vs 26.6% met the
# difference objective but missed the 30% benchmark test; 65% vs 26% CD47-high is post hoc. Lead = ASPEN-09-Breast (HER2+ mBC):
# pool her2_mbc 15K US + 20K EU5 a year, not 170K. Shares: 129.27M common (Nov 9 cover) + 27.08M pre-funded warrants
# (13.72M in Q3 EPS + 13.35M Oct exchange) + Dec 8 13.22M shares + 32.25M PFW = 201.8M (we had 183.8M).
A = SEC + "1810182/"
setv("ALXO", modality="Antibody & protein", prevalence=15000, net_price=150000, peak_sales=400e6,
     peak_basis="HER2+ mBC 15K US+20K EU5/yr; ~10% x $150K US/$75K EU = ~$375M; gastric upside",
     cash_note="Sep 30 2026 $147.2M + ~$61M net Dec 8 offering ($65M gross at $1.43)",
     debt_note="term loan $9.7M (10-Q Sep 30 2026)",
     call_reason="Randomized ASPEN-06 beat control on ORR (40.3% vs 26.6% ITT; 65% vs 26% post-hoc CD47-high) but missed its benchmark test; HNSCC and CD47-class failures weigh. ASPEN-09-Breast topline 2H 2027; ALX2004 EGFR ADC 42% cORR (n=19).",
     catalyst="ASPEN-09-Breast Ph2 topline (~120 pts) 2H 2027; ALX2004 updated Ph1 data 2H 2027",
     odds_ev=[
       {"f": "rct_ph2_positive", "lr": 1.3, "why": "ASPEN-06 randomized Ph2: ORR 40.3% vs 26.6% ITT; benchmark test missed (p=0.09)", "src": "https://doi.org/10.1038/s41591-026-04700-3"},
       {"f": "prior_failure_same_drug", "lr": 0.6, "why": "Evorpacept + pembrolizumab failed ASPEN-03/-04 Ph2 in HNSCC (2025)", "src": "https://www.fiercebiotech.com/biotech/alx-oncology-doubles-down-lead-cd47-inhibitor-after-asset-fails-two-mid-stage-cancer-trials"},
       {"f": "class_failure", "why": "CD47 class: magrolimab Ph3 ENHANCE/ENHANCE-3 stopped for futility/deaths (Gilead 2023-24)", "src": "https://www.gilead.com/company/company-statements/2024/gilead-statement-on-discontinuation-of-phase-3-enhance-3-study-in-aml"}])
IX["ALXO"].pop("pos_override_why", None)
shares("ALXO", 201.8, "129.27M common (Nov 9) + 27.08M PFW + 13.22M shares + 32.25M PFW (Dec 8 8-K)")
prog("ALXO", "ALX2004 (EGFR ADC)", kind="pipeline", stage="Phase 1", modality="ADC & radioconjugate", peak=1.0e9, pos=0.04, y=5,
     note="Ph1 dose-esc: 42% cORR (8/19) at 4-6 mg/kg, all squamous (NSCLC/HNSCC/ESCC); dose optimization, update 2H27; ~50K 2L squamous pts/yr US+EU5 x 10% x $200K",
     odds_ev=[{"f": "single_arm_only", "why": "Ph1 dose escalation, 19 evaluable, open-label", "src": A + "000119312526490252/d182917dex991.htm"}])
cat("ALXO", "ASPEN-06 (gastric) data", out="ASPEN-06 Ph2 in Nature Medicine: ITT ORR 40.3% vs 26.6%; benchmark test missed; 65% vs 26% post-hoc CD47-high", src="https://doi.org/10.1038/s41591-026-04700-3")
add_cat("ALXO", {"t": "2H27", "e": "ALX2004 updated Ph1 data (dose optimization, 2L/3L squamous)", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up"})

# ---- AVIR ----------------------------------------------------------------------------------------------------------------
# Hercules facility: $65M drawn Nov 6 2026 (Q3 release) -> cash and debt both missing. HCV regimens net ~$20K a course, not $50K.
V = SEC + "1593899/000119312526453636/d177149dex991.htm"
setv("AVIR", cash=256.2e6, cash_note="Sep 30 2026 $191.2M + $65M Hercules draw Nov 6 2026 (Q3 release)",
     debt=65e6, debt_note="Hercules term loan $65M drawn Nov 6 2026, up to $200M facility",
     net_price=20000, peak_basis="~100K US HCV courses/yr; ~15% share x ~$20K net course = $300M (US-led)",
     odds_ev=[{"f": "pivotal_positive", "why": "C-BEYOND Ph3 (n=905) non-inferior to Epclusa: SVR 93.9% vs 94.8%; C-FORWARD early 2027", "src": V}])
IX["AVIR"].pop("pos_override_why", None)

# ---- CLLS ----------------------------------------------------------------------------------------------------------------
# Lead .HEAL-101 targets severe HTG (pool shtg ~3M US), not a 5.5K orphan pool; lasme-cel (UCART22) and eti-cel (UCART20x22)
# were discontinued Sep 14 2026, so their catalysts are closed.
C = SEC + "1627281/000117184326007410/exh_991.htm"
setv("CLLS", prevalence=3000000, net_price=200000, peak_sales=400e6,
     peak_basis="sHTG ~3M US (pool); one-time APOC3 edit ~$200K x ~2K pts/yr US+EU (judged)",
     cash_note="$149M incl. $2.3M restricted and $118.3M fixed-term deposits at Sep 30 2026 (Q3 release)",
     odds_ev=[{"f": "mechanism_validated", "lr": 1.5, "why": "APOC3 genetically validated; APOC3-lowering drugs (olezarsen, plozasiran) approved in FCS", "src": C},
              {"f": "novel_modality", "why": "First-in-human in vivo TALE base editor (LNP-mRNA); Chinese IIT not yet started", "src": C}])
IX["CLLS"].pop("pos_override_why", None)
cat("CLLS", "BALLI-01 (UCART22)", st="done", out="Discontinued: lasme-cel program exited Sep 14 2026", dd="2026-09-14", src=C)
cat("CLLS", "UCART20x22 (lymphoma) data", st="done", out="Discontinued: eti-cel program exited Sep 14 2026", dd="2026-09-14", src=C)
add_cat("CLLS", {"t": "1H28", "e": ".HEAL-201 (PCSK9 epigenetic editor) preliminary IIT data", "s": "2028-01-01", "d": "2028-06-30", "lab": "1H28", "p": 1, "st": "up"})

# ---- DYN -----------------------------------------------------------------------------------------------------------------
# The lead is z-rostudirsen for exon 51 DMD only (~13% of DMD: ~2K US); our $1.5B and 50K prevalence mixed in DM1 and
# the other exons. Split: exon 51 lead; z-basivarsen (DM1, REC topline Q1 2027, BLA Q3 2027) and the preclinical
# 44/45/53/55 programs as programs.
Y = SEC + "1818794/000181879426000013/dyn-ex99_1.htm"
setv("DYN", prevalence=2000, net_price=400000, peak_sales=800e6,
     drug="Z-rostudirsen (DYNE-251, exon 51) — TfR1-targeted antisense oligonucleotide (PMO); DM1 and other exons valued as programs",
     indication="Duchenne muscular dystrophy amenable to exon 51 skipping",
     peak_basis="Exon 51 ~13% of DMD: ~2K US + ~2.2K EU5; ~60% share x ~$400K US net (lower EU) = ~$800M",
     call_reason="BLA on Priority Review (PDUFA Jan 21 2027, accelerated approval on dystrophin 5.46% vs ~1% for eteplirsen); DM1 registrational topline Q1 2027; $1.1B cash.",
     odds_ev=[{"f": "mechanism_validated", "why": "Four exon-skipping PMOs approved on dystrophin under accelerated approval", "src": Y},
              {"f": "regulator_agreed", "why": "BLA accepted with Priority Review for accelerated approval (PDUFA Jan 21 2027)", "src": Y}])
IX["DYN"].pop("pos_override_why", None)
prog("DYN", "Z-basivarsen (DYNE-101, DM1; ASO)", kind="pipeline", stage="Phase 2/3", ta="Muscle", prevalence=40000, peak=1.5e9, pos=0.5, y=2,
     note="ACHIEVE REC topline Q1 2027 -> AA BLA Q3 2027, launch 1H28; HARMONIA Ph3 confirmatory; DM1 ~40K US+50K EU5, ~5K pts x ~$300K",
     odds_ev=[{"f": "rct_ph2_positive", "lr": 1.5, "why": "ACHIEVE MAD: vHOT -3.2 s vs +0.4 s placebo at 6 mo (pooled n=26, placebo n=14)", "src": SEC + "1818794/000181879426000009/dyn-ex99_1.htm"},
              {"f": "surrogate_risk", "why": "Accelerated approval sought on 6-month vHOT (myotonia), not function", "src": Y}])
prog("DYN", "DYNE-244/245/253/255 (DMD exons 44/45/53/55; ASO)", kind="pipeline", stage="Preclinical", ta="Muscle", prevalence=4000, peak=1.0e9, pos=0.15, y=5,
     note="Preclinical (NMSG 2026); ~24% of DMD (~3.6K US + 4K EU5) x ~40% x ~$350K",
     odds_ev=[{"f": "mechanism_validated", "why": "Exon 45/53 skippers approved; same FORCE delivery as the filed exon 51 drug", "src": Y}])
cat("DYN", "DM1 (DYNE-101) data", e="Z-basivarsen (DM1) ACHIEVE registrational cohort topline", t="Q1 2027", s="2027-01-01", d="2027-03-31", lab="1Q27", p=3)
add_cat("DYN", {"t": "Q3 2027", "e": "Z-basivarsen BLA submission (accelerated approval, DM1)", "s": "2027-07-01", "d": "2027-09-30", "lab": "3Q27", "p": 2, "st": "up"})

# ---- GNLX ----------------------------------------------------------------------------------------------------------------
# Olvi-Vec is an oncolytic vaccinia virus (regulated as a gene therapy), not a vaccine/microbiome product. Cash $10.4M +
# $5.1M ATM in Oct-Nov = $15.5M pro forma, runway into Q1 2027 with a going-concern doubt (10-Q). OnPrime topline timing:
# the 10-Q gives none, so our 2H26 guidance stays, unverified.
G = SEC + "1231457/000149315226052359/form10-q.htm"
setv("GNLX", modality="Gene therapy & editing", prevalence=12000, net_price=150000, peak_sales=350e6,
     peak_basis="PROC 12K US+15K EU5/yr (pool); ~12% x $150K US/$75K EU = ~$350M",
     cash=15.5e6, cash_note="$10.4M at Sep 30 2026 + $5.1M ATM Oct-Nov (10-Q pro forma $15.5M; runway into Q1 2027)",
     odds_ev=[{"f": "single_arm_only", "why": "VIRO-15 Ph2 nonrandomized (n=27); OnPrime Ph3 is the first randomized test", "src": "https://doi.org/10.1001/jamaoncol.2023.1007"},
              {"f": "financing_risk", "lr": 0.7, "why": "Going-concern doubt; $15.5M pro forma cash lasts into Q1 2027", "src": G}])
IX["GNLX"].pop("pos_override_why", None)
cat("GNLX", "Ph3 OnPrime/GOG-3076 topline", note="10-Q (Nov 16) gives no topline date; 2H26 guidance unverified")

# ---- IVA -----------------------------------------------------------------------------------------------------------------
# Cash was the Jun 30 figure (EUR166.1M + EUR73.0M deposits); Sep 30 is EUR193.2M (Q3 release) = ~$220M at the ~1.14 $/EUR
# implied by our prior figure. Odds: the Ph2b was robust, but the Ph3 histology reads were judged uninterpretable after a
# small team was unblinded, and funding past Q2 2027 depends on a tranche that needs a positive primary by Feb 15 2027.
I3 = SEC + "1756594/000117184326007656/exh_991.htm"; I8 = SEC + "1756594/000117184326007960/exh_991.htm"
setv("IVA", cash=220.2e6, cash_note="EUR193.2M at Sep 30 2026 (Q3 release) at ~1.14 $/EUR; runway to end-Q2 2027",
     debt_note="Jun 30 2026: debt EUR66.7M + royalty certificates EUR59.1M (H1 6-K); Q3 not reported",
     odds_ev=[{"f": "rct_ph2_positive", "why": "NATIVE Ph2b (n=247): fibrosis and resolution endpoints beat placebo (NEJM 2021)", "src": "https://doi.org/10.1056/NEJMoa2036205"},
              {"f": "surrogate_risk", "lr": 0.6, "why": "Dec 8 2026: NATiV3 biopsy reads 'cannot be reliably interpreted'; FDA re-read plan Q1 27", "src": I8},
              {"f": "high_placebo", "why": "MASH histology endpoints carry high placebo and reader variability", "src": I8},
              {"f": "financing_risk", "lr": 0.7, "why": "Cash to end-Q2 2027; EUR55M tranche C needs a positive primary by Feb 15 2027", "src": I3}],
     pos_override_why="Judged 15% (framework ~30%): reads found uninterpretable after unblinding suggest no robust separation; the catalog has no factor for this")
IX["IVA"]["pos"] = 0.15

# ---- MAIA ----------------------------------------------------------------------------------------------------------------
# THIO-104 is the pivotal Ph3 (stage text says Ph2/3). Evidence is single-arm DCR; post-IO NSCLC combination Ph3s have
# repeatedly failed. $50M ATM opened Dec 11 2026 on $21.3M cash.
M = SEC + "1878313/000149315226052720/ex99-1.htm"
setv("MAIA", cash=21.34e6, cash_note="$21.3M at Sep 30 2026 (10-Q); $50M Roth ATM from Dec 11 2026",
     odds_stage_override="p3",
     odds_ev=[{"f": "single_arm_only", "why": "THIO-101 open-label: DCR 88% (38/43); no randomized data yet", "src": M},
              {"f": "class_failure", "lr": 0.4, "why": "Post-ICI NSCLC IO-combination Ph3s failed OS vs docetaxel (e.g. SAPPHIRE)", "src": "https://doi.org/10.1016/j.annonc.2023.10.004"},
              {"f": "financing_risk", "lr": 0.85, "why": "$21.3M cash for a global Ph3; new $50M ATM", "src": SEC + "1878313/000149315226056480/form8-k.htm"}])
IX["MAIA"].pop("pos_override_why", None)

# ---- NRIX ----------------------------------------------------------------------------------------------------------------
# Bexobrutideg is an oral small-molecule degrader. Peak rebuilt from the r/r CLL pool (25K US + 30K EU5 a year).
N = SEC + "1549595/000154959526000061/ex991_nurixpressrelease202.htm"; NQ = SEC + "1549595/000154959526000048/nrix-20261013xexx991.htm"
setv("NRIX", modality="Small molecule", peak_sales=2.2e9,
     peak_basis="r/r CLL 25K US x 30% x $170K + 30K EU5 x 25% x $80K = ~$1.9B; other B-cell ~$0.3B",
     catalyst="CLL-201 pivotal single-arm data (timing not guided); CLL-306 Ph3 vs pirtobrutinib enrolling",
     val_note="Odds from the framework: BTK validated in CLL, efficacy so far single-arm (83% ORR, 18-mo PFS 54%, n=66-68). Peak ~$2.2B from the r/r CLL pool; Roche splits US 50/50.",
     call_reason="ASH 2026: 83% ORR and 54% 18-month PFS after covalent BTKi; Roche deal ($700M upfront) funds a Ph3 vs pirtobrutinib; cash $1.1B, runway into 2H 2029.",
     odds_ev=[{"f": "mechanism_validated", "why": "BTK targeting approved in CLL, incl. pirtobrutinib after covalent BTKi", "src": N},
              {"f": "single_arm_only", "why": "Efficacy from Ph1 single-arm (ORR 83%, n=66); CLL-306 randomized Ph3 just started", "src": N}])
IX["NRIX"].pop("pos_override_why", None)
cat("NRIX", "DAYBreak CLL-201 pivotal Ph2 data", st="und", t="not guided", lab="n.g.", note="Q3 FY26 release (Oct 12): enrolling, no data date")
cat("NRIX", "DAYBreak CLL-306 Ph3 (bexo vs pirtobrutinib) start", st="done", out="First patient dosed in CLL-306 (~620 pts)", dd="2026-08-04", src=NQ)
cat("NRIX", "Partnered degrader milestones", note="Sanofi ended SAR448272 (Nov 3) and STAT6 target (Dec 2): rights revert to Nurix")

# ---- PRLD ----------------------------------------------------------------------------------------------------------------
# PRT12396 is a small molecule under an Incyte option to ACQUIRE the program for $100M + up to $775M dev/reg milestones +
# single-digit royalties (10-Q) -> Prelude's economics are a royalty, not 100% of sales. Dec 17 offering: 6.25M shares +
# 2.5M PFW at $4, ~$33.7M net. No debt: the $17.6M was operating-lease liability. KAT6A degrader and PRT811 added.
P10 = SEC + "1678660/000119312526462062/prld-20260930.htm"; PQ = SEC + "1678660/000119312526462029/prld-ex99_1.htm"
setv("PRLD", modality="Small molecule",
     drug="PRT12396 — mutant-selective JAK2V617F JH2 inhibitor (Incyte option to acquire); KAT6A degrader and PRT811 valued as programs",
     peak_basis="PV 150K US (pool); ~7.5K pts x ~$150K = $1.1B product sales; Prelude gets ~5% royalty",
     cash=173.7e6, cash_note="Sep 30 2026 $140.0M + ~$33.7M net Dec 17 offering (8-K Dec 18)",
     debt=0.0, debt_note="no borrowings; $17.6M is operating-lease liability (10-Q)",
     call_reason="PRT12396 Ph1 enrolling under an Incyte option to buy it ($100M + milestones + single-digit royalty; decision Feb 2027); KAT6A degrader PoC 2H 2027; PRT811 + daraxonrasib trial 1H 2027.",
     odds_ev=[{"f": "mechanism_validated", "lr": 1.3, "why": "JAK2 inhibition approved in PV (ruxolitinib); mutant selectivity untested in humans", "src": PQ}])
IX["PRLD"].pop("pos_override_why", None)
shares("PRLD", 98.36 + 8.75, "prior FD 98.36M + 6.25M shares + 2.5M pre-funded warrants (Dec 17 offering)")
PT["PRLD"] = {"program": "PRT12396 (JAK2V617F)", "books_sales": "Incyte (if option exercised)", "terr": 0, "split": 0, "roy_in": 0.05,
              "dev_share": 0, "milestones": 875000000, "src": "10-Q Q3 2026 (Nov 16 2026), Note 9", "date": "2026-11-16",
              "why": "Incyte option (expires Feb 2027, +3 mo) to acquire the program for $100M + up to $775M dev/reg milestones + single-digit royalties (5% midpoint); if declined Prelude keeps it"}
prog("PRLD", "PRT13722 (KAT6A degrader)", kind="pipeline", stage="Phase 1", ta="Cancer GYN", prevalence=40000, peak=1.0e9, pos=0.07, y=6,
     note="Ph1 HR+/HER2- mBC started Q4 2026, PoC 2H27; Lilly supply deal; behind Pfizer's KAT6 inhibitor; ~40K 2L+ US x 10% x $150K + EU",
     odds_ev=[{"f": "mechanism_validated", "lr": 1.3, "why": "KAT6 inhibition clinically active in HR+ breast cancer (not yet approved)", "src": PQ}])
prog("PRLD", "PRT811 (PRMT5) + daraxonrasib", kind="pipeline", stage="Phase 1", ta="Cancer GI", prevalence=30000, peak=5.0e8, pos=0.05, y=7,
     note="IND Q1 2027, Ph1b/2 in KRAS-mut PDAC incl. MTAP-wt, data 2028; PRT811 mono Ph1 n=86; base rate, no efficacy data")
cat("PRLD", "PRT12396 (mutant-JAK2) Ph1 first PV data", st="und", t="not guided", lab="n.g.", note="Q3 release (Nov 16): enrolling, no data date")
cat("PRLD", "PRT13722 (KAT6A degrader) IND / Ph1", e="PRT13722 (KAT6A degrader) initial PoC data", t="2H27", s="2027-07-01", d="2027-12-31", lab="2H27", p=2)
add_cat("PRLD", {"t": "1Q27", "e": "PRT811 + daraxonrasib IND (PDAC)", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 1, "st": "up"})

# ---- SGP -----------------------------------------------------------------------------------------------------------------
S3 = SEC + "1778922/000177892226000055/exhibit991-8kprx111126.htm"; S4 = SEC + "1778922/000177892226000052/exhibit991-8kprx101926.htm"
setv("SGP", cash=202.8e6, cash_note="Sep 30 2026 $215.8M less ~$13M cash paid for AVS (IOL maker) in Oct 2026",
     catalyst="BIM-IOL Ph3 enrollment completes 2027; BIM-DRS first-in-human data 2027",
     odds_ev=[{"f": "mechanism_validated", "lr": 2.5, "why": "Bimatoprost approved for IOP (drops; Durysta implant); 505(b)(2) path", "src": S3},
              {"f": "single_arm_only", "why": "FIH (4-yr n=21) and Ph1/2 uncontrolled; two Ph3s enrolling", "src": S4}])
IX["SGP"].pop("pos_override_why", None)
add_cat("SGP", {"t": "2027", "e": "BIM-DRS (non-IOL ring) first-in-human safety/IOP data", "s": "2027-01-01", "d": "2027-12-31", "lab": "2027", "p": 1, "st": "up"})

# ---- TVTX ----------------------------------------------------------------------------------------------------------------
T3 = SEC + "1438533/000143853326000074/a2026q3_8-kxex991.htm"
setv("TVTX", net_price=115000,
     pos_comm_why="Q3 FILSPARI $200.2M (+120% y/y), 1,932 PSFs; $2.2B peak needs ~2.7x the $800M run-rate as APRIL/BAFF drugs arrive",
     val_note="Launch odds 75%: FILSPARI $800M run-rate (Q3 x4) with full IgAN and FSGS labels; $2.2B peak is ~18K patients at ~$115K. Thiola and pegtibatinase valued as programs.")
prog("TVTX", "Pegtibatinase (classical homocystinuria)", kind="pipeline", stage="Phase 3", ta="Metabolic protein", modality="Antibody & protein",
     prevalence=3500, peak=450e6, pos=0.55, y=2,
     note="HARMONY Ph3 (~70 pts) topline 2H27; ~3-4K HCU patients US+EU, ~1.5K treated x ~$300K",
     odds_ev=[{"f": "single_arm_only", "why": "Efficacy (tHcy lowering) from open-label Ph1/2 COMPOSE; HARMONY is the first controlled test", "src": T3}])
cat("TVTX", "Civorebrutinib US IND by YE26", note="CEO handover to Bradley Campbell in December (Q3 release); IND not yet announced")

# ---- ZNTL ----------------------------------------------------------------------------------------------------------------
# No borrowings: the $37.7M was lease liability (10-Q). The call is Watch, so the reason must not open with 'Long:'.
# DENALI Part 2 topline was listed twice.
Z = SEC + "1725160/000172516026000069/zntlq32026pressrelease.htm"
setv("ZNTL", debt=0.0, debt_note="no borrowings; ~$37M is lease liability (10-Q Sep 30 2026)",
     moa="WEE1 inhibitor; blocks G1/S and G2/M checkpoints in cells with replication stress (Cyclin E1 overexpression), forcing mitotic catastrophe; oral monotherapy in DENALI/ASPENOVA",
     call_reason="Azenosertib: 37% ORR and 15.9-month OS in Cyclin E1+ PROC (single-arm; 7.5 months in Cyclin E1-negative); DENALI topline 1H 2027 with AA path to be discussed with FDA; trades below its {cash} of cash.",
     val_note="Odds from the framework: biomarker-selected single-arm data, 2024 sepsis deaths and partial hold. Peak $700M: ~4K Cyclin E1+ PROC patients a year in the US/EU at ~$180K.",
     odds_ev=[{"f": "biomarker_selected", "why": "Cyclin E1 IHC selection: ORR 37.2% in Cyclin E1+ PROC (DENALI 1b)", "src": Z},
              {"f": "single_arm_only", "why": "DENALI is single-arm; ASPENOVA Ph3 vs chemo still enrolling", "src": Z},
              {"f": "safety_signal", "lr": 0.75, "why": "Two presumed-sepsis deaths led to FDA partial holds (Jun 2024)", "src": "https://www.fiercebiotech.com/biotech/zentalis-shares-drop-30-after-fda-places-wee1-drug-hold-over-two-sepsis-deaths"}])
IX["ZNTL"].pop("pos_override_why", None)
drop_cat("ZNTL", "Azenosertib DENALI Part 2 (Cyclin E1+ PROC) topline")
cat("ZNTL", "FDA clinical hold on azenosertib recently lifted", note="unverified: Q3 2026 release does not mention a hold; known partial holds were Jun 2024")

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(PT, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o15: reviewed ALXO AVIR CLLS DYN GNLX IVA MAIA NRIX PRLD SGP TVTX ZNTL")
