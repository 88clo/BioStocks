"""Dec 18 2026, wave 2 group o8: full review of ACRV ASPE CELC CYTK FENC IMUX LENZ MSLE PDSB ROIV TLSA WVE.
Each name rebuilt from its latest 10-Q / 8-K / 6-K before comparing with our inputs; only sourced errors are changed;
odds evidence recorded for the framework (scripts/odds_framework.py), launch odds judged with pos_comm_why. Idempotent.
After applying run scripts/odds_framework.py and scripts/build_pipeline_programs.py (ROIV's judged Mosliciguat replaces the
default row).

Main fixes:
- ROIV: valued as one asset (IMVT-1402 Graves', $4.2B at 55%) against a $30.8B cap. Rebuilt as the sum of Roivant's stakes
  (10-Q Sep 30 2026, ownership table): lead = LISRAYA (brepocitinib, approved DM, $31.0M net in its first 5 weeks; Priovant 65%
  fully diluted, Pfizer sub-teens royalty), programs brepocitinib NIU (two positive Ph3s, sNDA 1H27), CS/LPP, IMVT-1402
  (Immunovant 52% FD), mosliciguat (Pulmovant 90% FD), Genevant's share of the $1.3B contingent Moderna payment. Minority
  interests ($575M) counted against consolidated cash. rev_q $1.4M -> $31.0M.
- PDSB: share count 105M -> 198.7M (Dec 14: 116.75M common + 79.6M pre-funded warrants + 2.3M $0.22 warrants; 424B3 Dec 17);
  cash missed the Nov warrant ($3.9M) and ATM ($0.7M) proceeds; call text still described PDS0101 (discontinued); the PDS0301
  data are with a hepatic-artery floxuridine pump (NCT05286814), so single-arm attribution is weak; Merck KGaA 10% royalty.
- ASPE: cash $72.4M (Jun 30) -> $180.3M (Sep 30 $48.1M + $132.2M IPO net incl. greenshoe); debt $3.6M -> 0 (loan expired
  undrawn); shares 29.585M (Nov 30 cover).
- CYTK: debt left out $716M of Royalty Pharma revenue-participation / fair-value liabilities; cash adds the $100M Medison upfront
  (Dec 2 2026 8-K).
- WVE: WVE-006 valued as a GSK royalty ($300M) although Wave regained full rights on Feb 2 2026 -> wholly owned, $1.2B peak.
- LENZ: net price $1K/yr -> ~$400 (Q3 $2.6M on 38K paid Rx = ~$68/pack, ~5-6 packs/yr); 'Long' and 'beat VUITY' text removed.
- FENC: peak $150M below where sales already run ($19.4M Q3, +56% y/y, AYA expansion) -> $200M; launch odds judged.
- ACRV modality (ACR-368 is a small molecule); IMUX pre-funded warrants (43.65M fd); CELC/MSLE peak_basis arithmetic.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
pp = root / "data/partners.json"; PA = json.load(open(pp))
R = "2026-12-18"
def SEC(cik, acc, doc=""): return f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{doc}"
def fd(r, m):
    r.setdefault("inputs", {})["fd_shares_m"] = m
    if r.get("price"): r["mc"] = r["price"] * m * 1e6

# ---------------- ACRV
r = IX["ACRV"]
src = SEC(1781174, "000119312526492133")
r["modality"] = "Small molecule"
r["odds_ev"] = [{"f": "prior_failure_same_drug", "lr": 0.3, "why": "All-comer serous EC arms missed the prespecified interim bar; trial discontinued Dec 9 2026", "src": src}]
r["pos_override_why"] = "ACR-368 discontinued Dec 9 2026 (no further development); 1% is a residual for a partner restart"
r["programs"] = [
    {"name": "ACR-2316 (WEE1/PKMYT1, AP3-selected solid tumors)", "kind": "pipeline", "stage": "Phase 1/2", "y": 6, "peak": 400e6,
     "pos": 0.06, "note": "Ph1/2 dose expansion; confirmed CR/PRs in heavily pretreated endometrial, lung, cervical; data mid-2027",
     "odds_ev": [{"f": "class_failure", "lr": 0.75, "why": "WEE1 class: AstraZeneca dropped adavosertib (tolerability/benefit)", "src": src}]},
    {"name": "ACR-525 (oral JAK1, eosinophilic esophagitis)", "kind": "pipeline", "stage": "Phase 2", "y": 6, "peak": 400e6, "pos": 0.19,
     "ta": "Immuno GI", "pool_key": "eoe", "prevalence": 450000,
     "note": "Ph2-ready (two healthy-volunteer Ph1s); FDA alignment on Ph2 EoE design Q1 2027; acquired from Aqilion, no further payments"},
]
r["cat_sched"] = [e for e in r.get("cat_sched") or [] if "ACR-525" not in e.get("e", "")] + [
    {"t": "1Q27", "e": "ACR-525 FDA alignment on randomized Ph2 EoE design", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": src}]
r["inputs_reviewed"] = R

# ---------------- ASPE
r = IX["ASPE"]
src = SEC(2124080, "000212408026000003")
r["cash"] = 180.3e6
r["cash_note"] = "Sep 30 2026 $48.1M + $132.2M IPO net proceeds incl. Nov 30 greenshoe (Q3 release Dec 10 2026)"
r["debt"] = 0.0
r["debt_note"] = "Loan agreement expired undrawn Nov 2025; no debt at Sep 30 2026 (10-Q note 8); CIRM award repaid only via royalty"
r.setdefault("inputs", {})["bs_date"] = "2026-09-30"
fd(r, 29.585)
r["peak_basis"] = "One-time graft: ~7K/yr US+EU5 (~0.3% of 2.2M PD) x $350K; autologous capacity-limited"
r["odds_ev"] = [
    {"f": "class_failure", "lr": 0.75, "why": "Dopaminergic (fetal) grafts failed both sham-controlled RCTs (Freed 2001, Olanow 2003)", "src": "https://pubmed.ncbi.nlm.nih.gov/11236774/"},
    {"f": "cmc_risk", "lr": 0.85, "why": "Per-patient autologous iPSC manufacturing (~16+ weeks plus QC) must scale for a Ph3", "src": src}]
r["catalyst"] = "Phase 3 first patient dosing (2H 2027); further ASPIRO long-term data 1H 2028"
r["cat_sched"] = [
    {"t": "2H27", "e": "Phase 3 registrational trial: first patient dosed (Parkinson's disease)", "k": 1, "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": src},
    {"t": "1H28", "e": "ASPIRO Ph1/2a further long-term data; genetic-PD cohort", "s": "2028-01-01", "d": "2028-06-30", "lab": "1H28", "p": 2, "st": "up", "src": src}]
r["inputs_reviewed"] = R

# ---------------- CELC
r = IX["CELC"]
src = SEC(1603454, "000119312526449757")
r["peak_basis"] = "WT 2L+ HR+/HER2-: ~66K/yr US+EU5 (60% of hr_mbc) x 25% x ~0.8 yr x $120K"
for x in r.get("programs") or []:
    if x.get("name", "").startswith("gedatolisib, PIK3CA-mutant"):
        x.update({"peak": 1.1e9, "stage": "Filed", "y": 1,
                  "basis": "PIK3CA-mutant 2L: ~45K/yr US+EU5 x 25% x 0.8 yr x $120K (inavolisib/capivasertib compete)",
                  "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "Same drug, same Ph3 (VIKTORIA-1 WT cohort) approved Jul 2026; mutant cohort beat alpelisib", "src": src}]})
seen, cs = set(), []
for e in r.get("cat_sched") or []:
    if "PIK3CA-mutant approval" in e.get("e", "") and not e.get("k"):
        continue  # duplicates of the key PDUFA row
    cs.append(e)
r["cat_sched"] = cs
r["call_reason"] = ("REVTORPYK launched Sep 30 in PIK3CA wild-type 2L (HR ~0.24, NCCN Cat 1 preferred); at {cap} the price "
                    "already pays for a good launch, with the mutant sNDA (PDUFA Jun 25 2027) next.")
TH["theses"].setdefault("CELC", {})["th_view"] = r["call_reason"]
r["inputs_reviewed"] = R

# ---------------- CYTK
r = IX["CYTK"]
src_q = SEC(1061983, "000119312526447408", "cytk-20260930.htm"); src_r = SEC(1061983, "000119312526447198")
src_m = SEC(1061983, "000119312526490196")
r["cash"] = 1683.7e6
r["cash_note"] = "Sep 30 2026 ~$1,583.7M cash and investments + $100M Medison upfront (Dec 2 2026 8-K)"
r["debt"] = 1867.3e6
r["debt_note"] = ("10-Q Sep 30: convertible notes $732.8M + term loans $244.3M + current portion $174.4M + Royalty Pharma "
                  "revenue-participation liabilities $579.6M + RPI fair-value liabilities $136.2M")
r["pos_comm"] = 0.55
r["pos_comm_why"] = "Q3 $44.5M (3rd launch qtr, +78% q/q, 2.8K pts) beats Camzyos' pace; peak needs nHCM (sNDA Q4'26)"
for x in r.get("programs") or []:
    if x["name"].startswith("omecamtiv"):
        x.update({"stage": "Phase 3", "y": 3, "note": "COMET-HF confirmatory Ph3 (severely reduced EF); enrollment through 2027",
                  "odds_ev": [
                      {"f": "pivotal_positive", "lr": 3, "why": "GALACTIC-HF met its primary (HR 0.92) but FDA did not approve on it", "src": "https://www.nejm.org/doi/full/10.1056/NEJMoa2025797"},
                      {"f": "small_effect", "lr": 0.7, "why": "8% relative risk reduction overall; benefit concentrated in EF<=28%", "src": "https://www.nejm.org/doi/full/10.1056/NEJMoa2025797"},
                      {"f": "prior_failure_same_drug", "lr": 0.6, "why": "CRL on GALACTIC-HF; COMET-HF is the confirmatory retry", "src": src_r}]})
    if x["name"].startswith("ulacamten"):
        x.update({"stage": "Phase 2", "y": 5, "note": "AMBER-HFpEF cohort 1 enrolling (LVEF >=60%); base rate"})
cs = [e for e in r.get("cat_sched") or [] if e.get("e") != "ACACIA / SEQUOIA-HCM data"]
if not any("CEDAR" in e.get("e", "") for e in cs):
    cs.append({"t": "early 2027", "e": "CEDAR-HCM adolescent oHCM topline", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": src_r})
r["cat_sched"] = cs
r["val_note"] = ("Launch odds 55%: MYQORZO $4.8M/$25M/$44.5M in its first three quarters; nHCM (ACACIA-HCM positive, where "
                 "mavacamten failed) is in the peak. Debt includes ~$716M of Royalty Pharma royalty liabilities.")
r["inputs_reviewed"] = R

# ---------------- FENC
r = IX["FENC"]
src = SEC(1211583, "000110465926126203", "fencf-20260930x10q.htm")
r["peak_sales"] = 200e6; r["treated"] = 10000; r["peak_pts"] = 10000
r["peak_basis"] = "Q3 run-rate $78M (+56% y/y); AYA (~25.5K US cisplatin pts/yr) early -> judged $200M US"
r["pos_comm"] = 0.75
r["pos_comm_why"] = "Profitable, $51.7M 9M sales (+67%); peak needs AYA uptake to keep growing (no label expansion filed)"
for e in r.get("cat_sched") or []:
    if e.get("e") == "PEDMARK AYA / adult label-expansion data":
        e.update({"st": "und", "t": "", "note": "not guided: 10-Q (Nov 12) lists only investigator-initiated studies; Japan partnering"})
        for k in ("s", "d", "lab", "p"): e.pop(k, None)
r["call_reason"] = "PEDMARK Q3 net sales rose 56% to $19.4M, driven by adolescent and young-adult use; profitable, no debt."
r["inputs_reviewed"] = R

# ---------------- IMUX
r = IX["IMUX"]
src = SEC(1280776, "000119380526001583")
fd(r, 43.65)
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "lr": 0.5, "why": "ENSURE-1/2 relapsing-MS Ph3s failed Dec 8 2026 (HR 0.88/0.87)", "src": src},
    {"f": "small_effect", "lr": 0.7, "why": "CALLIPER Ph2: ~20-24% fewer disability-worsening events, not a primary endpoint", "src": src},
    {"f": "financing_risk", "lr": 0.7, "why": "PROTECT-MS Ph3 not started and under review in a strategic review", "src": src}]
r["inputs_reviewed"] = R

# ---------------- LENZ
r = IX["LENZ"]
src = SEC(1815776, "000181577626000056")
r["net_price"] = 400; r["treated"] = 250000; r["peak_pts"] = 250000; r["peak_sales"] = 100e6
r["peak_basis"] = "~250K users x ~$400/yr (Q3: $2.6M on 38K paid Rx = ~$68/pack, ~6 packs/yr)"
r["pos_comm_why"] = "Q3 $2.6M (+50% q/q) ~$10M run-rate vs $100M peak; elective cash-pay market; opex cut >50% for 2027"
r["call_reason"] = "VIZZ sold $2.6M in Q3 (+50% q/q) in a cash-pay elective market; the company trades below its {cash} of cash."
r["val_note"] = ("Peak $100M at ~$400 net a year per user (Q3 ~$68 per paid pack, ~5-6 packs/yr), launch odds 40%; "
                 "2027 opex cut to ~$70-75M ex-SBC.")
seen, cs = False, []
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("interim CEO 12/1/26"):
        if seen: continue
        seen = True
    cs.append(e)
r["cat_sched"] = cs
TH["theses"].setdefault("LENZ", {})["th_view"] = r["call_reason"]
r["inputs_reviewed"] = R

# ---------------- MSLE
r = IX["MSLE"]
src = SEC(1421642, "000117184326007371")
r["peak_basis"] = "DMD ~32K US+EU5; ~5K treated (oral, mutation-agnostic add-on) x $300K = $1.5B"
r["odds_ev"] = [{"f": "surrogate_risk", "lr": 0.85, "why": "BASECAMP primary is MRI fat fraction (12-wk placebo period) for an AA path", "src": src}]
r["inputs_reviewed"] = R

# ---------------- PDSB
r = IX["PDSB"]
s424 = SEC(1472091, "000114036126048421", "ny20083600x5_424b3.htm"); s10q = SEC(1472091, "000114036126043844", "ef20080570_10q.htm")
s909 = SEC(1472091, "000114036126047463")
fd(r, 198.7)
r["cash"] = 30.2e6
r["cash_note"] = "Sep 30 $15.2M + Nov warrant exercise $3.9M + ATM $0.7M + Dec 14 milestone closing $10.98M, less ~$0.6M fees"
r["debt"] = 0.0
r["debt_note"] = "Yorkville $6M note repaid Sep 14 2026; none outstanding (10-Q)"
r["peak_sales"] = 720e6; r["treated"] = 8000; r["peak_pts"] = 8000; r["net_price"] = 90000
r["peak_basis"] = "2L/3L MSS mCRC with liver mets ~33K US+EU5 x 25% x ~$90K/course; HAI pump limits"
r["odds_ev"] = [
    {"f": "single_arm_only", "lr": 0.6, "why": "71% ORR (n=22) is with hepatic-artery floxuridine pump + chemo; IL-12 share unknown", "src": "https://clinicaltrials.gov/study/NCT05286814"},
    {"f": "financing_risk", "lr": 0.8, "why": "~$30M cash vs a registrational Ph3; relies on Nant", "src": s424}]
PA["PDSB"] = {"program": "PDS0301 (NHS-IL12, M9241)", "books_sales": "PDS", "roy_out": 0.10, "src": s10q, "date": "2026-11-16",
              "why": "Merck KGaA license (Dec 2022): 10% royalty on net sales plus up to $11M milestones."}
r["call_reason"] = ("PDS0301's 71% response in 22 MSS colorectal patients with liver metastases came with a hepatic-artery "
                    "chemotherapy pump, so the IL-12 effect is unproven; Ph3 protocol filed Dec 7, ~$30M cash.")
r["efkey"] = "71% ORR (n=22) with HAI pump"
r["diff_detail"] = "Moderate: tumor-targeted IL-12; single-arm NCI data in MSS mCRC liver mets combined with HAI floxuridine."
r["val_note"] = ("PIPE completed Dec 14 at $0.22/share: 116.75M shares plus ~79.6M pre-funded warrants; cash ~$30M pro forma. "
                 "PDS0101 Ph3 discontinued and out for partnering (Nant has a 12-month negotiation right).")
r["catalyst"] = "FDA feedback on the PDS0301 registrational Ph3 protocol (submitted Dec 7 2026) and Ph3 start (undated)"
r["cat_sched"] = [
    {"t": "Dec 7", "e": "PDS0301 registrational Ph3 protocol submitted to FDA (triggered the PIPE milestone closing)", "s": "2026-12-07", "d": "2026-12-07",
     "lab": "Dec 7", "p": 5, "st": "done", "out": "Submitted; $10.98M milestone closing Dec 14", "dd": "2026-12-07", "src": s909},
    {"t": "Undated", "e": "FDA feedback on PDS0301 Ph3 protocol; first patient in Ph3 (mCRC with liver metastases)", "k": 1, "st": "und", "src": s909}]
r["inputs_reviewed"] = R

# ---------------- ROIV
r = IX["ROIV"]
sq = SEC(1635088, "000163508826000132", "roiv-20260930.htm"); sc = SEC(1635088, "000114036126040332"); sd = SEC(1635088, "000114036126047461")
r.update({
    "drug": "LISRAYA (brepocitinib) — oral TYK2/JAK1 inhibitor (Priovant); plus IMVT-1402, mosliciguat, Genevant",
    "moa": "Dual TYK2/JAK1 inhibitor; Roivant holds Priovant 71% (65% FD), Immunovant 55% (52%), Pulmovant 95% (90%), Genevant 83% (64%)",
    "modality": "Small molecule", "ta": "Immuno systemic", "indication": "Dermatomyositis (adults); NIU sNDA 1H27; sum of vant stakes",
    "stage": "Approved", "pos": 1.0, "pos_comm": 0.6, "prevalence": 140000, "treated": 8000, "peak_pts": 8000, "net_price": 90000,
    "peak_sales": 720e6, "pool_key": "myositis", "pool_key_fixed": "myositis", "rev_q": 31.0e6,
    "peak_basis": "DM ~56K US+EU5 (40% of 140K myositis) x 15% x ~$90K net (price judged)",
    "pos_comm_why": "$31.0M net in first 5 weeks (incl. stocking); first oral approved for DM; Pfizer sub-teens royalty",
    "debt": 575.4e6,
    "debt_note": "Noncontrolling interests $575.4M (10-Q Sep 30): minority holders' claim on consolidated subsidiaries' cash",
    "catalyst": "Brepocitinib NIU sNDA (1H27); IMVT-1402 Graves' FORWARD II (mid-2027) and FORWARD (late 2027); MG readout 2027",
    "call_reason": ("Valued as the sum of stakes: LISRAYA launched in dermatomyositis ($31M in 5 weeks), two positive NIU Ph3s, "
                    "IMVT-1402 Graves'/MG readouts in 2027 and mosliciguat Ph3, plus {cash} of cash."),
    "val_note": ("Roivant's shares: Priovant 65% FD (brepocitinib, Pfizer sub-teens royalty), Immunovant 52%, Pulmovant 90%, Genevant 64% "
                 "of 80% of a $1.3B contingent Moderna payment (Fed. Circuit 1498 appeal argued Nov 5). Minority interests netted."),
})
r.pop("yrs_appr", None)
for k in ("odds_ev", "pos_override_why", "odds_stage_override"): r.pop(k, None)
PRIO = {"terr": 1, "split": 0.65, "roy_out": 0.11, "books_sales": "Priovant (Roivant 65% FD)", "src": sq,
        "why": "Roivant owns 71% basic / 65% fully diluted of Priovant; Pfizer gets tiered sub-teens royalties (~11%)"}
PA["ROIV"] = {"program": "LISRAYA (brepocitinib)", "books_sales": "Priovant (Roivant 65% FD)", "terr": 1, "split": 0.65, "roy_out": 0.11,
              "src": sq, "date": "2026-11-09", "why": PRIO["why"]}
r["programs"] = [
    {"name": "Brepocitinib non-infectious uveitis (CLARITY-1/2 positive; sNDA 1H27)", "kind": "pipeline", "stage": "Phase 3", "y": 2,
     "peak": 900e6, "pos": 0.85, "ta": "Eye", "partner": PRIO,
     "basis": "NIU 70-190K US adults; ~10K treated US+EU5 x ~$90K", "odds_ev": [
         {"f": "pivotal_positive", "lr": 8, "why": "Two identical Ph3s met primary and all key secondaries (TTF >48 vs ~12 wk, p<0.0001)", "src": sc}]},
    {"name": "Brepocitinib cutaneous sarcoidosis + lichen planopilaris (potentially registrational)", "kind": "pipeline", "stage": "Phase 3",
     "y": 4, "peak": 500e6, "pos": 0.4, "ta": "Immuno skin", "partner": PRIO, "basis": "Two orphan dermatology indications (judged)",
     "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "lr": 2, "why": "Approved in DM (VALOR Ph3) and two positive NIU Ph3s", "src": sc}]},
    {"name": "IMVT-1402 (Immunovant; Graves', MG, CIDP, D2T RA)", "kind": "pipeline", "stage": "Phase 3", "odds_stage_override": "p23",
     "y": 3, "peak": 4.2e9, "pos": 0.5, "ta": "Immuno gland", "prevalence": 600000, "modality": "Antibody", "pool_key": "graves",
     "partner": {"terr": 1, "split": 0.52, "books_sales": "Immunovant (Roivant 52% FD)", "src": sq, "why": "Roivant owns 55% basic / 52% FD of Immunovant"},
     "basis": "Graves' failing ATDs ~1.2M US+EU5 x 5% x $70K, MG/CIDP/RA on top", "odds_ev": [
         {"f": "mechanism_validated", "lr": 1.8, "why": "FcRn blockers approved in gMG and CIDP (efgartigimod)", "src": "https://www.fda.gov/news-events/press-announcements/fda-approves-new-treatment-myasthenia-gravis"},
         {"f": "class_failure", "lr": 0.7, "why": "Batoclimab (sister FcRn) failed both TED Ph3s; IMVT-1402 CLE Ph2 missed", "src": sq}]},
    {"name": "Mosliciguat", "kind": "pipeline", "stage": "Phase 3", "y": 4, "peak": 800e6, "pos": 0.4, "ta": "Lung",
     "modality": "Small molecule", "partner": {"terr": 1, "split": 0.90, "books_sales": "Pulmovant (Roivant 90% FD)", "src": sq, "why": "Roivant owns 95% basic / 90% FD of Pulmovant"},
     "basis": "Inhaled sGC activator, PH-ILD: ~8K pts US+EU5 x $100K (judged; Tyvaso benchmark)", "odds_ev": [
         {"f": "rct_ph2_positive", "lr": 2.0, "why": "PHocus RCT: PVR -56.3% placebo-adjusted, 6MWD +35m at wk 16", "src": SEC(1635088, "000163508826000130")},
         {"f": "class_failure", "lr": 0.7, "why": "Riociguat (sGC stimulator) RISE-IIP stopped for harm in PH-IIP", "src": "https://pubmed.ncbi.nlm.nih.gov/31416769/"}]},
    {"name": "Genevant: contingent Moderna payment (Roivant share)", "kind": "marketed", "royalty": True, "yrs_left": 1,
     "peak": 666e6, "pos": 0.5, "note": "$1.3B x 80% Genevant x 64% Roivant FD; paid if the 1498 defense rejection is affirmed (argued Nov 5 2026)"},
]
NEW = [
    {"t": "1H27", "e": "Brepocitinib NIU sNDA submission", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": sd},
    {"t": "mid-2027", "e": "IMVT-1402 Graves' FORWARD II topline (FORWARD late 2027; MG 2027)", "k": 1, "s": "2027-05-01", "d": "2027-08-31", "lab": "mid-27", "p": 3, "st": "up", "src": sd},
    {"t": "undated", "e": "Federal Circuit ruling on Moderna 1498 appeal ($1.3B contingent payment)", "st": "und", "src": sq}]
r["cat_sched"] = [e for e in r.get("cat_sched") or [] if not e.get("k") and e.get("e") not in [x["e"] for x in NEW]] + NEW
TH["theses"]["ROIV"] = {"th_view": r["call_reason"],
                        "th_cat": "NIU sNDA (1H27) and IMVT-1402 Graves' FORWARD II (mid-2027). We would cut if Graves' euthyroid rates fall well short of batoclimab's ~76% or LISRAYA's run-rate stalls after stocking."}
r["inputs_reviewed"] = R

# ---------------- TLSA
r = IX["TLSA"]
src = SEC(1723069, "000121390026114650")
r["peak_basis"] = "na-SPMS ~250K US+EU5 x 3% x $85K (intranasal antibody; no approved na-SPMS drug)"
r["odds_ev"] = [
    {"f": "surrogate_risk", "lr": 0.7, "why": "Primary met on TSPO-PET at 50ug only; no EDSS change; fatigue gain vs baseline, not placebo", "src": src},
    {"f": "financing_risk", "lr": 0.7, "why": "$3.2M cash at Jun 30 2026 with going-concern doubt", "src": SEC(1723069, "000121390026110270")}]
r["cat_sched"] = [
    {"t": "Nov 2", "e": "Foralumab INFORM-MS Ph2a topline (na-SPMS)", "s": "2026-11-02", "d": "2026-11-02", "lab": "Nov 2", "p": 5, "st": "done",
     "out": "TSPO-PET primary met at 50ug (p=0.017); no EDSS change; n=48", "dd": "2026-11-02", "src": src},
    {"t": "Undated", "e": "Full INFORM-MS analysis at a congress and FDA meeting on the na-SPMS path (no dates guided)", "k": 1, "st": "und", "src": src}]
r["catalyst"] = "Full INFORM-MS analysis and FDA meeting on the na-SPMS path (undated); financing"
r["inputs_reviewed"] = R

# ---------------- WVE
r = IX["WVE"]
sq3 = SEC(1631574, "000119312526432690"); sfeb = SEC(1631574, "000119312526032698"); smar = SEC(1631574, "000119312526125092")
r["cash"] = 443.0e6
r["cash_note"] = "Sep 30 2026 $431.0M + $12M GSK candidate-selection milestone received 4Q26 (Q3 release Oct 27)"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.5, "why": "Two exon-53 ASOs approved on dystrophin (golodirsen, viltolarsen)", "src": "https://www.fda.gov/news-events/press-announcements/fda-approves-targeted-treatment-rare-duchenne-muscular-dystrophy-mutation"},
    {"f": "single_arm_only", "lr": 0.8, "why": "7.8% dystrophin is open-label, n=11", "src": sq3},
    {"f": "financing_risk", "lr": 0.7, "why": "Wave dropped its own 2026 filing; DMD is non-core and needs a partner", "src": sq3}]
for x in r.get("programs") or []:
    if x["name"].startswith("WVE-006"):
        x.update({"name": "WVE-006 (AATD RNA editing; wholly owned since Feb 2026)", "peak": 1.2e9, "y": 4, "stage": "Phase 1/2",
                  "odds_stage_override": "p23", "ta": "Lung",
                  "note": "Full rights regained from GSK Feb 2 2026; FDA aligned Oct 2026 on a 2-yr registrational trial with a 1-yr AA interim",
                  "basis": "~10K PiZZ pts US+EU5 treated x $120K (aatd pool 220K x ~5%)",
                  "odds_ev": [{"f": "regulator_agreed", "lr": 1.3, "why": "FDA alignment on registrational design, AA interim and LC-MS M/Z-AAT assay", "src": sq3},
                              {"f": "novel_modality", "lr": 0.85, "why": "First RNA-editing oligonucleotide to reach registration", "src": sfeb}]})
    if x["name"].startswith("WVE-007"):
        x.update({"stage": "Phase 2", "ta": "Metabolic", "prevalence": 100000000,
                  "odds_ev": [{"f": "small_effect", "lr": 0.5, "why": "Single 240mg dose: visceral fat -14% but little body-weight loss", "src": smar}]})
for e in r.get("cat_sched") or []:
    if e.get("e") == "WVE-003 (Huntington’s) data":
        e.update({"st": "und", "t": "", "note": "not guided: WVE-003 is in partnering discussions (10-Q Oct 27)"})
        for k in ("s", "d", "lab", "p"): e.pop(k, None)
r["val_note"] = ("N531 odds ~28%: 7.8% dystrophin (n=11, open-label) but Wave shelved its filing and is partnering DMD. WVE-006 "
                 "is wholly owned again (Feb 2026), valued at a $1.2B AATD peak; WVE-007 obesity is early.")
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
json.dump(PA, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o8: ACRV ASPE CELC CYTK FENC IMUX LENZ MSLE PDSB ROIV TLSA WVE reviewed")
