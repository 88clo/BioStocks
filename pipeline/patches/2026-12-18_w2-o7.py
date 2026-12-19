"""Dec 18 2026, wave 2 (w2-o7): full review of Watch/Avoid names ACRS ASND CBIO CUE FATE IMTX LCTX MOLN PCVX RLMD TGTX WHWK.
Protocol: an independent view from primary sources first (Q3 2026 8-K/6-K/10-Q on EDGAR, post-quarter 8-Ks/424Bs), then
reconciled with our inputs. Only sourced errors are changed. Odds are recorded as evidence (r.odds_ev / p.odds_ev) for
scripts/odds_framework.py; a name with no citable evidence gets the framework base rate. Idempotent (sets values, never adds twice).
Main sources:
- ACRS Q3 10-Q (Oct 2026 offering, net $46.7M): https://www.sec.gov/Archives/edgar/data/1557746/000110465926123374/acrs-20260930x10q.htm
- ASND EC approval of YUVIWEL, 6-K Dec 11 2026: https://www.sec.gov/Archives/edgar/data/1612042/000119312526493920/d122456d6k.htm
- CBIO $250M offering at $22 (Dec 2 2026): https://www.sec.gov/Archives/edgar/data/1253689/000162828026077305/crescent-prospectussupplem.htm
- CUE CSU Ph2 topline: https://www.sec.gov/Archives/edgar/data/1645460/000119312526396094/d21238dex991.htm
- FATE Q3: https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm
- IMTX Q3 6-K / ESMO 2026: https://www.sec.gov/Archives/edgar/data/1809196/000119312526454401/imtx-ex99_1.htm ,
  https://www.sec.gov/Archives/edgar/data/1809196/000095010326016136/dp255472_ex9901.htm
- LCTX Q3 10-Q (Roche terms): https://www.sec.gov/Archives/edgar/data/876343/000119312526458487/lctx-20260930.htm
- MOLN NACLC data Dec 4 / Pentrix Dec 10: https://www.sec.gov/Archives/edgar/data/1745114/000117184326007903/exh_991.htm ,
  https://www.sec.gov/Archives/edgar/data/1745114/000117184326007986/exh_991.htm
- PCVX OPUS-1 / infant Ph2: https://www.sec.gov/Archives/edgar/data/1649094/000119312526413168/d21202dex991.htm ,
  https://www.sec.gov/Archives/edgar/data/1649094/000119312526482980/d171432dex991.htm
- RLMD Q3: https://www.sec.gov/Archives/edgar/data/1553643/000121390026118933/ea031205701ex99-1.htm
- TGTX Q3: https://www.sec.gov/Archives/edgar/data/1001316/000162828026071870/q3-26earningsprxexx991.htm
- WHWK Q3: https://www.sec.gov/Archives/edgar/data/1422142/000119312526452704/whwk-ex99_1.htm
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
from odds_framework import compute  # base rates for programs without citable evidence

p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
pp = root / "data/partners.json"; PA = json.load(open(pp))
PM = "https://pubmed.ncbi.nlm.nih.gov/"
SRC = {
 "ACRS_10Q": "https://www.sec.gov/Archives/edgar/data/1557746/000110465926123374/acrs-20260930x10q.htm",
 "ACRS_052": "https://www.sec.gov/Archives/edgar/data/1557746/000110465926118952/acrs-ex99d1.htm",
 "ASND_EC": "https://www.sec.gov/Archives/edgar/data/1612042/000119312526493920/d122456d6k.htm",
 "ASND_Q3": "https://www.sec.gov/Archives/edgar/data/1612042/000119312526456989/d80569dex991.htm",
 "CBIO_424": "https://www.sec.gov/Archives/edgar/data/1253689/000162828026077305/crescent-prospectussupplem.htm",
 "CBIO_Q3": "https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm",
 "CUE_P2": "https://www.sec.gov/Archives/edgar/data/1645460/000119312526396094/d21238dex991.htm",
 "CUE_Q3": "https://www.sec.gov/Archives/edgar/data/1645460/000119312526463741/cue-ex99_1.htm",
 "FATE_Q3": "https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm",
 "IMTX_Q3": "https://www.sec.gov/Archives/edgar/data/1809196/000119312526454401/imtx-ex99_1.htm",
 "IMTX_ESMO": "https://www.sec.gov/Archives/edgar/data/1809196/000095010326016136/dp255472_ex9901.htm",
 "LCTX_10Q": "https://www.sec.gov/Archives/edgar/data/876343/000119312526458487/lctx-20260930.htm",
 "LCTX_Q3": "https://www.sec.gov/Archives/edgar/data/876343/000119312526458377/lctx-ex99_1.htm",
 "MOLN_Q3": "https://www.sec.gov/Archives/edgar/data/1745114/000174511426000033/pr_molecularpartnersxq3202.htm",
 "MOLN_NACLC": "https://www.sec.gov/Archives/edgar/data/1745114/000117184326007903/exh_991.htm",
 "MOLN_PENTRIX": "https://www.sec.gov/Archives/edgar/data/1745114/000117184326007986/exh_991.htm",
 "PCVX_OPUS1": "https://www.sec.gov/Archives/edgar/data/1649094/000119312526413168/d21202dex991.htm",
 "PCVX_INF": "https://www.sec.gov/Archives/edgar/data/1649094/000119312526482980/d171432dex991.htm",
 "RLMD_Q3": "https://www.sec.gov/Archives/edgar/data/1553643/000121390026118933/ea031205701ex99-1.htm",
 "TGTX_Q3": "https://www.sec.gov/Archives/edgar/data/1001316/000162828026071870/q3-26earningsprxexx991.htm",
 "WHWK_Q3": "https://www.sec.gov/Archives/edgar/data/1422142/000119312526452704/whwk-ex99_1.htm",
}
YRS = {"Preclinical": 10, "Phase 1": 8, "Phase 1/2": 7, "Phase 2": 6, "Phase 2/3": 4, "Phase 3": 3, "Filed": 1}

def progs(t, add):
    """Set judged programs by name (replace a same-named entry), idempotent."""
    r = R[t]; P = list(r.get("programs") or [])
    for x in add:
        x = dict(x); x.setdefault("kind", "pipeline"); x.setdefault("y", YRS.get(x.get("stage"), 6))
        if "pos" not in x:  # no citable evidence: the framework base rate for the program's stage/area/modality
            c = compute(x["stage"], x.get("ta") or r.get("ta"), x.get("modality") or r.get("modality"), x["name"], r.get("prevalence"), x.get("odds_ev"))
            x["pos"] = c["pos_fw"] if x.get("odds_ev") else c["pos_base"]
        P = [q for q in P if q.get("name") != x["name"]] + [x]
    r["programs"] = P

def text(t, s):
    R[t]["call_reason"] = s
    if t in TH.get("theses", {}): TH["theses"][t]["th_view"] = s

def cat_done(t, match, out, dd, src):
    for c in R[t].get("cat_sched") or []:
        if match in (c.get("e") or ""): c.update({"st": "done", "out": out, "dd": dd, "src": src}); c.pop("note", None)

def cat_set(tk, e, **kw):
    L = [c for c in (R[tk].get("cat_sched") or []) if c.get("e") != e]
    L.append(dict({"e": e}, **kw)); R[tk]["cat_sched"] = L

def cat_drop(t, match):
    R[t]["cat_sched"] = [c for c in (R[t].get("cat_sched") or []) if match not in (c.get("e") or "")]

def base_pos(t):
    r = R[t]; c = compute(r.get("stage"), r.get("ta"), r.get("modality"), r.get("drug"), r.get("prevalence"), None, r.get("odds_stage_override"))
    return c["pos_base"]

# ---------------- ACRS ----------------
# Cash excluded the October offering although fd_shares (165.1M) already counts its 7.8M shares + 6.5M pre-funded warrants.
R["ACRS"]["cash"] = 251.3e6
R["ACRS"]["cash_note"] = "$204.6M at Sep 30 2026 + $46.7M net from the Oct 2026 offering (10-Q subsequent events)"
R["ACRS"]["odds_ev"] = [
  {"f": "mechanism_validated", "why": "IL-4Ra blockade (dupilumab) won Ph3 and approval in EoE; ATI-052 adds TSLP", "src": PM + "36546624/"},
  {"f": "rct_ph2_positive", "lr": 1.2, "why": "Placebo-controlled Ph1b in AD: 45% placebo-adj EASI at wk8; small, other indication", "src": SRC["ACRS_052"]}]
R["ACRS"].pop("pos_override_why", None)
# ATI-450 (zunsemetinib): company RA/PsA/HS trials ended; only two WashU investigator-sponsored oncology trials remain.
progs("ACRS", [{"name": "ATI-450 (zunsemetinib)", "stage": "Phase 1", "peak": 0, "pos": 0,
  "note": "Not company-developed: only investigator-sponsored oncology trials (NCT06648434, NCT06374459); not on the pipeline page"}])
text("ACRS", "Bosakitug failed AD (Nov 16). Value is ATI-052 (EoE Ph2b start 1Q27, after a positive placebo-controlled Ph1b) "
     "and modzatinib (lichen planus Ph2b started); ~$251M of cash after the October raise funds to 1H29, so not a short.")

# ---------------- ASND ----------------
cat_done("ASND", "European Commission decision on YUVIWEL", "EC approved YUVIWEL (achondroplasia, age 2+, orphan exclusivity)", "2026-12-10", SRC["ASND_EC"])
cat_done("ASND", "EMA decision on YUVIWEL", "EC approved YUVIWEL (achondroplasia, age 2+)", "2026-12-10", SRC["ASND_EC"])
cat_set("ASND", "reACHin pivotal topline: TransCon CNP in infants 0-<2 (achondroplasia)", t="3Q27", s="2027-07-01", d="2027-09-30", lab="3Q27", p=3, st="up")
R["ASND"]["catalyst"] = "YUVIWEL EU launch (Germany) Q1 2027 after the Dec 10 EC approval; reACHin infant pivotal data Q3 2027"
R["ASND"]["pos_comm_why"] = ("YORVIPATH EUR291M in Q3 (+103%) is a ~$1.4B run-rate vs ~$3.5B of our $5.5B peak; YUVIWEL US launch "
                             "(~340 enrollments) plus EU approval Dec 10; 2026 operating cash flow >= EUR600M")
text("ASND", "YORVIPATH grew 103% to EUR291M in Q3 and 2026 operating cash flow is guided to at least EUR600M; YUVIWEL won EU "
     "approval on Dec 10 (launch Q1 2027).")

# ---------------- CBIO ----------------
# Dec 2 2026 offering: 11,363,637 shares at $22.00, $250.0M gross, $235.0M before expenses; neither cash nor shares had it.
R["CBIO"]["cash"] = 289.4e6 + 234.5e6
R["CBIO"]["cash_note"] = "$289.4M at Sep 30 2026 + ~$234.5M net from the Dec 2026 offering (11.36M shares at $22; option not counted)"
R["CBIO"].setdefault("inputs", {})
if R["CBIO"]["inputs"].get("fd_shares_m", 0) < 50:
    R["CBIO"]["inputs"]["fd_shares_m"] = round(R["CBIO"]["inputs"].get("fd_shares_m", 45.68) + 11.364, 3)
R["CBIO"]["inputs"]["events"] = "Dec 2026: $250M offering at $22 (11.36M shares); cash and FD shares include it"
R["CBIO"]["mc"] = R["CBIO"]["price"] * R["CBIO"]["inputs"]["fd_shares_m"] * 1e6
R["CBIO"]["odds_ev"] = [
  {"f": "mechanism_validated", "lr": 1.3, "why": "PD-1xVEGF class beat pembrolizumab in a Ph3 (ivonescimab HARMONi-2, China only)", "src": PM + "40057343/"}]
R["CBIO"].pop("pos_override_why", None)
text("CBIO", "CR-001 is a late PD-1xVEGF bispecific: 125+ patients dosed but no efficacy shown until 1L NSCLC data (up to 12 "
     "patients) in Q1 2027, behind ivonescimab and several big-pharma rivals; the Dec raise gives ~$524M of cash.")

# ---------------- CUE ----------------
R["CUE"]["odds_ev"] = [
  {"f": "rct_ph2_positive", "lr": 1.5, "why": "Ph2 RCT n=145: HSS7=0 54% vs 11% placebo; China-only, arms of 18-37", "src": SRC["CUE_P2"]},
  {"f": "mechanism_validated", "why": "Anti-IgE (omalizumab) won Ph3 and approval in CSU", "src": PM + "23432142/"},
  {"f": "financing_risk", "lr": 0.8, "why": "$57.9M cash cannot fund a Ph2b/3 plus food-allergy Ph2", "src": SRC["CUE_Q3"]}]
R["CUE"].pop("pos_override_why", None)
cat_done("CUE", "CUE-221 (long-acting anti-IgE) CSU Ph2 (China)", "Positive: HSS7=0 54% (4 mg/kg) vs 11% placebo; UAS7=0 met at 4 mg/kg", "2026-09-21", SRC["CUE_P2"])
text("CUE", "CUE-221 beat placebo in a 145-patient randomized CSU Phase 2 (complete hive resolution 54% vs 11%); the next "
     "trials (Ph2b/3 CSU, food-allergy Ph2) are not funded by $58M of cash, so a raise comes first.")
R["CUE"]["val_note"] = "Odds from the framework: positive randomized CSU Ph2 and the validated anti-IgE mechanism, less financing risk."

# ---------------- FATE ----------------
R["FATE"]["indication"] = "Lupus nephritis (RECLAIM-LN, registrational Ph2); SLE and systemic sclerosis (Ph1)"
R["FATE"]["pool_key_fixed"] = "ln"; R["FATE"]["prevalence"] = 100000
R["FATE"]["peak_basis"] = "~3.2K refractory LN pts/yr x $350K one-time = $1.1B (LN pool 100K US)"
R["FATE"]["odds_ev"] = [
  {"f": "single_arm_only", "lr": 0.7, "why": "Single-arm; only 2 LN patients with month-6 data on the chosen regimen", "src": SRC["FATE_Q3"]},
  {"f": "regulator_agreed", "why": "RECLAIM-LN design (53 pts, CRR wk26) set with FDA under RMAT", "src": SRC["FATE_Q3"]}]
R["FATE"].pop("pos_override_why", None)
cat_done("FATE", "RECLAIM-LN dosing", "First patient treated Aug 2026; 17 sites open", "2026-08-31", SRC["FATE_Q3"])
cat_done("FATE", "DL2 SLE data", "ASN Oct 2026: 2/2 LN pts with M6 follow-up had CRR/PERR; 29 pts, no ICANS/GvHD", "2026-10-25", SRC["FATE_Q3"])
text("FATE", "FT819's registrational RECLAIM-LN (single-arm, ~53 patients, renal response at week 26) has dosed since August, "
     "but only 2 lupus-nephritis patients have 6-month data; $139M of cash to mid-2028 plus a $100M ATM.")

# ---------------- IMTX ----------------
R["IMTX"]["odds_ev"] = [
  {"f": "single_arm_only", "lr": 0.9, "why": "Ph1b single-arm; SUPRAME randomizes vs investigator's choice (weak control)", "src": SRC["IMTX_Q3"]}]
R["IMTX"].pop("pos_override_why", None)
cat_drop("IMTX", "SUPRAME Ph3 PFS analysis (melanoma)")
progs("IMTX", [
  {"name": "IMA402 (PRAME TCR bispecific, Ph1b)", "stage": "Phase 1", "peak": 1.2e9, "ta": "Cancer skin", "modality": "Bispecific & multispecific",
   "odds_ev": [{"f": "mechanism_validated", "lr": 1.3, "why": "TCR bispecific class has Ph3 OS benefit (tebentafusp); PRAME target unproven", "src": PM + "34551229/"}],
   "note": "cORR 32% (7/22) PRAME-high melanoma, mDOR 12.5 mo; off-the-shelf; HLA-A*02:01 only"},
  {"name": "IMA203CD8 (PRAME TCR-T, all PRAME+ tumors)", "stage": "Phase 1", "peak": 6.0e8, "ta": "Cancer gyn", "modality": "Cell therapy",
   "note": "cORR 55% in heavily pretreated gynecologic cancers at relevant doses (ESMO 2026); base-rate odds"}])

# ---------------- LCTX ----------------
# OpRegen is Roche/Genentech's: Lineage gets milestones and royalties, but the lead had no partner terms (valued as if owned).
PA["LCTX"] = {"program": "OpRegen (RG6501)", "books_sales": "Roche/Genentech", "terr": 0, "roy_in": 0.12, "dev_share": 0,
  "milestones": 615000000, "src": SRC["LCTX_10Q"], "date": "2026-11-12",
  "why": "Roche has worldwide rights and funds development; Lineage gets up to $615M milestones and tiered double-digit "
         "royalties (12% assumed; Hadasit/IIA pass-through and competitor offsets not modelled)."}
R["LCTX"]["odds_ev"] = [{"f": "single_arm_only", "why": "Open-label Ph1/2a only (12 pts Cohort 4); GAlette Ph2a still enrolling", "src": SRC["LCTX_Q3"]}]
R["LCTX"].pop("pos_override_why", None)
R["LCTX"]["peak_basis"] = "~7.5K GA pts/yr x $100K one-time surgery = $750M Roche sales; we get royalties"
cat_drop("LCTX", "OpRegen (Roche) geographic-atrophy Ph2 data")
cat_drop("LCTX", "GAlette Ph2a data (Genentech-sponsored)")
cat_set("LCTX", "Genentech GAlette Ph2a (OpRegen, GA): enrolling at 17 sites; no data timing guided", t="", st="und", p=1)
R["LCTX"]["catalyst"] = "Genentech's GAlette Ph2a of OpRegen is still enrolling (17 sites); no data timing guided"
progs("LCTX", [{"name": "HUNT1 (hNSC-01, Huntington's disease; Ph1b/2a REGEN4HD)", "stage": "Phase 1/2", "peak": 4.0e8, "ta": "Neuro",
  "modality": "Cell therapy", "note": "Acquired Nov 12 2026; 6 patients dosed at UC Irvine, CIRM-funded; base-rate odds"}])
text("LCTX", "Strong short: OpRegen belongs to Roche (Lineage gets royalties and milestones), its vision gains come from small "
     "uncontrolled cohorts, Genentech's Ph2a has no data date, and cash is {cash}.")

# ---------------- MOLN ----------------
# Net price $50K was an under-count for a 4-cycle alpha radioligand course (Pluvicto/Lutathera-class pricing).
R["MOLN"]["net_price"] = 150000; R["MOLN"]["peak_sales"] = 4.5e8
R["MOLN"]["peak_basis"] = "~3K 2L+ DLL3+ SCLC pts/yr US+EU5 (10% of 30K) x $150K course = $450M"
R["MOLN"]["odds_ev"] = [
  {"f": "mechanism_validated", "lr": 1.5, "why": "DLL3 validated in SCLC (tarlatamab Ph3 OS win); radioligand route unproven", "src": PM + "40454646/"},
  {"f": "financing_risk", "lr": 0.85, "why": "CHF57.5M cash funds operations only into late 2027; 44% headcount cut", "src": SRC["MOLN_Q3"]}]
R["MOLN"].pop("pos_override_why", None)
cat_done("MOLN", "MP0712 initial safety data at NACLC", "7 pts at DL1-2: no DLTs, grade 1-2 AEs only; DL3 (150 MBq) open", "2026-12-04", SRC["MOLN_NACLC"])
cat_set("MOLN", "MP0712 efficacy data (Ph1/2a, SCLC)", t="2027", s="2027-01-01", d="2027-12-31", lab="2027", p=1, st="up", k=1)
R["MOLN"]["catalyst"] = "MP0712 efficacy and further safety data through 2027 (dose level 3 open)"
progs("MOLN", [{"name": "MP0533 (CD33/CD123/CD70 T-cell engager, AML; Pentrix Bio 65%)", "stage": "Phase 1", "peak": 6.0e8,
  "ta": "Cancer blood", "modality": "Bispecific & multispecific", "partner": {"terr": 1, "split": 0.65, "dev_share": 0},
  "note": "Spun into Pentrix Bio (MOLN 65% + royalties; outside investors fund it); frontline AZA/VEN combo dosing 1H27"}])
text("MOLN", "MP0712 (DLL3 alpha radioligand) has only safety data in 7 patients; efficacy comes through 2027, and cash "
     "(~$69M) lasts only into late 2027.")

# ---------------- PCVX ----------------
# Lead peak was $6.25B (whole Prevnar-sized market) while its basis said ~$3.0B; infant is a separate, earlier program.
R["PCVX"]["peak_sales"] = 3.5e9
R["PCVX"]["peak_basis"] = "Adult VAX-31: ~14M doses/yr US+ex-US x $250 = $3.5B; infant valued as its own program"
R["PCVX"]["odds_ev"] = [
  {"f": "pivotal_positive", "lr": 3.5, "why": "OPUS-1 (n=4,047) met all co-primaries; serotypes 3/12F missed 0.667 vs PCV21", "src": SRC["PCVX_OPUS1"]}]
R["PCVX"].pop("pos_override_why", None)
progs("PCVX", [{"name": "VAX-31 infant (Ph2 positive at Optimized Dose; Ph3 prep)", "stage": "Phase 2", "peak": 2.5e9,
  "odds_ev": [{"f": "rct_ph2_positive", "lr": 1.3, "why": "Randomized vs PCV20: optimized dose met PD3 IgG benchmark; 4 shared serotypes missed", "src": SRC["PCVX_INF"]},
              {"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "Same vaccine met adult pivotal OPUS-1", "src": SRC["PCVX_OPUS1"]}],
  "note": "US+ex-US infant PCV share; remaining Ph2 (OPA, booster) 2Q27, then End-of-Ph2 meeting"}])
R["PCVX"]["catalyst"] = "OPUS-2 and OPUS-3 Ph3 topline (1H 2027); BLA planned 1H 2028; infant Ph2 OPA/booster data 2Q27"

# ---------------- RLMD ----------------
R["RLMD"]["odds_ev"] = [
  {"f": "mechanism_validated", "lr": 2.5, "why": "Intravesical gemcitabine (TAR-200) approved in BCG-unresponsive CIS on single-arm CR", "src": PM + "40737582/"},
  {"f": "regulator_agreed", "why": "Written FDA alignment on two registrational paths (single-arm 2L CIS; randomized IR)", "src": SRC["RLMD_Q3"]},
  {"f": "single_arm_only", "lr": 0.9, "why": "Single-arm Ph2, n=51 (BCG-unresponsive n=23)", "src": SRC["RLMD_Q3"]},
  {"f": "cmc_risk", "lr": 0.9, "why": "US IND gated on the NDV-01 CMC package (due YE2026)", "src": SRC["RLMD_Q3"]}]
R["RLMD"].pop("pos_override_why", None)
cat_drop("RLMD", "Sepranolone Ph2 initiation in Prader-Willi")
cat_set("RLMD", "Sepranolone IND (YE2026), then Ph2b in Prader-Willi syndrome", t="1H27", s="2027-01-01", d="2027-06-30", lab="1H27", p=2, st="up")
progs("RLMD", [{"name": "Sepranolone (Prader-Willi syndrome; Ph2b on IND clearance)", "stage": "Phase 2", "peak": 3.0e8, "ta": "Neuro",
  "modality": "Small molecule", "note": "IND by YE2026; base-rate odds"}])

# ---------------- TGTX ----------------
R["TGTX"]["peak_sales"] = 2.0e9
R["TGTX"]["peak_basis"] = "~30K US pts (~15% of anti-CD20-treated RMS) x $67K net = $2.0B; run-rate ~$1B, +52% y/y"
R["TGTX"]["pos_comm_why"] = ("BRIUMVI US $232.6M in Q3 (+52%), 2026 guidance raised to ~$1B total: half of our $2.0B peak "
                             "already; risks are Ocrevus SC/biosimilars and the SC Ph3 (YE26/early 27)")
for c in R["TGTX"].get("cat_sched") or []:
    if "SubQ BRIUMVI Ph3 topline" in (c.get("e") or ""): c.update({"d": "2027-03-31", "lab": "YE26/1Q27"}); c.pop("note", None)
text("TGTX", "BRIUMVI sold $232.6M in the US in Q3 (+52%) and 2026 revenue guidance rose to ~$1B; at {cap} the market pays "
     "about five times our $2.0B peak sales in a crowded anti-CD20 MS market, ahead of subcutaneous Phase 3 data.")

# ---------------- WHWK ----------------
# Net price $13K was a unit error for an ADC course; peak rebuilt.
R["WHWK"]["net_price"] = 120000; R["WHWK"]["peak_sales"] = 6.0e8
R["WHWK"]["peak_basis"] = "~5K 2L+ PTK7+ NSCLC/ovarian/endometrial pts/yr x $120K ADC course = $600M"
R["WHWK"]["pos"] = base_pos("WHWK"); R["WHWK"].pop("odds_ev", None)
progs("WHWK", [
  {"name": "HWK-016 (MUC16 ADC, ovarian; Ph1)", "stage": "Phase 1", "peak": 6.0e8, "note": "Ph1 dose escalation; data 1H27; WuXi in-license"},
  {"name": "HWK-206 (biparatopic SEZ6 ADC, SCLC; Ph1, Fast Track)", "stage": "Phase 1", "peak": 4.0e8, "note": "Ph1 started Q3 2026; data YE27"}])
text("WHWK", "HWK-007 (PTK7 ADC) has no human data yet (first Phase 1 data 1H27, with HWK-016); three early ADCs and "
     "{cash} of cash to 2H28 against the current value.")

for t in ("ACRS", "ASND", "CBIO", "CUE", "FATE", "IMTX", "LCTX", "MOLN", "PCVX", "RLMD", "TGTX", "WHWK"):
    R[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
json.dump(PA, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o7 review applied")
