"""Dec 18 2026, wave 2 group o3: full review of ABUS ARQT BRVE CRSP ERAS IFRX KYMR MLTX ORKA RARE STRO VRDN (Watch/Avoid).
Each name rebuilt from its latest 10-Q / 8-K / 6-K (SEC EDGAR) before comparing with our inputs; only sourced errors are changed.
Evidence for the odds framework recorded as r.odds_ev / p.odds_ev (scripts/odds_framework.py turns it into pos); approved leads
carry judged launch odds (pos_comm + pos_comm_why). Partner terms of the lead go to data/partners.json (only these tickers' keys).
Idempotent. Run scripts/odds_framework.py afterwards.

Main fixes
- STRO: the $249M "debt" is Blackstone's non-recourse deferred royalty obligation on the Vaxcyte royalty Sutro sold in 2023;
  it is repaid only from Vaxcyte royalties Blackstone receives, which we do not value -> debt 0 (10-Q Q3 2026, Note 8).
- ERAS: cash $1,627M double-counted marketable securities; company reports $947.8M at 9/30 -> $947.8M + $375.4M offering
  - $46.3M Apeiron upfront = $1,277M; shares 374.0M -> 385.5M (375.2M post-offering + 10.3M Apeiron shares at $16.50).
- RARE: both PRVs closed (GENGLYCOS Oct, FAYUVI Nov 20); ~$350M net not in cash -> $751M. UX701 terminated; GTX-102 wound down.
- KYMR: shares 101.2M -> 112.8M (96.96M common after the Nov 24 offering + 15.8M pre-funded warrants; 424B5).
- ORKA: shares 82.6M -> 88.8M (75.2M common after the Dec 16 offering + 7.9M as-converted Series B + 5.7M pre-funded warrants);
  cash already included the $754M. Peak $6B contradicted its own basis ($4B) -> $4B.
- ABUS: Moderna's $1.3B contingent payment is due if the Federal Circuit AFFIRMS the district court's rejection of the
  section 1498 defense (10-Q); Arbutus' share (~24%, by the $950M split) valued as a one-off stream at 55%. Cash $104.6M (Oct 31).
- KYMR stage text ("Phase 3 start") was read as Phase 3 by the framework; override to p2.
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
from odds_framework import compute
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
R = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"

def shares(r, m, why):
    inp = r.get("inputs") or {}
    inp["fd_shares_m"] = m; inp["shares_note"] = why; inp["date"] = R; r["inputs"] = inp   # date: balance_refresh treats offerings filed after it as unseen
    if r.get("price"): r["mc"] = r["price"] * m * 1e6
def cat_done(r, pred, out, dd, src=None):
    for e in r.get("cat_sched") or []:
        if pred(e.get("e", "")):
            e.update({"st": "done", "out": out, "dd": dd}); e.pop("note", None)
            if src: e["src"] = src
def cat_add(r, row):
    cs = r.get("cat_sched") or []
    if not any(x.get("e") == row["e"] for x in cs): cs.append(row)
    r["cat_sched"] = cs
def cat_drop(r, pred):
    r["cat_sched"] = [e for e in r.get("cat_sched") or [] if not pred(e.get("e", ""))]
def fw_pos(x):
    c = compute(x.get("stage"), x.get("ta"), x.get("modality"), x.get("name"), x.get("prevalence"), x.get("odds_ev"))
    x["pos"] = c["pos_fw"]; x["pos_fw"] = c["pos_fw"]; x["pos_chain"] = c["chain"]; return x
def base_pos(stage, ta, mod, name, prev=None):
    c = compute(stage, ta, mod, name, prev, None); return c["pos_base"] if c else None

# ---------------- ABUS
r = IX["ABUS"]
ab_q3 = SEC + "1447028/000117184326007311/exh_991.htm"
ab_10q = SEC + "1447028/000144702826000064/abus-20260930.htm"
ab_pres = SEC + "1447028/000117184326007378/exh_991.htm"
r["cash"] = 104.6e6
r["inputs"] = dict(r.get("inputs") or {}, date=R)
r["cash_note"] = "$104.6M at Oct 31 2026 (Q4 corporate deck), after the $230M tender; 9/30 was $337.5M"
r["peak_sales"] = 1.0e9; r["net_price"] = 40000
r["peak_basis"] = "~2M US+EU5 cHBV, ~half low-HBsAg; ~25K finite courses/yr x $40K, behind bepirovirsen"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.4, "why": "GSK's bepirovirsen (HBV RNA knockdown) approved Oct 2026 for functional cure", "src": ab_pres},
    {"f": "single_arm_only", "why": "Imdusiran functional cures come from open-label Ph2a combos (IM-PROVE I with PEG-IFN)", "src": ab_10q},
    {"f": "financing_risk", "lr": 0.8, "why": "$105M cash; Ph2b only designed (FDA aligned May 2026), no partner", "src": ab_10q},
]
progs = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).startswith("Moderna")]
progs.append({"name": "Moderna section 1498 appeal: contingent $1.3B (Arbutus ~24% share)", "peak": 310e6, "pos": 0.55,
              "kind": "marketed", "royalty": True, "yrs_left": 1,
              "note": "Paid if the Federal Circuit affirms the rejection of Moderna's 1498 defense (argued Nov 5); share judged from the $950M split ($178.4M + $67.3M Genevant dividend); Fed Cir affirms most appeals",
              "src": ab_10q})
r["programs"] = progs
cat_done(r, lambda e: e.startswith("argued Nov 5"), "Expedited oral argument held; decision forthcoming", "2026-11-05", ab_10q)
for e in r["cat_sched"]:
    if e.get("e", "").startswith("argued Nov 5"): e["e"] = "Federal Circuit oral argument, Moderna 1498 appeal"
r["catalyst"] = "Federal Circuit ruling on Moderna's 1498 appeal (affirmance pays $1.3B to Arbutus/Genevant); argued Nov 5, no date"
r["call_reason"] = ("Value is cash ($105M after a $230M tender) plus Arbutus' ~24% of Moderna's $1.3B contingent payment, due if the "
                    "Federal Circuit affirms; imdusiran (Ph2b not started) trails approved bepirovirsen.")
r["val_note"] = "Moderna contingent payment valued separately (~$310M to Arbutus at 55%); imdusiran peak cut to $1.0B behind bepirovirsen."
r["inputs_reviewed"] = R

# ---------------- ARQT
r = IX["ARQT"]
aq_q3 = SEC + "1787306/000178730626000056/pressreleaseex991q32026.htm"
aq_vit = SEC + "1787306/000162828026077937/arqt-20261208.htm"
r["peak_basis"] = "ZORYVE cream+foam (PsO, AD, SebD): FY26 guide $535-545M, +45% y/y; ~$1.1B by ~2030"
r["pos_comm"] = 0.8
r["pos_comm_why"] = "Q3 $143.9M (+45% y/y, +11% q/q) = $576M run-rate, half of the $1.1B peak; cash-flow positive; label expansions"
for e in r["cat_sched"]:
    if e.get("e") == "PDUFA: ZORYVE infant atopic dermatitis":
        e.update({"s": "2027-02-23", "d": "2027-02-23", "lab": "Feb 23 '27", "k": 1, "src": aq_q3, "e": "PDUFA Feb 23 2027: ZORYVE cream 0.05% infants 3-24 mo AD"})
cat_drop(r, lambda e: e == "Infant-AD PDUFA; continued ZORYVE ramp")
cat_add(r, {"t": "Dec 8", "e": "ZORYVE foam vitiligo Ph2 PoC (peds) topline", "s": "2026-12-08", "d": "2026-12-08", "lab": "Dec 8", "p": 2,
            "st": "done", "out": "F-VASI50 42.9% (single arm, n=21); registrational program from late 2027", "dd": "2026-12-08", "src": aq_vit})
cat_add(r, {"t": "1Q27", "e": "ZORYVE foam HS Ph2 PoC results + go/no-go", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": aq_q3})
r["catalyst"] = "Infant-AD PDUFA Feb 23 2027; HS Ph2 PoC 1Q27; ZORYVE ramp (FY26 guide $535-545M)"
r["inputs_reviewed"] = R

# ---------------- BRVE
r = IX["BRVE"]
bv_q3 = SEC + "2131524/000162828026072702/brve-q3268xkex991xearnings.htm"
bv_10q = SEC + "2131524/000162828026072709/bhb-20260930.htm"
r["cash_note"] = "$503.5M at 9/30 per the Q3 release (the XBRL sum double-counts noncurrent investments); runway into 2029"
r["peak_basis"] = "~9.3K pts x $75K net, ex-Greater China; 3rd CMI behind mavacamten/aficamten; 5-10% royalty to Hengrui"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 2.0, "why": "Mavacamten and aficamten FDA-approved in oHCM; aficamten beat metoprolol (MAPLE-HCM)", "src": bv_10q},
    {"f": "rct_ph2_positive", "lr": 1.4, "why": "Hengrui randomized Ph2s (oHCM n=42; placebo-controlled nHCM n=84); small, gradient/e' endpoints", "src": bv_10q},
]
r["val_note"] = "Peak $700M as the third cardiac myosin inhibitor; odds from a Phase 3 in a class with two approvals."
r["inputs_reviewed"] = R

# ---------------- CRSP
r = IX["CRSP"]
cr_q3 = SEC + "1674416/000119312526443644/crsp-ex99_1.htm"
cr_10q = SEC + "1674416/000119312526443665/crsp-20260930.htm"
r["debt_note"] = "$600M 2026 convertible notes (conversion $76.56); carrying $587M"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.6, "why": "ANGPTL3 inhibition approved (evinacumab); Ph1a TG -48%/LDL -53% durable at 1 yr (NEJM)", "src": cr_q3},
]
progs = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).startswith("CTX611")]
progs.append(fw_pos({"name": "CTX611 (FXI siRNA, with Sirius; 50/50 profit) thromboembolism", "peak": 1.5e9, "pos": 0.2, "y": 6,
              "stage": "Phase 2", "kind": "pipeline", "ta": "Cardio", "modality": "RNA (siRNA, ASO, mRNA)",
              "partner": {"terr": 1, "split": 0.5, "dev_share": 0.5, "books_sales": "CRISPR (US), Sirius (Greater China)", "src": cr_10q},
              "odds_ev": [{"f": "class_failure", "lr": 0.7, "why": "FXI class mixed: asundexian failed OCEANIC-AF; others still in Ph3", "src": cr_10q}],
              "note": "Ph2 TKA enrolled, update guided 2H26; $1.5B whole-product peak judged (late FXI entrant), CRISPR books half"}))
r["programs"] = progs
r["inputs_reviewed"] = R

# ---------------- ERAS
r = IX["ERAS"]
er_q3 = SEC + "1761918/000119312526458350/eras-ex99_1.htm"
er_ena = SEC + "1761918/000119312526469283/eras-20261120.htm"
er_ap = SEC + "1761918/000119312526495901/eras-20261214.htm"
er_off = SEC + "1761918/000119312526497472/d245648dex992.htm"
r["cash"] = 1277e6
r["cash_note"] = "$947.8M at 9/30 (Q3 release) + $375.4M net Dec 16 offering - $46.3M Apeiron upfront"
inp = r.get("inputs") or {}; inp["src_bal"] = "hand: Q3 release + 424B5 + Apeiron 8-K (Dec 18)"; inp["bs_date"] = "2026-09-30"; inp["date"] = R; r["inputs"] = inp
shares(r, 385.5, "375.2M after the Dec 16 offering (24.24M at $16.50) + 10.3M to Apeiron ($170M at $16.50); options excluded")
r["peak_sales"] = 3.0e9
r["peak_basis"] = "~170K US+EU5 2L RAS-mut PDAC/NSCLC/CRC pts/yr x 10% x $180K; behind daraxonrasib"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 2.0, "why": "RAS(ON) inhibitor daraxonrasib nearly doubled OS vs chemo in 2L PDAC (RASolute 302)",
     "src": "https://www.onclive.com/view/daraxonrasib-meets-all-primary-key-secondary-efficacy-end-points-in-pretreated-pdac"},
    {"f": "biomarker_selected", "why": "KRAS G12X-selected; confirmed ORR 44% 2L+ PDAC (n=25), 58% post-IO NSCLC (n=12)", "src": er_ena},
]
cat_done(r, lambda e: e.startswith("ERAS-4001 prelim mono data"), "Initial Ph1 mono data: well tolerated, preliminary activity", "2026-11-20", er_ena)
cat_drop(r, lambda e: e == "Nov 20, 2026 ERAS-0015 AURORAS-1 oral at ENA")
for e in r["cat_sched"]:
    if e.get("e", "").startswith("Upsized $400M offering"):
        e.update({"e": "Upsized $400M offering at $16.50; Apeiron PRMT5 (ERAS-182) ex-PRC license ($46.3M + $170M stock)", "src": er_ap})
cat_add(r, {"t": "1H27", "e": "ERAS-0015 Ph3 start in 1L PDAC (accelerated)", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": er_ena})
cat_add(r, {"t": "1H27", "e": "ERAS-0015 mono expansion + panitumumab combo data", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 3, "st": "up", "k": 1, "src": er_q3})
for e in r["cat_sched"]:
    if e.get("k") and e.get("st") == "done": e["k"] = 0
r["catalyst"] = "ERAS-0015 expansion and combo data 1H27; 1L PDAC Ph3 and 2L+ NSCLC registrational starts 1H27"
r["call_reason"] = ("ERAS-0015 confirmed ORR 44% in 2L+ G12X PDAC (69% in G12D/V) and 58% in post-IO NSCLC, with no discontinuations; "
                    "a 1L PDAC Ph3 starts 1H27, behind daraxonrasib. Cash ~$1.28B.")
r["inputs_reviewed"] = R

# ---------------- IFRX
r = IX["IFRX"]
if_cmd = SEC + "1708688/000114036126041828/ef20054802_ex99-1.htm"
if_mda = SEC + "1708688/000114036126041698/ef20084601_ex99-2.htm"
r["net_price"] = 80000
r["peak_basis"] = "US+EU5 ~90K AAV x ~20% x ~$80K blended (US ~$120K, EU lower); matches co. $1.5-2.0B"
r["cash_note"] = "EUR153.3M at 9/30 (~$179M); funds operations through 2029"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.3, "why": "Avacopan (C5aR1) US-approved in AAV, but its EU/UK authorization was revoked in 2026", "src": if_mda},
]
cat_done(r, lambda e: e.startswith("INF904 (oral C5aR1) HS Ph2b"), "Deprioritized: lead refocused on AAV (Capital Markets Day Nov 3)", "2026-11-03", if_cmd)
cat_add(r, {"t": "2H27", "e": "aHUS investigator pilot study initial data", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 1, "st": "up", "src": if_cmd})
cat_add(r, {"t": "2028", "e": "First izicopan AAV Ph2 data", "s": "2028-01-01", "d": "2028-12-31", "lab": "2028", "p": 3, "st": "up", "src": if_cmd})
r["val_note"] = ("Avacopan validated C5aR1 in AAV in the US but lost its EU/UK authorization in 2026; izicopan's AAV Ph2 (placebo-"
                 "controlled, renal) starts early 2027, data 2028. Odds from the Phase 2 base rate with a modest mechanism credit.")
r["inputs_reviewed"] = R

# ---------------- KYMR
r = IX["KYMR"]
ky_b2 = SEC + "1815442/000119312526470926/d188151dex991.htm"
ky_pro = SEC + "1815442/000119312526475984/d159724d424b5.htm"
shares(r, 112.8, "96.96M common after the Nov 24 offering + 15.8M pre-funded warrants (424B5); options and the 1.75M-share option excluded")
r["odds_stage_override"] = "p2"
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 2.5, "why": "BROADEN2 (n=244, placebo-controlled): all 3 doses hit EASI and itch, p<0.0001", "src": ky_b2},
    {"f": "mechanism_validated", "lr": 2.0, "why": "IL-4/IL-13 -> STAT6 pathway validated by dupilumab across type 2 diseases", "src": ky_b2},
]
for x in r.get("programs") or []:
    if x.get("name", "").startswith("KT-579"):
        x["stage"] = "Phase 1"
        b = base_pos("Phase 1", r.get("ta"), r.get("modality"), x["name"], 300000)
        if b: x["pos"] = b
        x["note"] = "Phase 1; no patient data; base-rate odds"
r["cash_note"] = "$1,645.9M at 9/30 + $1,675M net Nov 24 offering"
r["inputs_reviewed"] = R

# ---------------- MLTX
r = IX["MLTX"]
ml_pd = SEC + "1821586/000121390026129482/ea031547201ex99-1.htm"
ml_10q = SEC + "1821586/000182158626000015/mnlk-20260930.htm"
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "why": "VELA-2 missed its primary; BLA rests on MIRA, VELA-1 and VELA-TEEN", "src": ml_pd},
    {"f": "high_placebo", "why": "HS placebo HiSCR responses are high and drove the VELA-2 miss", "src": ml_pd},
]
r["debt_note"] = "$100M Hercules term loan (facility up to $500M)"
r["catalyst"] = "HS PDUFA Sep 30 2027 (standard review, no AdCom); NOVA PPP Ph3 dosing from Dec 2026"
cat_add(r, {"t": "Dec '26", "e": "NOVA Ph3 in palmoplantar pustulosis: first patient dosed", "s": "2026-12-15", "d": "2026-12-15", "lab": "Dec 15", "p": 1,
            "st": "done", "out": "first patient dosed", "dd": "2026-12-15", "src": ml_pd})
r["val_note"] = ("Approval odds from the framework (filed BLA, FDA accepted with no AdCom, VELA-2 miss charged); the commercial "
                 "question (HiSCR75 only matches Bimzelx, third IL-17 in HS) is in the $1B peak.")
r["inputs_reviewed"] = R

# ---------------- ORKA
r = IX["ORKA"]
or_52 = SEC + "907654/000121390026129117/ea031535101ex99-1.htm"
or_pres = SEC + "907654/000121390026129117/ea031535101ex99-2.htm"
or_pro = SEC + "907654/000121390026130195/ea0315712-424b5_oruka.htm"
or_10q = SEC + "907654/000121390026117518/ea0304345-10q_oruka.htm"
shares(r, 88.8, "75.2M common after the Dec 16 offering + 7.9M as-converted Series B + 5.7M pre-funded warrants (424B5); 5.2M options excluded")
r["cash_note"] = "$1,206.6M at 9/30 + $754M net Dec 16 offering ($100/share)"
r["peak_sales"] = 4.0e9
r["peak_basis"] = "~80K US+EU PsO/PsA pts on 1-2 doses/yr x ~$50K net; 5th IL-23p19 vs Skyrizi"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 2.5, "why": "IL-23p19 antibodies approved (risankizumab, guselkumab, tildrakizumab)", "src": or_52},
    {"f": "rct_ph2_positive", "lr": 2.0, "why": "EVERLAST-A placebo-controlled: 71% PASI100 at wk52, 89% kept PASI100 with no dose", "src": or_52},
]
for x in r.get("programs") or []:
    if x.get("name", "").startswith("ORKA-002"):
        x.update({"stage": "Phase 2", "odds_ev": [{"f": "mechanism_validated", "lr": 2.0, "why": "IL-17A/F inhibition approved (bimekizumab) in PsO and HS", "src": or_pres}],
                  "note": "Ph2 PsO enrolled (ORCA-SURGE wk16 data 1Q27), Ph2 HS enrolling"})
for e in r["cat_sched"]:
    if e.get("e") == "ORKA-001 Ph3 start 1H27": e.update({"e": "ORKA-001 Ph3 start 1Q27", "src": or_52})
    if e.get("e") == "ORCA-SURGE Ph2 wk16 data 1Q27": e["e"] = "ORKA-002 (IL-17A/F) ORCA-SURGE Ph2 PsO wk16 data 1Q27"
cat_drop(r, lambda e: e.startswith("ORKA-001 (long-acting IL-23) EVERLAST-A wk28"))
cat_add(r, {"t": "2H27", "e": "EVERLAST-B 52-wk data + EVERLAST-A OLE", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 3, "st": "up", "src": or_52})
r["catalyst"] = "ORKA-002 ORCA-SURGE wk16 1Q27; ORKA-001 Ph3 start 1Q27; EVERLAST-B 52-wk 2H27"
r["call_reason"] = ("EVERLAST-A week 52: 71% PASI100 and 89% of PASI100 responders kept it with no dose for a year, supporting yearly "
                    "dosing on a validated IL-23 target; Ph3 starts 1Q27 into a crowded IL-23 market. $1.96B cash after the Dec raise.")
r["val_note"] = "Peak $4B (the stored $6B contradicted its own basis). ORKA-002 valued separately."
r["inputs_reviewed"] = R

# ---------------- RARE
r = IX["RARE"]
ra_q3 = SEC + "1515673/000119312526445342/rare-ex99_1.htm"
ra_prv = SEC + "1515673/000119312526472306/rare-20261120.htm"
ra_10q = SEC + "1515673/000119312526445718/rare-20260930.htm"
r["cash"] = 751e6
r["inputs"] = dict(r.get("inputs") or {}, date=R, events="Both PRVs closed (Oct; Nov 20 $203M); ~$350M net added to 9/30 cash")
r["cash_note"] = "$401M at 9/30 + ~$350M net from both PRVs ($210M less 20% to NIH; $203M less $16M licensor), closed Oct and Nov 20"
r["debt_note"] = "Liabilities for sales of future Crysvita royalties (RPI, OMERS): $80M current + $1,106M non-current at 9/30"
r["peak_basis"] = "FY26 base ~$745M (Crysvita $510M, Dojolvi) + GENGLYCOS/FAYUVI launches + DTX301; ~$1.5B"
r["pos_comm"] = 0.6
r["pos_comm_why"] = "Base ~$745M guided for 2026 is half of the $1.5B peak; the rest needs two gene-therapy launches and DTX301"
cat_done(r, lambda e: e.startswith("UX701 Wilson disease"), "UX701 terminated (missed goals); both PRVs sold ($413M gross)", "2026-11-03", ra_q3)
cat_done(r, lambda e: e.startswith("FAYUVI PRV sale"), "Closed Nov 20: $203M gross", "2026-11-20", ra_prv)
r["catalyst"] = "DTX301 (OTC) Ph3 second primary endpoint 1H27; GENGLYCOS/FAYUVI launches; 2027 GAAP profitability guide"
r["call_reason"] = ("Crysvita ($109M of $173M Q3 revenue) anchors a $730-760M FY26 guide; GENGLYCOS and FAYUVI launched, both PRVs sold "
                    "(~$350M net), R&D cut 50%+ for 2027 profitability; UX701 and GTX-102 stopped.")
r["inputs_reviewed"] = R

# ---------------- STRO
r = IX["STRO"]
st_q3 = SEC + "1382101/000119312526458641/stro-ex99_1.htm"
st_10q = SEC + "1382101/000119312526458680/stro-20260930.htm"
r["debt"] = 0
r["debt_note"] = ("$249M deferred royalty obligation is Blackstone's non-recourse purchase of the Vaxcyte royalty (2023); repaid only "
                  "from royalties Blackstone receives, not valued by us, so not debt")
r["cash"] = 152.2e6
r["cash_note"] = "$142.2M at 9/30 + $10M Astellas milestone received Oct 2026; runway into 1H28"
r["net_price"] = 150000
r["peak_basis"] = "TF-ADC: ~4K pts/yr across TF-high tumors x $150K (Tivdak shows a small TF market)"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.5, "why": "Tissue Factor ADC approved (tisotumab vedotin, cervical cancer)", "src": st_q3},
]
r["cat_sched"] = [e for e in r.get("cat_sched") or [] if e.get("e") in ("STRO-004 STRIVE-01 update + expansion cohorts",) or not e.get("e", "").startswith("STRO-004")]
cat_add(r, {"t": "1H27", "e": "STRO-004 STRIVE-01 update + expansion cohorts", "k": 1, "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 3, "st": "up", "src": st_q3})
cat_add(r, {"t": "early 27", "e": "STRO-227 (PTK7 dual-payload ADC) Ph1 start", "s": "2027-01-01", "d": "2027-04-30", "lab": "early 27", "p": 1, "st": "up", "src": st_q3})
cat_add(r, {"t": "2H27", "e": "STRO-006 (ITGB6 ADC) initial Ph1 data", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": st_q3})
r["call_reason"] = ("Trades near cash ($152M incl. the Oct Astellas milestone); the $249M Blackstone royalty liability is non-recourse. "
                    "STRO-004 (TF ADC, Ph1) has confirmed PRs in three tumor types but no response rates yet.")
r["inputs_reviewed"] = R

# ---------------- VRDN
r = IX["VRDN"]
vr_q3 = SEC + "1590750/000119312526446200/d176865dex991.htm"
vr_008 = SEC + "1590750/000119312526452665/d106932dex991.htm"
vr_10q = SEC + "1590750/000159075026000022/vrdn-20260930.htm"
r["debt_note"] = "$250M 1.75% converts due 2032 (carrying $242M) + DRI revenue-interest liability $122M (7.5% of US sales to $600M)"
r["peak_sales"] = 1.5e9
r["peak_basis"] = "~4.3K TED courses/yr x $350K (IV Lumvoa + SC elegrobart); Tepezza ~5K courses/yr"
r["pos_comm"] = 0.55
r["pos_comm_why"] = "First launch quarter $24.7M, >100 pts; must take share from Tepezza; elegrobart BLA 1Q27"
progs = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).startswith("VRDN-008")]
progs.append(fw_pos({"name": "VRDN-008 (half-life-extended FcRn) MG and other IgG diseases", "peak": 1.0e9, "pos": 0.2, "y": 4,
              "stage": "Phase 1", "kind": "pipeline", "ta": "Neuro", "prevalence": 80000,
              "odds_ev": [{"f": "mechanism_validated", "lr": 2.5, "why": "FcRn inhibition approved in gMG (efgartigimod, rozanolixizumab, nipocalimab)", "src": vr_008}],
              "note": "HV Ph1: Q8W SC IgG lowering; registrational MG trial from mid-2027; late FcRn entrant"}))
r["programs"] = progs
cat_add(r, {"t": "mid-27", "e": "VRDN-008 registrational MG trial start", "s": "2027-04-01", "d": "2027-09-30", "lab": "mid-27", "p": 2, "st": "up", "src": vr_008})
r["call_reason"] = ("Lumvoa's first launch quarter brought $24.7M (>100 patients); elegrobart SC BLA 1Q27 and VRDN-008 (Q8W FcRn) "
                    "registrational MG start mid-2027 add to a TED franchise that must take share from Tepezza.")
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))

# ---------------- partners.json (lead terms; only these tickers' keys)
pp = root / "data/partners.json"; P = json.load(open(pp))
P["BRVE"] = {"program": "BHB-1893 (from Hengrui)", "books_sales": "Braveheart (ex-Greater China)", "roy_out": 0.075,
             "src": "10-Q Q3 2026 (Nov 10 2026)", "date": "2026-11-10",
             "why": "Braveheart pays Hengrui tiered 5-10% royalties (7.5% midpoint) plus up to $1.0B of sales milestones (not charged); Hengrui keeps Greater China."}
P["ERAS"] = {"program": "ERAS-0015 (from Joyo)", "books_sales": "Erasca (ex-mainland China/HK/Macau)", "roy_out": 0.04,
             "src": "10-Q Q3 2026 (Nov 12 2026)", "date": "2026-11-12",
             "why": "Erasca pays Joyo low- to mid-single-digit tiered royalties (~4%) plus up to $57.5M development/regulatory and $125M sales milestones (not charged)."}
P["ORKA"] = {"program": "ORKA-001 (from Paragon)", "books_sales": "Oruka", "roy_out": 0.02,
             "src": "10-Q Q3 2026 (Nov 9 2026)", "date": "2026-11-09",
             "why": "Oruka pays Paragon a low single-digit royalty (~2%) on ORKA-001 net sales."}
json.dump(P, open(pp, "w"), ensure_ascii=False, indent=1)

# ---------------- theses.json (these tickers only)
tp = root / "data/theses.json"; T = json.load(open(tp)); TH = T["theses"]
if "STRO" in TH:
    TH["STRO"]["th_view"] = ("Not a strong short: the stock trades near its $152M cash, and the $249M Blackstone royalty liability is "
                             "non-recourse. STRO-004 has no disclosed response rates yet.")
if "ERAS" in TH:
    TH["ERAS"]["th_view"] = "Not a short: ERAS-0015 confirmed ORR 44% in 2L+ G12X PDAC and 58% in post-IO NSCLC (Nov 20), with no discontinuations."
    TH["ERAS"]["th_cat"] = ("ERAS-0015 expansion and combination data (1H27) and the 1L PDAC Ph3 start. We would short if confirmed "
                            "responses fall below ~35% in PDAC or durability trails daraxonrasib.")
if "MLTX" in TH:
    TH["MLTX"]["th_cat"] = ("HS PDUFA Sep 30 2027 (standard review, no advisory committee). We would change our mind on a CRL citing "
                            "VELA-2 or on launch pricing well below Bimzelx.")
if "KYMR" in TH:
    TH["KYMR"]["th_cat"] = TH["KYMR"]["th_cat"].replace("The $1.5B offering (Nov 23)", "The $1.75B offering (Nov 24)")
    for n in TH["KYMR"].get("ceo_notes") or []:
        n["t"] = n["t"].replace("a $1.5B offering", "a $1.75B offering")
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-o3 patch applied: ABUS ARQT BRVE CRSP ERAS IFRX KYMR MLTX ORKA RARE STRO VRDN")
