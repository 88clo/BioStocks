"""Dec 18 2026, wave 2 group o5: full review of Watch/Avoid names ACIU ARWR CAMP CTNM EWTX IMMX KZIA MNOV PALI REPL TARS VTVT.
Each name was rebuilt from its latest SEC filings (Q3 2026 releases, 10-Q/10-K/20-F, 8-K/6-K) before comparing with our inputs.
Evidence for the odds framework is recorded as r.odds_ev / p.odds_ev (scripts/odds_framework.py turns it into pos); names
with no citable evidence are set to the framework base rate. Idempotent: sets values, replaces programs and catalysts by name.
Sources:
  ACIU https://www.sec.gov/Archives/edgar/data/1651625/000165162526000027/aciu-ex99d1.htm (Q3)
       https://www.sec.gov/Archives/edgar/data/1651625/000095010326019074/dp258407_ex9901.htm (Kiniksa licence, Dec 10)
       https://www.sec.gov/Archives/edgar/data/1651625/000110465926090704/aciu-20260630xex99d1.htm (H1 report: shares, Takeda/J&J/Lilly)
  ARWR https://www.sec.gov/Archives/edgar/data/879407/000087940726000077/arwr-202611128kex991.htm (FY26)
       https://www.sec.gov/Archives/edgar/data/879407/000087940726000063/arwr-20261104.htm (refinancing)
       https://www.sec.gov/Archives/edgar/data/879407/000087940726000078/arwr-20260930.htm (10-K)
  CAMP https://www.sec.gov/Archives/edgar/data/1736730/000162828026071054/camp-20260930.htm (10-Q)
  CTNM https://www.sec.gov/Archives/edgar/data/1855175/000162828026069493/q3268kex991.htm ; BMS ALOFT-IPF (Oct 2026)
  EWTX https://www.sec.gov/Archives/edgar/data/1710072/000110465926122654/tm2628556d1_ex99-1.htm ; GRAND CANYON miss (STAT, Nov 3)
  IMMX https://www.sec.gov/Archives/edgar/data/1873835/000149315226044761/ex99-1.htm (interim) ; Q3 8-K Nov 12
  KZIA https://www.sec.gov/Archives/edgar/data/1075880/000119312526465487/d503086d20f.htm (20-F FY Jun 2026) ; 6-K Nov 19
  MNOV https://www.sec.gov/Archives/edgar/data/1226616/000119312526458562/mnov-20260930.htm
  PALI https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm
  REPL https://www.sec.gov/Archives/edgar/data/1737953/000110465926119354/tm2628395d1_ex99-1.htm
  TARS https://www.sec.gov/Archives/edgar/data/1819790/000181979026000074/exhibit991tarsus1132026.htm ; 10-Q Nov 3
  VTVT https://www.sec.gov/Archives/edgar/data/1641489/000164148926000035/vtvt-20260930xexx991pressr.htm"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
TODAY = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"
U = {
 "ACIU_Q3": SEC + "1651625/000165162526000027/aciu-ex99d1.htm",
 "ACIU_KNSA": SEC + "1651625/000095010326019074/dp258407_ex9901.htm",
 "ACIU_H1": SEC + "1651625/000110465926090704/aciu-20260630xex99d1.htm",
 "ARWR_FY": SEC + "879407/000087940726000077/arwr-202611128kex991.htm",
 "ARWR_REFI": SEC + "879407/000087940726000063/arwr-20261104.htm",
 "ARWR_10K": SEC + "879407/000087940726000078/arwr-20260930.htm",
 "CAMP_10Q": SEC + "1736730/000162828026071054/camp-20260930.htm",
 "CTNM_Q3": SEC + "1855175/000162828026069493/q3268kex991.htm",
 "BMS_ALOFT": "https://news.bms.com/news/details/2026/Bristol-Myers-Squibb-Announces-Phase-3-ALOFT-IPF-Trial-Evaluating-Admilparant-in-Adults-with-Idiopathic-Pulmonary-Fibrosis-Met-Primary-Endpoint/default.aspx",
 "EWTX_Q3": SEC + "1710072/000110465926122654/tm2628556d1_ex99-1.htm",
 "SEVA_FAIL": "https://www.statnews.com/2026/11/03/becker-muscular-dystrophy-servier-edgewise-sevasemten-fail/",
 "IMMX_INT": SEC + "1873835/000149315226044761/ex99-1.htm",
 "IMMX_Q3": SEC + "1873835/000149315226051402/ex99-1.htm",
 "KZIA_20F": SEC + "1075880/000119312526465487/d503086d20f.htm",
 "KZIA_NOV": SEC + "1075880/000119312526467777/d883129dex991.htm",
 "MNOV_10Q": SEC + "1226616/000119312526458562/mnov-20260930.htm",
 "PALI_Q3": SEC + "1357459/000135745926000025/pali-ex99_1.htm",
 "REPL_Q": SEC + "1737953/000110465926119354/tm2628395d1_ex99-1.htm",
 "TARS_Q3": SEC + "1819790/000181979026000074/exhibit991tarsus1132026.htm",
 "TARS_ALK": SEC + "1819790/000181979026000062/acquisitionannouncementf.htm",
 "VTVT_Q3": SEC + "1641489/000164148926000035/vtvt-20260930xexx991pressr.htm",
 "CINPANEMAB": "https://doi.org/10.1056/NEJMoa2203395",
 "APREMILAST_UC": "https://doi.org/10.1016/j.cgh.2019.12.032",
 "SIMPLICIT1": "https://doi.org/10.2337/dc20-2684",
 "SEQUOIA": "https://doi.org/10.1053/j.gastro.2024.06.028",
 "ELIPSE": "https://doi.org/10.1056/NEJMoa2004215",
 "CANTOS": "https://doi.org/10.1056/NEJMoa1707914",
 "CLARITY": "https://doi.org/10.1056/NEJMoa2212948",
}

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def prog(t, name, **kw):
    r = IX[t]; P = [q for q in (r.get("programs") or []) if not str(q.get("name", "")).startswith(name)]
    P.append(dict(name=name + kw.pop("tail", ""), **kw)); r["programs"] = P

def cat(t, match, **kw):
    for e in IX[t].get("cat_sched") or []:
        if match in str(e.get("e", "")): e.update(kw)

def drop_cat(t, match):
    IX[t]["cat_sched"] = [e for e in (IX[t].get("cat_sched") or []) if match not in str(e.get("e", ""))]

def add_cat(t, e):
    S = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S): S.append(e)

def shares(t, m):
    r = IX[t]; r.setdefault("inputs", {})["fd_shares_m"] = m; r["mc"] = r["price"] * m * 1e6

def ev(f, why, src, lr=None):
    e = {"f": f, "why": why[:100], "src": src}
    if lr is not None: e["lr"] = lr
    return e

# ---------------- ACIU ----------------
# Errors: (1) share count 67.3M -> 99.4M (H1 2026 report: 99.43M outstanding; weighted 102.0M) understated the market cap
# by a third; (2) cash used CHF 1.25/USD (CHF 73.9M -> $92.4M; the company's own rate is ~1.174 -> $86.8M) and missed the
# Dec 10 Kiniksa licence upfront (CHF 48M, ~$56.4M); (3) partnered programs were unvalued and ACI-19764 sat in the default
# pipeline as wholly owned. Lead odds: Ph2 neuro base x alpha-syn antibody failures x no approved active vaccine in CNS.
shares("ACIU", 99.43)
setv("ACIU", cash=143.2e6,
     cash_note="CHF 73.9M at 9/30/26 (~$86.8M at 1.174) + Kiniksa upfront CHF 48M (~$56.4M, Dec 2026); CHF 10.5M near-term milestones not counted",
     peak_basis="Early PD ~0.9M US+EU5 (~40% of 2.2M) x ~5% x $35K = $1.5B",
     odds_ev=[ev("class_failure", "alpha-syn antibodies missed Ph2 primaries: cinpanemab SPARK (stopped), prasinezumab PASADENA", U["CINPANEMAB"], 0.6),
              ev("novel_modality", "No active immunotherapy approved in neurodegeneration; ACI-7104 Part 1 shows antibodies, no efficacy", U["ACIU_Q3"], 0.85)],
     call_reason="VacSYn Part 1 showed safety and antibody response only, no efficacy; FDA feedback on Part 2 due early 2027. The Kiniksa NLRP3 deal (~$56M upfront, up to 10% royalties) extends cash; CEO search ongoing.",
     val_note="Odds ~7%: Ph2 neurology base, cut for alpha-syn antibody failures (cinpanemab, prasinezumab) and an unproven CNS vaccine. Partnered Takeda Abeta vaccine and Kiniksa NLRP3 valued as royalties.")
prog("ACIU", "ACI-19764", tail=" (KPL-630, NLRP3; licensed to Kiniksa)", peak=1.0e9, pos=0.12, y=6, stage="Phase 2", kind="pipeline",
     ta="Cardio", modality="Small molecule", prevalence=1000000,
     partner={"terr": 0, "roy_in": 0.08, "milestones": 2.5e8, "dev_share": 0, "books_sales": "Kiniksa"},
     odds_ev=[ev("mechanism_validated", "IL-1 pathway validated in CV (CANTOS canakinumab; ARCALYST in pericarditis); NLRP3 sits upstream", U["CANTOS"], 1.3)],
     note="Kiniksa Ph2 PoC in a CV indication; ACIU gets up to 10% royalty + up to CHF 638.5M milestones (~$250M pre-approval judged)")
prog("ACIU", "ACI-24.060", tail=" (anti-Abeta active vaccine, AD; Takeda option)", peak=2.0e9, pos=0.16, y=6, stage="Phase 2", kind="pipeline",
     ta="Neurodegeneration", modality="Vaccine & microbiome", prevalence=2000000,
     partner={"terr": 0, "roy_in": 0.16, "milestones": 3.0e8, "dev_share": 0, "books_sales": "Takeda (if option exercised)"},
     odds_ev=[ev("mechanism_validated", "Amyloid removal validated by lecanemab (Clarity AD) and donanemab approvals", U["CLARITY"], 1.5),
              ev("novel_modality", "Active Abeta vaccines never approved (AN1792 halted); ABATE adds an adjuvant cohort for weak titers", U["ACIU_H1"], 0.8)],
     note="ABATE Ph1b/2 (AD4 cohort dosing 2026); Takeda option: mid-to-high-teens royalties, up to ~$2.1B milestones (~$300M pre-approval judged)")
add_cat("ACIU", {"t": "Dec '26", "e": "ACI-19764 (KPL-630) NLRP3 licensed to Kiniksa", "s": "2026-12-10", "d": "2026-12-10", "lab": "Dec '26", "p": 4,
                 "st": "done", "dd": "2026-12-10", "out": "CHF 48M upfront + CHF 10.5M near-term + up to CHF 638.5M milestones, royalties up to 10%", "src": U["ACIU_KNSA"]})
cat("ACIU", "ACI-7104 antibody characterization", k=1)

# ---------------- ARWR ----------------
# Debt: the Nov 2 refinancing replaced a $195M carrying-value Sixth Street loan with a fully drawn $400M term loan, and the
# 0% 2032 converts are $700M face (we had the $683M carrying value). The $400M royalty liability is Royalty Pharma's claim
# on ALL olpasiran royalties from Amgen (non-recourse); we do not value that royalty, so it is left out of debt instead of
# being counted against nothing. Cash: $1,193M - $404M payoff + $400M new loan - $8M fees + $210M PRV (HSR pending).
# Programs: zodasiran (Ph3 HoFH, wholly owned) replaces the default ARO-ANG3 $1.5B; fazirsiran (Takeda Ph3, 50/50 US
# profit share + 20-25% ex-US royalties) was missing.
setv("ARWR", cash=1.39e9, debt=1.10e9, net_price=30000, treated=117000,
     cash_note="$1,193M at 9/30/26 - $404M Sixth Street payoff + $400M new term loan - $8M fees + $210M PRV sale (Dec 14, HSR pending)",
     debt_note="$400M term loan (SOFR+5.5%, 2031) + $700M 0% converts 2032; $400M olpasiran royalty liability excluded (non-recourse, paid by Amgen royalties we do not value)",
     peak_basis="sHTG ~3M US + ~3M EU5; ~2% (~117K) on an APOC3 drug x ~$30K net = $3.5B",
     pos_comm_why="Redemplo FCS run-rate small (~$26M); $3.5B needs sHTG approval (STAR, ~mid-2027) and share vs Ionis's Tryngolza")
prog("ARWR", "ARO-ANG3", tail=" (zodasiran, HoFH; YOSEMITE Ph3)", peak=3.0e8, pos=0.77, y=2, stage="Phase 3", kind="pipeline",
     ta="Metabolic lipid", modality="RNA (siRNA, ASO, mRNA)", prevalence=3300,
     odds_ev=[ev("mechanism_validated", "ANGPTL3 inhibition approved in HoFH (evinacumab, ELIPSE NEJM 2020)", U["ELIPSE"], 1.8)],
     note="YOSEMITE (n=70) completes mid-2027; ~1.3K US + ~2K EU HoFH; Evkeeza comparator; replaces the $1.5B default")
prog("ARWR", "Fazirsiran", tail=" (AATD liver disease; Takeda Ph3)", peak=1.0e9, pos=0.65, y=3, stage="Phase 3", kind="pipeline",
     ta="Liver", modality="RNA (siRNA, ASO, mRNA)", prevalence=100000,
     partner={"terr": 0.5, "split": 0.5, "roy_in": 0.22, "milestones": 2.0e8, "dev_share": 0.5, "books_sales": "Takeda (US 50/50 co-commercial)"},
     odds_ev=[ev("rct_ph2_positive", "SEQUOIA placebo-controlled Ph2: serum Z-AAT -61% to -94%, liver Z-AAT -93%", U["SEQUOIA"], 1.5),
              ev("surrogate_risk", "Approval rests on fibrosis/histology endpoints in a slow liver disease", U["ARWR_10K"], 0.8)],
     note="REDWOOD and other Takeda Ph3s ongoing; US 50/50 profit share, 20-25% ex-US royalties, up to $527.5M milestones")
add_cat("ARWR", {"t": "mid-27", "e": "Zodasiran YOSEMITE Ph3 completion (HoFH)", "s": "2027-04-01", "d": "2027-09-30", "lab": "mid-27", "p": 2, "st": "up"})

# ---------------- CAMP ----------------
# Lead inputs agree (cash $124.5M, 62.75M shares + 27.9M pre-funded warrants = 90.7M). The drug string lacked "ASO", so
# the framework treated an intrathecal ASO as an siRNA (x1.25 instead of x0.77). Default pipeline errors: CPS-001 is not in
# CAMP4's filings; CMP-001 (UCD) is shelved pending a partner (10-Q) but was valued as an active Ph1/2.
setv("CAMP", drug="CMP-002 — intrathecal ASO (regRNA-targeting, SYNGAP1 upregulation)", pos=0.09,
     peak_basis="~20K US+EU5 est., few diagnosed; ~2.4K treated x $250K IT ASO = $612M",
     val_note="Odds 9%: Ph1/2 neurology base for an ASO in a rare disease; no human data yet (first dosing guided by YE2026).")
prog("CAMP", "CPS-001", tail=" (not a CAMP4 program; absent from its 10-Q)", peak=0, pos=0, kind="excluded", note="registry match error")
prog("CAMP", "CMP-001", tail=" (urea cycle disorders; partner sought, no active trial)", peak=3.0e8, pos=0.03, y=7, stage="Phase 1/2", kind="pipeline",
     pos_override_why="Unfunded: CAMP4 is seeking a partner for CMP-001 (Q3 10-Q); no active trial", note="UCD ~2K US; shelved")

# ---------------- CTNM ----------------
# Call text error: LPA1 antagonism is clinically validated in IPF: BMS's admilparant met the ALOFT-IPF Ph3 primary FVC
# endpoint (60 mg; 120 mg missed) in Oct 2026. PIPE-307 (J&J) missed its MDD Ph2 (Sep 2026); not valued.
setv("CTNM",
     odds_ev=[ev("mechanism_validated", "LPA1 antagonist admilparant met ALOFT-IPF Ph3 primary FVC endpoint at 60 mg (120 mg missed)", U["BMS_ALOFT"], 1.6)],
     call_reason="LPA1 is now validated in IPF (BMS admilparant Ph3 positive at 60 mg), which raises PIPE-791's odds but puts it years behind BMS; PROPEL-IPF (n=324) reads out in 2028. J&J's PIPE-307 missed in MDD.",
     val_note="Odds ~25%: Ph2 respiratory base, raised for the class Ph3 win; peak $1.75B assumes third-to-market behind nintedanib/pirfenidone and admilparant.")
cat("CTNM", "PROPEL-IPF", src=U["CTNM_Q3"])

# ---------------- EWTX ----------------
# Sevasemten was sold to Servier ($1.396B upfront) and then failed GRAND CANYON (Nov 3), so the up-to-$1.1B milestones are
# near-worthless; the default pipeline still valued EDG-5506 (sevasemten) as an Edgewise Ph2. Lead odds: EOP2 done and the
# Ph3 protocol agreed (Nov 2026), start guided YE2026 and fully funded, so the Ph3 base applies; open-label Ph2 only.
setv("EWTX", odds_stage_override="p3",
     odds_ev=[ev("mechanism_validated", "Sarcomere-targeted HCM therapy validated (mavacamten, aficamten); EDG-7500 binds RLC, a new site", U["EWTX_Q3"], 1.5),
              ev("single_arm_only", "CIRRUS-HCM is open-label (n=53, 12 wk); no placebo-controlled data yet", U["EWTX_Q3"])],
     call_reason="EDG-7500 is now the sole value driver: sevasemten was sold to Servier for $1.4B upfront and then failed GRAND CANYON, so milestones are near-worthless. Cash $1.74B (~36% of cap); Ph3 start by YE2026 after an EOP2 agreement.",
     val_note="Odds ~50%: Ph3 cardiovascular base (EOP2 done, Ph3 funded), validated sarcomere biology, cut for open-label-only data.")
prog("EWTX", "EDG-5506", tail=" (sevasemten; sold to Servier Jul 2026, Becker Ph3 failed)", peak=0, pos=0, kind="excluded",
     note="Sold; GRAND CANYON missed Nov 3 2026; $1.1B contingent milestones near-worthless", src=U["SEVA_FAIL"])

# ---------------- IMMX ----------------
# NEXICART-2 is the registrational single-arm trial (n=45 fully enrolled; IRC CR 40/45 at the Sep 29 interim), BLA mid-2027,
# so the stage is effectively pivotal and yrs to approval ~2, not 4. Cash $340.9M includes the Sep 30 raise; 83.8M shares.
setv("IMMX", yrs_appr=2, odds_stage_override="p3",
     odds_ev=[ev("pivotal_positive", "Registrational NEXICART-2 interim: IRC-assessed CR 40/45 (89%), no relapses in responders", U["IMMX_INT"], 3),
              ev("single_arm_only", "Single-arm; AL approvals so far rested on randomized data (ANDROMEDA)", U["IMMX_INT"], 0.7),
              ev("cmc_risk", "First autologous CAR-T BLA for a small company; tech-ops lead hired Nov 2026", U["IMMX_Q3"], 0.85)],
     val_note="Odds ~65%: pivotal-stage base for a cell therapy, positive interim of the registrational trial, cut for single-arm design and CAR-T manufacturing; peak ~$500M one-time.")

# ---------------- KZIA ----------------
# Errors: (1) cash was the 6/30 A$61.2M (~$40.4M) without the Aug 2026 offering (~$37M net) and the $2M Sovargen milestone;
# (2) the lead was valued at the Ph2/3 (GBM-AGILE) stage although the TNBC indication is a Ph1b with 6 evaluable patients;
# GBM-AGILE missed its primary OS analysis and FDA said the data do not support an NDA (20-F). GBM valued separately.
setv("KZIA", cash=79.4e6, odds_stage_override="p12", prevalence=30000, net_price=100000, treated=3000, peak_sales=3.0e8,
     cash_note="A$61.2M (~$40.4M) at 6/30/26 + Aug 2026 offering ~$37M net + $2M Sovargen milestone; FY26 burn ~A$21M; ~$80M more only via milestone warrants",
     peak_basis="1L mTNBC ~30K US+EU5; ~10% (~3K) x ~$100K per course = $300M",
     odds_ev=[ev("single_arm_only", "TNBC Ph1b: 6 evaluable patients, open-label (ORR 83%)", U["KZIA_NOV"]),
              ev("prior_failure_same_drug", "GBM-AGILE primary OS not met (14.8 vs 13.8 mo); FDA: not sufficient for an NDA", U["KZIA_20F"], 0.7)],
     call_reason="Paxalisib's breast-cancer case rests on 6 evaluable TNBC patients (Ph1b); the GBM-AGILE primary missed and FDA wants more before an NDA. Stage IV TNBC data 2H 2027, HR+ 1H 2028.",
     val_note="Odds ~4%: Ph1/2 oncology base, cut for single-arm micro-cohort and the GBM-AGILE miss; GBM valued separately as an unfunded Ph3 option.")
prog("KZIA", "Paxalisib in glioblastoma", tail=" (newly diagnosed unmethylated; Ph3 unfunded)", peak=2.4e8, pos=0.1, y=6, stage="Phase 2", kind="pipeline",
     ta="Cancer CNS", modality="Small molecule", prevalence=27000,
     odds_ev=[ev("rct_ph2_positive", "GBM-AGILE NDU secondary OS 15.5 vs 11.9 mo (concurrent control); primary missed", U["KZIA_20F"], 1.2),
              ev("financing_risk", "FDA wants more data; no Ph3 funded", U["KZIA_20F"], 0.8)],
     note="~16K ndU GBM US+EU5 x 15% x ~$100K")
for e in IX["KZIA"].get("cat_sched") or []: e.pop("k", None)
add_cat("KZIA", {"t": "2H27", "e": "Stage IV TNBC paxalisib data readout (milestone-warrant trigger)", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": U["KZIA_NOV"]})
cat("KZIA", "Stage IV TNBC paxalisib data readout", k=1)
add_cat("KZIA", {"t": "1H28", "e": "HR+/HER2- paxalisib data readout", "s": "2028-01-01", "d": "2028-06-30", "lab": "1H28", "p": 2, "st": "up", "src": U["KZIA_NOV"]})
k = TH["theses"].setdefault("KZIA", {})
k["th_view"] = "Avoid: paxalisib's breast-cancer case rests on 6 evaluable TNBC patients and its GBM registrational trial missed; the price implies far higher odds than the evidence."
k["th_cat"] = "Stage IV TNBC readout (2H 2027). We would revisit if responses hold in the expanded cohort with a control-like benchmark."

# ---------------- MNOV ----------------
# Inputs agree (cash $29.3M, 51.2M shares, no debt). No citable efficacy evidence for ibudilast in ALS: base rate.
setv("MNOV", pos=0.16,
     val_note="Odds 16%: Ph2 neurology base for a rare disease; no controlled efficacy data yet. COMBAT-ALS topline guided by YE2026, not reported as of Dec 17.")

# ---------------- PALI ----------------
setv("PALI",
     peak_basis="~1M mod-severe UC US+EU5; ~2.7% (~27K) x ~$60K net = $1.6B (FSCD upside)",
     odds_ev=[ev("mechanism_validated", "Oral PDE4 apremilast beat placebo on UC remission in a randomized Ph2 (31.6% vs 12.1%)", U["APREMILAST_UC"], 1.3)],
     val_note="Odds ~23%: Ph2 autoimmune base, raised modestly because PDE4 inhibition worked in a randomized UC trial; PALI-2108's own data are n=5 open-label.",
     call_reason="ASCENTRA-UC (n=204, two doses vs placebo) dosed its first patient Oct 27; topline Q4 2027. PDE4 has randomized UC support (apremilast), but PALI-2108's own efficacy data are open-label in 5 patients.")
cat("PALI", "ASCENTRA-UC Ph2 start", st="done", dd="2026-10-27", out="First patient dosed in Ph2b ASCENTRA-UC (n~204)", src=U["PALI_Q3"])
add_cat("PALI", {"t": "1Q28", "e": "ASCENTRA-CD Ph2a open-label readout (Crohn's)", "s": "2028-01-01", "d": "2028-03-31", "lab": "1Q28", "p": 1, "st": "up", "src": U["PALI_Q3"]})

# ---------------- REPL ----------------
# Lead inputs agree (cash $307.8M, Hercules $99.8M, 94.8M shares + pre-funded). The default pipeline listed "RP1" (the lead
# itself, Tudriqev) as a second Ph2 asset at an oncology-median peak: removed.
setv("REPL", pos_comm_why="Launched Oct 6 2026 (>15 institutions, NCCN 2A, payer coverage); $696M needs ~6K post-PD-1 patients a year; no sales reported yet")
prog("REPL", "RP1, intra-tumoral", tail=" (duplicate of the lead TUDRIQEV)", peak=0, pos=0, kind="excluded", note="the lead itself")

# ---------------- TARS ----------------
# Approved lead had no launch odds (pos_comm) or reason. Q3 $194.6M (+64%), refills ~20%, no competitor: 0.7.
# Alkeus (gildeuretinol, Stargardt Ph3) and iRenix (IRX-101) acquisitions closed in Q3; defaults priced both at generic
# therapy-area peaks (~$1.1-1.2B) with base Ph3 odds. Gildeuretinol: ~36K diagnosed US; IRX-101 is a procedural antiseptic.
setv("TARS", pos_comm=0.7,
     pos_comm_why="XDEMVY $195M in Q3 (+64% y/y, ~$780M run-rate), refills ~20%, no competitor; $2B needs ~2.5x from here",
     debt_note="$72.9M Pharmakon term loan; Alkeus regulatory-milestone contingent consideration $85.7M (fair value) not counted")
prog("TARS", "Gildeuretinol", tail=" (Stargardt disease; Northstar Ph3, ex-Alkeus)", peak=8.0e8, pos=0.44, y=4, stage="Phase 3", kind="pipeline",
     ta="Eye", modality="Small molecule", prevalence=36000,
     odds_ev=[ev("rct_ph2_positive", "TEASE: 29.5% slower atrophic lesion growth vs placebo + natural history (p<0.001)", U["TARS_ALK"], 1.3),
              ev("surrogate_risk", "Lesion-growth endpoint in a slow disease; vision benefit unproven", U["TARS_ALK"], 0.85),
              ev("class_failure", "Visual-cycle modulator emixustat failed its Stargardt Ph3 (SeaSTAR)", "https://doi.org/10.3390/ijms26147006", 0.75)],
     note="~36K diagnosed US + EU; ~10% on oral therapy x ~$100K; topline 2029")
prog("TARS", "IRX-101", tail=" (ocular antiseptic for intravitreal injections; ex-iRenix)", peak=1.5e8, pos=0.47, y=3, stage="Phase 3", kind="pipeline",
     ta="Eye", modality="Small molecule", prevalence=30000000,
     pos_override_why="Ph3 ophthalmology base rate (no efficacy evidence recorded); Ph3 Comfort starts 1H 2027",
     note="~7M+ US intravitreal injections/yr x low per-use price; replaces the $1.2B default")
add_cat("TARS", {"t": "2029", "e": "Gildeuretinol Northstar Ph3 topline (Stargardt)", "s": "2029-01-01", "d": "2029-12-31", "lab": "2029", "p": 1, "st": "up", "src": U["TARS_Q3"]})
add_cat("TARS", {"t": "1H27", "e": "IRX-101 Ph3 Comfort initiation", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": U["TARS_Q3"]})

# ---------------- VTVT ----------------
# Cadisegliatin is a liver-selective glucokinase activator (glucose metabolism), not an immune therapy: ta 'Immuno gland'
# applied autoimmune base rates. Cash $77.2M, 12.4M shares incl. pre-funded (Q3 EPS -$0.94 on $11.6M) agree.
setv("VTVT", ta="Metabolic",
     odds_ev=[ev("rct_ph2_positive", "SimpliciT1 RCT: HbA1c -0.21% vs placebo and 40% fewer symptomatic hypos (n=85, part 2)", U["SIMPLICIT1"], 1.5),
              ev("small_effect", "Glycemic effect is small; CATT1 (n=166, 6 mo) is small for a chronic adjunct safety database", U["VTVT_Q3"], 0.8)],
     call_reason="CATT1 (n=166, 6 months, primary level 2/3 hypoglycemia) is fully enrolled; topline mid-2027. Ph2 RCTs cut hypoglycemia without ketosis, but the effect is small and oral T1D adjuncts have a hard regulatory history.",
     val_note="Odds ~60%: Ph3 metabolic base, raised for randomized Ph2 hypoglycemia benefit, cut for small effects and a small safety database; peak $500M.")
cat("VTVT", "Ph2a hybrid closed-loop", st="done", dd="2026-10-27", out="First participant randomized in Hybrid CATT1 Ph2a", src=U["VTVT_Q3"])
v = TH["theses"].setdefault("VTVT", {})
v["th_view"] = "Cadisegliatin's Ph3 CATT1 reads out mid-2027; randomized Ph2 data cut hypoglycemia, but the price implies near-certain approval for a small-effect T1D adjunct."
v.pop("th_miss", None)

for t in "ACIU ARWR CAMP CTNM EWTX IMMX KZIA MNOV PALI REPL TARS VTVT".split():
    IX[t]["inputs_reviewed"] = TODAY

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-o5 review applied: 12 names")
