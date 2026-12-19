"""Dec 18 2026, wave 2 full review (group o10): ADCT ATRA CGEN DFTX FTH INO LQDA NBIX PGEN RXRX TNYA XENE.
Each name was rebuilt from its Q3 2026 release / 10-Q / later 8-Ks first, then compared with our inputs; only real, sourced
errors are changed. Evidence for the odds framework is recorded as odds_ev (leads not yet approved and judged programs);
approved leads get a judged pos_comm with pos_comm_why. Idempotent: values are set, catalysts matched by text, programs by
name prefix, partners.json only gets the ATRA key. Run scripts/odds_framework.py afterwards.
Sources (SEC EDGAR unless noted):
  ADCT Q3 https://www.sec.gov/Archives/edgar/data/1771910/000162828026071899/adct-20260930pressrelease.htm
       restructuring https://www.sec.gov/Archives/edgar/data/1771910/000095010326015465/dp254756_ex9901.htm
       ASH Dec 14 2026 https://finviz.com/news/433285/adc-therapeutics-highlights-updated-lotis-7-results-in-relapsed-or-refractory-large-b-cell-lymphoma-and-zynlonta-monotherapy-data-in-marginal-zone-lymphoma-at-ash
  ATRA Q3 https://www.sec.gov/Archives/edgar/data/1604464/000110465926125171/ ; 10-Q https://www.sec.gov/Archives/edgar/data/1604464/000110465926125192/tmb-20260930x10q.htm
  CGEN Q3 6-K https://www.sec.gov/Archives/edgar/data/1119774/000117891326005086/ ; MAIA NCT06888921 (Phase 1/2)
  DFTX Q3 https://www.sec.gov/Archives/edgar/data/1813814/000119312526453595/
  FTH  Q3 https://www.sec.gov/Archives/edgar/data/1829802/000119312526444410/ ; PIK-201 https://www.sec.gov/Archives/edgar/data/1829802/000119312526452643/
  INO  Q3 https://www.sec.gov/Archives/edgar/data/1055726/000105572626000030/ ; approval https://www.sec.gov/Archives/edgar/data/1055726/000119312526442648/
  LQDA Q3 https://www.sec.gov/Archives/edgar/data/1819576/000110465926124770/ ; 10-Q https://www.sec.gov/Archives/edgar/data/1819576/000110465926124752/lqda-20260930x10q.htm
  NBIX Q3 https://www.sec.gov/Archives/edgar/data/914475/000091447526000053/q3-2026xearningsrelease.htm
  PGEN Q3 https://www.sec.gov/Archives/edgar/data/1356090/000095010326016970/
  RXRX Q3 https://www.sec.gov/Archives/edgar/data/1601830/000160183026000144/exhibit991-q0326.htm
  TNYA Q3 https://www.sec.gov/Archives/edgar/data/1858848/000119312526447273/ ; Dec 11 https://www.sec.gov/Archives/edgar/data/1858848/000119312526494515/ ; Dec 17 https://www.sec.gov/Archives/edgar/data/1858848/000119312526500388/
  XENE Q3 https://www.sec.gov/Archives/edgar/data/1582313/000119312526453521/ ; X-NOVA2 https://www.sec.gov/Archives/edgar/data/1582313/000119312526498652/"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"
E = "https://www.sec.gov/Archives/edgar/data/"
S = dict(
    ADCT_Q3=E + "1771910/000162828026071899/adct-20260930pressrelease.htm",
    ADCT_RS=E + "1771910/000095010326015465/dp254756_ex9901.htm",
    ADCT_ASH="https://finviz.com/news/433285/adc-therapeutics-highlights-updated-lotis-7-results-in-relapsed-or-refractory-large-b-cell-lymphoma-and-zynlonta-monotherapy-data-in-marginal-zone-lymphoma-at-ash",
    ATRA_Q3=E + "1604464/000110465926125171/", ATRA_10Q=E + "1604464/000110465926125192/tmb-20260930x10q.htm",
    ATRA_CRL=E + "1604464/000119312526010342/", ATRA_TYPEA=E + "1604464/000119312526210413/",
    CGEN_Q3=E + "1119774/000117891326005086/", CGEN_P1="https://clinicaltrials.gov/study/NCT03667716",
    DFTX_Q3=E + "1813814/000119312526453595/", DFTX_EMERGE=E + "1813814/000110465926076091/",
    FTH_Q3=E + "1829802/000119312526444410/", FTH_TOP=E + "1829802/000119312526452643/",
    INO_Q3=E + "1055726/000105572626000030/", INO_APPR=E + "1055726/000119312526442648/",
    LQDA_Q3=E + "1819576/000110465926124770/", LQDA_10Q=E + "1819576/000110465926124752/lqda-20260930x10q.htm",
    NBIX_Q3=E + "914475/000091447526000053/q3-2026xearningsrelease.htm", NBIX_OSA=E + "914475/000091447525000006/",
    NBIX_568=E + "914475/000091447524000199/",
    PGEN_Q3=E + "1356090/000095010326016970/",
    RXRX_Q3=E + "1601830/000160183026000144/exhibit991-q0326.htm",
    TNYA_Q3=E + "1858848/000119312526447273/", TNYA_RS=E + "1858848/000119312526494515/", TNYA_HOLD=E + "1858848/000119312525315951/",
    XENE_Q3=E + "1582313/000119312526453521/", XENE_TOLE2=E + "1582313/000119312526097577/",
    XENE_NOVA2=E + "1582313/000119312526498652/", XENE_NOVA=E + "1582313/000095017023066032/",
)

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
    L = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in L): L.append(e)

def ev(f, why, src, lr=None):
    d = {"f": f, "why": why[:100], "src": src}
    if lr is not None: d["lr"] = lr
    return d

# ---------------- ADCT (approved; Zynlonta 3L+ LBCL) ----------------
# Cash: our $205.8M added the gross PIPE and the gross loan prepayment; the company's pro forma is ~$196M ($189.2M + $76.3M net
# PIPE - $69.6M prepayment incl. fees). Debt: $50.0M loan + $303.5M HCR deferred royalty obligation (Sep 30 balance sheet).
# ASH (Dec 14): LOTIS-7 n=100 ORR 89% / CR 75%, 12-mo DoCR 82%; MZL IIT ORR 93.5%; LOTIS-5 grade-5 TEAEs 13.2% vs 4.6%.
setv("ADCT", cash=196.0e6, cash_note="Sep 30 $189.2M; pro forma ~$196M after the Oct PIPE ($76.3M net) and $69.6M loan prepayment",
     debt=353.5e6, debt_note="$50.0M Blue Owl term loan (bullet Aug 2029) + $303.5M HCR deferred royalty obligation (Sep 30)",
     pos_comm=0.3,
     pos_comm_why="Zynlonta ~$84M/yr (+17% y/y); the $0.38B peak needs LOTIS-7 + glofitamab (n=100: ORR 89%, CR 75%) via compendia and a Ph3, "
                  "plus MZL (ORR 93.5%); LOTIS-5's grade-5 excess (13.2% vs 4.6%) clouds the 2L label and 3L verification",
     peak_basis="2L+ LBCL with glofitamab + MZL: ~2,240 US patients x $170K = $0.38B (judged)",
     catalyst="LOTIS-7 compendia submission Q1 2027; Ph3 (Zynlonta + glofitamab) protocol alignment with FDA",
     call_reason="LOTIS-7 with glofitamab (89% ORR, 75% CR, n=100) and MZL data at ASH open a compendia path in 2027, but LOTIS-5's "
                 "excess grade-5 events (13.2% vs 4.6%) leave the 2L label and the 3L verification in doubt; ~$354M of loan and HCR "
                 "royalty debt against a {cap} cap.",
     val_note="Oct 2026 restructuring: $86.6M PIPE, loan cut to $50M; the $303.5M HCR royalty obligation remains (counted as debt).")
cat("ADCT", "LOTIS-5 full Ph3 and LOTIS-7 updated Ph1b", st="done", dd="2026-12-14", src=S["ADCT_ASH"],
    out="LOTIS-7 n=100 ORR 89%/CR 75%, 12-mo DoCR 82%; LOTIS-5 grade-5 TEAEs 13.2% vs 4.6%; MZL ORR 93.5%")
drop_cat("ADCT", "LOTIS-7 (Zynlonta"); drop_cat("ADCT", "glofitamab) data at ASH (DLBCL)")
for e in [dict(t="Q1 2027", e="LOTIS-7 compendia submission Q1 2027; Ph3 (Zynlonta + glofitamab) protocol alignment with FDA", k=1,
               s="2027-01-01", d="2027-03-31", lab="1Q27", p=3, st="up"),
          dict(t="1H27", e="MZL Breakthrough Therapy submission (Zynlonta monotherapy)", s="2027-01-01", d="2027-06-30", lab="1H27", p=2, st="up"),
          dict(t="2027", e="Japan MAA decision (Tanabe / Nippon Shinyaku, 3L+ DLBCL)", s="2027-01-01", d="2027-12-31", lab="2027", p=1, st="up")]:
    add_cat("ADCT", e)
for e in IX["ADCT"]["cat_sched"]:
    if e.get("k") and "compendia" not in e.get("e", ""): e.pop("k", None)

# ---------------- ATRA (tab-cel, Filed; PDUFA Mar 31 2027) ----------------
# ATA3219 and all CAR T work were discontinued in March 2025 (10-Q), so the lupus program and its 2027 catalyst were wrong.
# Atara does not sell tab-cel: Pierre Fabre holds the BLA and worldwide rights; Atara receives a $31M approval milestone and
# "significant double-digit" tiered royalties (EU royalties go largely to HCRx until its cap) -> partners.json ATRA.
setv("ATRA", drug="Tab-cel (EBVALLO) — EBV-specific allogeneic T-cells (partnered with Pierre Fabre)",
     indication="EBV+ post-transplant lymphoproliferative disease (PTLD)",
     debt_note="HCRx liability for sold Ebvallo royalties/milestones: $1.1M current + $39.6M long-term (Sep 30)",
     cash_note="Sep 30 $9.9M; runway into mid-2027; $31M milestone due from Pierre Fabre on approval",
     peak_basis="US r/r EBV+ PTLD ~1,000/yr; ~180 treated x $300K = $54M product sales (Pierre Fabre books; Atara ~20% royalty)",
     call_reason="Tab-cel's resubmission (PDUFA Mar 31 2027) follows two CRLs; Pierre Fabre sells it and Atara gets royalties plus a $31M "
                 "approval milestone, but holds only {cash} with runway to mid-2027 and ~$41M owed to HCRx.",
     odds_ev=[ev("prior_failure_same_drug", "Two CRLs: Jan 2025 (third-party GMP) and Jan 2026 (ALLELE adequacy)", S["ATRA_CRL"], 0.4),
              ev("single_arm_only", "ALLELE is a single-arm study vs historical control", S["ATRA_TYPEA"]),
              ev("regulator_agreed", "May 2026 Type A: FDA agreed a prespecified single-arm + historical control can be adequate", S["ATRA_TYPEA"])])
drop_cat("ATRA", "ATA3219")
cat("ATRA", "Tab-cel (EBVALLO) BLA resubmission", st="done", dd="2026-10-14", src=S["ATRA_Q3"],
    out="Resubmitted by Pierre Fabre; accepted as Class 2, PDUFA Mar 31 2027")
for e in IX["ATRA"]["cat_sched"]:
    if "Jan 2026 (occurred)" in str(e.get("t", "")): e.update(st="done")
PJ = root / "data/partners.json"; PA = json.load(open(PJ))
PA["ATRA"] = {"program": "Tab-cel (Ebvallo)", "books_sales": "Pierre Fabre", "terr": 0, "roy_in": 0.2, "dev_share": 0, "milestones": 31000000,
              "src": "10-Q Q3 2026 (Nov 10 2026)", "date": "2026-11-10",
              "why": "Pierre Fabre holds worldwide rights and the BLA and pays all costs; Atara gets 'significant double-digit' tiered US royalties "
                     "(~25% judged, ~20% net of mid-single-digit MSK royalties) and $31M on approval; EU royalties go to HCRx (debt)."}
json.dump(PA, open(PJ, "w"), ensure_ascii=False, indent=1)

# ---------------- CGEN (COM701, MAIA-ovarian) ----------------
# MAIA-ovarian is a Phase 1/2 (NCT06888921), 62 patients 2:1 vs placebo, results by end-Q1 2027. Our rilvegostomig text claimed
# "positive OS data already reported in biliary tract cancer (16.8mo)": wrong - ARTEMIDE-Biliary01 Ph3 reads out H2 2027; the
# Sept 2026 OS was Ph2 ARTEMIDE-01 in NSCLC vs historical controls. Rilvegostomig royalties (up to mid-single-digit) were not valued.
setv("CGEN", stage="Phase 1/2",
     call_reason="MAIA-ovarian (Ph1/2, 62 patients 2:1 vs placebo, maintenance in relapsed platinum-sensitive ovarian cancer) reads out by "
                 "end-Q1 2027; COM701's prior efficacy is single-arm. Rilvegostomig royalties from AstraZeneca (Ph3 biliary H2 2027) are a second lever.",
     odds_ev=[ev("single_arm_only", "All COM701 efficacy to date is from single-arm Ph1 cohorts (NCT03667716)", S["CGEN_P1"])])
cat("CGEN", "Rilvegostomig (AstraZeneca-partnered", e="Rilvegostomig (AstraZeneca PD-1/TIGIT bispecific from COM902): 12 Ph3s; ARTEMIDE-Biliary01 Ph3 high-level results H2 2027", st="up",
    s="2027-07-01", d="2027-12-31", lab="2H27", p=2)
prog("CGEN", "Rilvegostomig royalties", tail=" (AstraZeneca PD-1/TIGIT, Ph3)", peak=3.0e9, pos=0.25, y=3, stage="Phase 3", kind="pipeline",
     ta="Cancer lung", modality="Antibody & protein",
     partner={"books_sales": "AstraZeneca", "terr": 0, "roy_in": 0.03, "dev_share": 0, "src": S["CGEN_Q3"],
              "why": "Up to mid-single-digit tiered royalties (~3% judged) + up to $195M regulatory/commercial milestones (not credited)"},
     odds_ev=[ev("class_failure", "Anti-TIGIT Ph3s failed (Roche tiragolumab SKYSCRAPER-01, Merck vibostolimab KeyVibe) 2024-25", "Roche / Merck releases 2024-2025"),
              ev("rct_ph2_positive", "AZ ARTEMIDE-01 Ph2 1L PD-L1+ NSCLC OS favorable vs historical (Sep 2026)", S["CGEN_Q3"], 1.2)],
     note="Product peak judged ~$3B if Ph3s succeed; Compugen's royalty ~3% (partial Ligand monetization unverified)")

# ---------------- DFTX (DT120 / LSD, GAD; NDA 1H 2027) ----------------
setv("DFTX",
     odds_ev=[ev("pivotal_positive", "Two positive GAD Ph3s (Voyage HAM-A -5.4, Panorama -5.1; p<0.0001) + Emerge MDD Ph3", S["DFTX_Q3"], 8),
              ev("class_failure", "FDA rejected MDMA (Lykos CRL Aug 2024) over functional unblinding; same risk for LSD", "Lykos Therapeutics CRL, Aug 9 2024 (company release)", 0.75)])
cat("DFTX", "Emerge Ph3 MDD data", st="done", dd="2026-06-22", src=S["DFTX_EMERGE"], out="Positive: met primary and all key secondaries; BTD in MDD")
for e in [dict(t="2027", e="Ascend Ph3 MDD topline (n~165)", s="2027-01-01", d="2027-12-31", lab="2027", p=1, st="up"),
          dict(t="2027", e="Haven Ph3 PTSD initiation", s="2027-01-01", d="2027-12-31", lab="2027", p=1, st="up")]:
    add_cat("DFTX", e)

# ---------------- FTH (PIKTOR + paclitaxel, 2L+ endometrial) ----------------
# Peak $980M assumed 7,000 patients x $140K a year; 2L+ PAM-altered endometrioid EC is ~9K US + ~9K EU5 a year, ~30% share,
# ~8 months on drug (mPFS 7.4 mo) -> ~$100K per patient: ~$0.54B. The basis also quoted PoS 0.22 vs pos 0.10.
setv("FTH", peak_sales=5.4e8, treated=5400, net_price=100000,
     peak_basis="2L+ PAM-altered endometrioid EC ~9K US + ~9K EU5/yr x 30% x ~$100K (~8 mo on drug) = $0.54B",
     call_reason="PIK-201 (single arm, n=36): 33% confirmed ORR (44% in PIK3CA-mutant), mPFS 7.4 months, low-grade hyperglycemia; "
                 "a Ph3 still needs FDA alignment and PI3K/mTOR drugs have a mixed record.",
     odds_ev=[ev("single_arm_only", "PIK-201 is open-label single-arm (n=42 treated, 36 evaluable)", S["FTH_TOP"]),
              ev("biomarker_selected", "PAM-pathway-altered patients only; 44% ORR in PIK3CA-mutant", S["FTH_TOP"], 1.3)])
add_cat("FTH", dict(t="2027", e="PIK-101 HR+/HER2- breast cancer initial safety/efficacy data", s="2027-01-01", d="2027-12-31", lab="2027", p=1, st="up"))

# ---------------- INO (VOCERYQ, approved Oct 30 2026) ----------------
# Inovio's own claims analysis: >=25,000 prevalent US RRP patients (we had 14,000, inconsistent with PGEN's 27,000). VOCERYQ is a
# course (4 doses), so it depletes the backlog like Papzimeos: one_time. Net price $80K is unverified (no price disclosed).
setv("INO", prevalence=25000, one_time=True, pos_comm=0.4,
     pos_comm_why="Second to market behind Papzimeos (51% vs 28% surgery-free at 12 mo; full vs accelerated approval); "
                   "Papzimeos' $292M run-rate in year 1 shows demand; launch Q1 2027",
     peak_basis="RRP >=25K prevalent US (company claims data); ~2,500 courses/yr x $80K (price unverified) = $0.2B")
for e in [dict(t="YE26", e="Draft confirmatory-study protocol to FDA; EU conditional MAA submission", s="2026-12-01", d="2026-12-31", lab="Dec '26", p=4, st="up"),
          dict(t="mid-2027", e="FDA alignment on final confirmatory protocol", s="2027-04-01", d="2027-09-30", lab="mid-27", p=2, st="up")]:
    add_cat("INO", e)

# ---------------- LQDA (YUTREPIA, PAH-only after UTHR settlement) ----------------
# Peak $1.0B sat ~12% above Q3's $222.7M (+31% q/q) = $0.89B run-rate, with October the record shipment month and PAH share of
# referrals rising (>70% in Sep); existing PH-ILD patients stay on drug. US PAH ~50K; inhaled treprostinil ~10-12K; Yutrepia preferred.
setv("LQDA", peak_sales=1.3e9, treated=10800, pos_comm=0.7,
     peak_basis="PAH only: ~10.8K patients x $120K net = $1.3B (Q3 run-rate already $0.89B incl. legacy PH-ILD patients)",
     pos_comm_why="Q3 $222.7M (+31% q/q), record October shipments; new growth is PAH-only (PH-ILD promotion stopped) vs Tyvaso DPI",
     val_note="PAH-only peak after the Oct 2026 United Therapeutics settlement; the net $380.7M of settlement payments (Oct 2026 to Apr 2027) "
              "and the HCR revenue-interest financing are counted as debt.")
for e in [dict(t="Jan 31 '27", e="UTC settlement installment $72.7M (letter-of-credit backed)", s="2027-01-31", d="2027-01-31", lab="Jan 31 '27", p=5, st="up"),
          dict(t="Apr 30 '27", e="UTC settlement final installment $72.7M", s="2027-04-30", d="2027-04-30", lab="Apr 30 '27", p=5, st="up"),
          dict(t="1Q27", e="RE-WARM Ph2 (YUTREPIA in SSc Raynaud's) primary completion", s="2027-01-01", d="2027-03-31", lab="1Q27", p=3, st="up"),
          dict(t="2029", e="L606 pivotal readouts (Re-Spire PH-ILD, AMPLIFY-PAH)", s="2029-01-01", d="2029-12-31", lab="2029", p=1, st="up")]:
    add_cat("LQDA", e)

# ---------------- NBIX (commercial; osavampator + direclidine Ph3) ----------------
setv("NBIX",
     val_note="Our value already counts today's INGREZZA, CRENESSITY and VYKAT XR sales ($1.12B in Q3, about $4.5B/yr; INGREZZA faces an IRA "
              "price from 2027). Added CRENESSITY's growth and the two Ph3 programs (osavampator, direclidine), each from the odds framework.")
prog("NBIX", "osavampator", tail=" (MDD adjunct; Ph3)", peak=1.5e9, pos=0.4, y=3, stage="Phase 3", kind="pipeline", pool_key="mdd",
     basis="Adjunctive MDD ~100K patient-years x $15K = $1.5B behind Auvelity, Rexulti, Caplyta; Takeda royalty owed",
     odds_ev=[ev("rct_ph2_positive", "SAVITRI Ph2 positive (Apr 2024)", S["NBIX_OSA"]),
              ev("regulator_agreed", "End-of-Phase 2 meeting with FDA completed before Ph3 start (Jan 2025)", S["NBIX_OSA"]),
              ev("high_placebo", "Adjunctive MDD trials carry high placebo response", S["NBIX_OSA"])])
prog("NBIX", "direclidine", tail=" (M4 agonist, schizophrenia; Ph3)", peak=2.0e9, pos=0.4, y=3, stage="Phase 3", kind="pipeline", pool_key="scz",
     odds_ev=[ev("rct_ph2_positive", "Ph2: PANSS -7.5 vs placebo at 20 mg (p=0.011, ES 0.61)", S["NBIX_568"]),
              ev("mechanism_validated", "Muscarinic agonism validated by Cobenfy approval (2024)", S["NBIX_568"], 1.5),
              ev("high_placebo", "Schizophrenia trials: high placebo; M4 PAM emraclidine failed Ph2 (2024)", S["NBIX_568"])])
add_cat("NBIX", dict(t="2027", e="Direclidine Ph3 (schizophrenia) readout", s="2027-01-01", d="2027-12-31", lab="2027", p=1, st="up"))
cat("NBIX", "INGREZZA + Crenessity sales", e="INGREZZA, CRENESSITY and VYKAT XR sales (Q3: $801M, $211M, $107M)")

# ---------------- PGEN (Papzimeos, approved) ----------------
setv("PGEN",
     pos_comm_why="Q3 $72.9M (+37% q/q), 500+ patients started, cash-flow positive, no approved competitor until VOCERYQ (Q1 2027 launch); "
                   "the one-time course depletes the backlog, so the $1.2B peak is short-lived")
cat("PGEN", "Papzimeos cash-flow breakeven", st="done", dd="2026-11-04", src=S["PGEN_Q3"], out="Positive cash flow in Q3 2026, a quarter ahead of guidance")

# ---------------- RXRX (REC-4881, FAP) ----------------
# Cash missed the Oct 16 offering ($187.2M net): $549.9M unrestricted + $187.2M = $737.1M (company pro forma $748.7M incl. restricted).
# Registrational trial starts 2H 2027 (pending FDA), so approval is ~5 years out, not 4.
setv("RXRX", cash=737.1e6, cash_note="Sep 30 $549.9M (ex restricted) + $187.2M net Oct 2026 offering; runway into 2029", yrs_appr=5,
     odds_ev=[ev("single_arm_only", "TUPELO is open-label single-arm (n=15 at 4 mg; 13 upper-GI evaluable)", S["RXRX_Q3"]),
              ev("surrogate_risk", "Polyp-burden endpoint not yet agreed with FDA; celecoxib's FAP approval was withdrawn", S["RXRX_Q3"], 0.75)])
cat("RXRX", "REC-1245 (RBM39 degrader) Ph1/2 dose-escalation", st="done", dd="2026-11-02", src=S["RXRX_Q3"],
    out="2 confirmed + 1 unconfirmed PRs (endometrial, HCC), DCR 91.7% at >=45 mg; 45 mg expansion")
cat("RXRX", "REC-7735 (PI3Ka H1047R) Ph1 initiation", st="done", dd="2026-11-02", src=S["RXRX_Q3"], out="ZINNIA Ph1/2 initiated 2H 2026")
cat("RXRX", "REC-617 (CDK7) + AI-platform partnership readouts", e="REC-617 (CDK7) and REC-3565 (MALT1) to be partnered; Sanofi optioned first DC (Ph1 2027)", st="und")
add_cat("RXRX", dict(t="2H27", e="REC-1245 endometrial expansion data", s="2027-07-01", d="2027-12-31", lab="2H27", p=2, st="up"))

# ---------------- TNYA (TN-201, MYBPC3 HCM) ----------------
# prevalence 120,000 doubled the pool table's ~60K diagnosed MYBPC3-HCM (it drives the one-time backlog); the val_note quoted
# "12% odds" and a different price. Reverse split (1:10-1:25) approved Dec 9, to be effected before Jan 25 2027.
setv("TNYA", prevalence=60000,
     peak_basis="MYBPC3-HCM ~60K diagnosed US; ~670/yr x $1.5M one-time = $1.0B (backlog depletes)",
     val_note="Peak $1.0B: MYBPC3 HCM via high-dose cardiac AAV; small single-arm cohorts so far and a 2025 clinical hold on immunosuppression "
              "management. Reverse split (1:10 to 1:25) to be effected before Jan 25 2027.",
     odds_ev=[ev("single_arm_only", "MyPEAK-1 is open-label, small dose cohorts", S["TNYA_Q3"]),
              ev("safety_signal", "FDA clinical hold Dec 2025 (lifted after immunosuppression protocol changes)", S["TNYA_HOLD"], 0.8)])
for e in [dict(t="Dec 26-Jan 27", e="Program and portfolio prioritization update; reverse split before Jan 25 2027 Nasdaq deadline", s="2026-12-15", d="2027-01-15", lab="Jan '27", p=4, st="up"),
          dict(t="YE26", e="TN-401 (PKP2 ARVC, RMAT) RIDGE-1 Cohort 2 1-yr data and pivotal-path feedback", s="2026-10-01", d="2026-12-31", lab="YE26", p=2, st="up"),
          dict(t="2H27", e="TN-301 (HDAC6) Ph2 start in HFpEF", s="2027-07-01", d="2027-12-31", lab="2H27", p=2, st="up")]:
    add_cat("TNYA", e)

# ---------------- XENE (azetukalner, Filed; PDUFA Sep 17 2027) ----------------
setv("XENE",
     odds_ev=[ev("rct_replicated", "X-TOLE Ph2b and X-TOLE2 Ph3 both positive in focal seizures", S["XENE_TOLE2"])])
prog("XENE", "Azetukalner in MDD", peak=1.5e9, pos=0.5, y=4, stage="Phase 3", kind="contributor", pool_key="mdd",
     odds_ev=[ev("pivotal_positive", "X-NOVA2 Ph3: HAMD-17 -3.94 vs placebo (p=5e-7); one of two pivotals, X-NOVA3 paused", S["XENE_NOVA2"], 4),
              ev("prior_failure_same_drug", "X-NOVA Ph2 missed primary MADRS (p=0.135); HAMD-17 p=0.042", S["XENE_NOVA"], 0.7)])

json.dump(D, open(p, "w"), ensure_ascii=False)

# theses.json: only our tickers whose thesis text contradicted the facts (both called "Short" for non-short calls / old facts)
tp = root / "data/theses.json"; TH = json.load(open(tp))
TH["theses"].setdefault("ADCT", {}).update(
    th_view=IX["ADCT"]["call_reason"],
    th_cat="LOTIS-7 compendia submission (Q1 2027) and the glofitamab Ph3 protocol; we would turn constructive if FDA settles the 3L verification.")
TH["theses"].setdefault("ATRA", {}).update(
    th_view=IX["ATRA"]["call_reason"],
    th_cat="PDUFA Mar 31 2027: approval brings the $31M milestone and royalties; a third CRL would likely end the company.")
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-o10 review applied: ADCT ATRA CGEN DFTX FTH INO LQDA NBIX PGEN RXRX TNYA XENE")
