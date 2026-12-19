"""Dec 18 2026, wave 2 (w2-a8): odds framework evidence for AKTS AUTL CHRS EVMN INBX MLYS OVID RZLT TLX ZBIO, plus sourced fixes.
Evidence comes from the filings already used in today's reviews (Q3 2026 releases, later 8-Ks/6-Ks). Run scripts/odds_framework.py after.
Where pos_fw differs from our judged pos by >10 points the decision is recorded below.

Fixes (sourced):
- ZBIO cash $708.9M -> $647.1M: the stored figure added long-term investments ($61.8M) twice; Q3 release total is $647.1M.
- CHRS cash $64M -> $94M: Dec 2 2026 Intas/Accord settlement paid $30.0M immediately (8-K Ex.99.1).
- RZLT: lead split. Tumor HI (upLIFT positive, 14/16, p<0.0001) stays the lead at $150M; congenital HI ($150M, sunRIZE Ph3 missed,
  FDA recommended a pre-BLA meeting) becomes its own program, so each gets its own odds instead of one blended 65%.
- MLYS: peak $1.2B kept, basis rebuilt from first principles: Baxfendy WAC $10.8K/yr (Fierce/ICER) -> ~$6K net; ~20M US
  uncontrolled despite treatment (company), class ~3% at peak (~600K), lorundrostat ~1/3 (~200K) x $6K = ~$1.2B US.
- TLX: Zircaix (TLX250-Px) BLA resubmitted Dec 16 2026 (6-K); ITM general meeting resolutions all carried Dec 1 (6-K); stale key catalyst replaced.
- OVID: OV329 focal Ph2 is enrolling (Q3 release), the "initiation 2H26" row is done.
- INBX call_reason was a broken fragment (", upgrade: ...") contradicting the Short; rewritten.
- EVMN val_note said peak $0.8B; the peak is $560M.
- Decisions where pos_fw moved >10 pts: EVMN 15%->31% (randomized Ph2a positive; the 15% came from a removed cap), TLX250
  75%->88% (Ph3 efficacy positive, CRLs were manufacturing-only and it is resubmitted), RZLT lead 65%->89% (tumor HI only after the split).
  ZBIO SLE keeps a judged 4% (override: no funded SLE trial).
- CHRS ta "Cancer lung" -> "Cancer solid" (nasopharyngeal carcinoma is a head & neck cancer).
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-18"

U = {
 "AKTS_q3": "https://www.sec.gov/Archives/edgar/data/2035832/000119312526457045/ck0002035832-ex99_1.htm",
 "AUTL_q3": "https://www.sec.gov/Archives/edgar/data/1730463/000173046326000141/autlex-991pr111026.htm",
 "CART_SLE": "https://doi.org/10.1056/NEJMoa2308917",
 "CHRS_set": "https://www.sec.gov/Archives/edgar/data/1512762/000110465926133632/chrs-ex99d1.htm",
 "EVMN_eadv": "https://www.sec.gov/Archives/edgar/data/2044725/000119312526409865/evmn-ex99_1.htm",
 "INBX_bla": "https://www.sec.gov/Archives/edgar/data/2007919/000200791926000033/exhibit991-pressreleasebla.htm",
 "INBX_hex": "https://www.sec.gov/Archives/edgar/data/2007919/000200791926000047/exhibit991-pressreleasesep.htm",
 "BAX_appr": "https://www.pharmexec.com/view/fda-baxdrostat-uncontrolled-hypertension",
 "BAX_price": "https://www.fiercepharma.com/pharma/azs-baxfendy-not-worth-its-price-tag-icer-says",
 "MLYS_q3": "https://www.sec.gov/Archives/edgar/data/1933414/000193341426000142/mlys2026q38kex991.htm",
 "OVID_q3": "https://www.sec.gov/Archives/edgar/data/1636651/000162828026072494/ovidexhibit9912026-q3.htm",
 "RZLT_dec16": "https://www.sec.gov/Archives/edgar/data/1509261/000110465926137927/tm2632058d1_ex99-1.htm",
 "RZLT_mar24": "https://www.sec.gov/Archives/edgar/data/1509261/000110465926033592/tm269642d1_ex99-1.htm",
 "RZLT_oct5": "https://www.sec.gov/Archives/edgar/data/1509261/000110465926113503/tm2626976d1_ex99-1.htm",
 "TLX_q3": "https://www.sec.gov/Archives/edgar/data/2007191/000162828026066581/a20261021q32026businessu.htm",
 "TLX_zir": "https://www.sec.gov/Archives/edgar/data/2007191/000162828026079375/telixfilestlx250-pxzirca.htm",
 "TLX_gm": "https://www.sec.gov/Archives/edgar/data/2007191/000162828026076324/",
 "ZBIO_q3": "https://www.sec.gov/Archives/edgar/data/1953926/000110465926123035/tm2628936d1_ex99-1.htm",
 "ZBIO_sle": "https://www.sec.gov/Archives/edgar/data/1953926/000110465926132606/tm2630810d1_ex99-1.htm",
 "UPLIZNA": "https://doi.org/10.1056/NEJMoa2409712",
}

def prog(r, name):
    for x in r.get("programs") or []:
        if x.get("name") == name: return x
    raise KeyError(f"{r['ticker']}: program {name!r} not found")

def lead_ev(t, ev, override=None):
    r = R[t]; r["odds_ev"] = ev
    if override: r["pos_override_why"] = override
    else: r.pop("pos_override_why", None)

# ---------------- AKTS: AKY-1189 Ph1 (Ac-225 Nectin-4). fw ~11% vs judged 12%: accept.
lead_ev("AKTS", [
  {"f": "mechanism_validated", "why": "Nectin-4 validated by enfortumab vedotin; alpha emitters approved (Ra-223); no AKY-1189 efficacy yet", "src": U["AKTS_q3"]}])
x = prog(R["AKTS"], "AKY-2519 (Ac-225 B7-H3) — Ph1b in mCRPC and NSCLC, data 2027")
x["odds_ev"] = [{"f": "mechanism_validated", "lr": 1.3, "why": "B7-H3 has clinical ADC responses but no approved drug; only imaging/dosimetry data", "src": U["AKTS_q3"]}]
x.pop("pos_override_why", None)

# ---------------- AUTL: obe-cel in SLE/LN, Ph2 (LUMINA pivotal Ph2, data 2028). fw ~27% vs judged 20%: accept.
lead_ev("AUTL", [
  {"f": "mechanism_validated", "lr": 1.3, "why": "CD19 CAR-T drug-free SLE remissions (Mueller, NEJM 2024); not yet randomized", "src": U["CART_SLE"]},
  {"f": "regulator_agreed", "lr": 1.2, "why": "RMAT for SLE/LN (Sep 9 2026); LUMINA run as a pivotal Ph2 in LN", "src": U["AUTL_q3"]},
  {"f": "single_arm_only", "why": "CARLYSLE is open-label, small (adults + adolescents)", "src": U["AUTL_q3"]}])

# ---------------- CHRS: approved lead (LOQTORZI) - launch odds stay judged (pos_comm_why already set). Cash fix.
r = R["CHRS"]
r["cash"] = 94.0e6
r["cash_note"] = ("Q3 2026 cash $83.6M less $19.6M TSA payables, plus $30.0M Intas/Accord settlement received Dec 2 2026")
r["cash_src"] = U["CHRS_set"]
r["call_reason"] = ("LOQTORZI sold $14.0M in Q3 (+25% y/y); after a 30% headcount cut and a $30M settlement (Dec 2) there is ~$94M of "
                    "own cash against a $52.6M term loan and $25-30M quarterly burn, so a raise is still likely before casdozokitug data (1H27).")
if r.get("ta") == "Cancer lung": r["ta"] = "Cancer solid"

# ---------------- EVMN: EVO301 Ph2 (Ph2b starts mid-2027). fw ~31% vs judged 15%: framework accepted.
# Why: a randomized Ph2a (n=70) met its primary (EASI -55% vs -22%, p<0.01) with no safety signal; the 15% predates it and was
# set by a removed cap. LR trimmed to 1.5 because it was one IV dose level and Ph2b switches to a new SC formulation.
lead_ev("EVMN", [
  {"f": "rct_ph2_positive", "lr": 1.5, "why": "Ph2a RCT n=70: EASI -55% vs -22% (p<0.01); one IV dose level, Ph2b uses new SC form", "src": U["EVMN_eadv"]}])
R["EVMN"]["val_note"] = ("Peak $0.56B (cut from $3.2B): EASI-75 29% vs 9% at wk 12 after two IV doses, below dupilumab-class depth; "
                         "EVO756 failed in AD and CSU. Odds from the framework: Ph2 base plus a positive randomized Ph2a.")

# ---------------- INBX: ozekibart, Filed (PDUFA Apr 14 2027). fw ~93% vs judged 85%: accept.
lead_ev("INBX", [
  {"f": "regulator_agreed", "lr": 1.1, "why": "Randomized registrational Ph2 accepted; no filing review issues; Fast Track + orphan", "src": U["INBX_bla"]},
  {"f": "surrogate_risk", "lr": 0.85, "why": "PFS-only (HR 0.48, median 5.5 vs 2.7 mo); no OS benefit disclosed", "src": U["INBX_bla"]}])
x = prog(R["INBX"], "INBRX-106 (OX40) + pembro, 1L head and neck (cORR 48% vs 27%)")
x["stage"] = "Phase 2"
x["odds_ev"] = [
  {"f": "rct_ph2_positive", "lr": 1.5, "why": "HexAgon randomized Ph2: cORR 48% vs 27%, mPFS 9.6 vs 4.9 mo, but n=63, no p-value", "src": U["INBX_hex"]},
  {"f": "class_failure", "lr": 0.7, "why": "Company: first OX40 agonist with randomized benefit; earlier OX40 agonists were dropped", "src": U["INBX_hex"]}]
x.pop("pos_override_why", None)
R["INBX"]["call_reason"] = ("Ozekibart's chondrosarcoma BLA (PDUFA Apr 14 2027) rests on randomized ChonDRAgon (PFS HR 0.48), but the "
                            "market is small (~$250M peak); INBRX-106 (cORR 48% vs 27%, n=63) is early, and there is $277M of debt.")

# ---------------- MLYS: lorundrostat, Filed (PDUFA Dec 22 2026). fw ~89% vs judged 90%: accept.
lead_ev("MLYS", [
  {"f": "mechanism_validated", "lr": 2.0, "why": "Same mechanism approved: AstraZeneca's Baxfendy (baxdrostat), May 18 2026", "src": U["BAX_appr"]}])
r = R["MLYS"]
r["net_price"] = 6000; r["treated"] = 200000
r["peak_basis"] = "~20M US uncontrolled; class ~3% at peak, lorundrostat ~1/3 = ~200K x ~$6K net (Baxfendy WAC $10.8K)"
r["val_note"] = ("Peak $1.2B, rebuilt: ~20M US adults uncontrolled despite treatment; aldosterone synthase inhibitors ~3% of them at "
                 "peak (~600K), lorundrostat ~1/3 as #2 behind Baxfendy = ~200K at ~$6K net (Baxfendy WAC $10.8K/yr). Ex-US not valued.")
r["peak_src"] = U["BAX_price"]

# ---------------- OVID: OV329 Ph2 (focal). fw ~20% vs judged 18%: accept.
lead_ev("OVID", [
  {"f": "mechanism_validated", "why": "GABA-AT inhibition is approved (vigabatrin); OV329 TMS cortical inhibition comparable", "src": U["OVID_q3"]}])
for e in R["OVID"].get("cat_sched") or []:
    if "Ph2 DBPC initiation" in str(e.get("e", "")):
        e.update({"st": "done", "out": "Global randomized placebo-controlled Ph2 (7 mg) actively enrolling; readout 2H27", "dd": "2026-11-10",
                  "src": U["OVID_q3"]}); e.pop("note", None)

# ---------------- RZLT: split tumor HI (lead) from congenital HI (program).
r = R["RZLT"]
r["indication"] = "Tumor hyperinsulinism (upLIFT Ph3 positive); congenital HI valued as a separate program"
r["peak_sales"] = 150.0e6; r["net_price"] = 350000
r["peak_basis"] = "Tumor HI ~150 new patients/yr US+EU, chronic use, ~430 patient-years x ~$350K"
lead_ev("RZLT", [
  {"f": "pivotal_positive", "why": "upLIFT Ph3 met primary: 14/16 responders (88%, p<0.0001)", "src": U["RZLT_dec16"]},
  {"f": "single_arm_only", "why": "upLIFT is open-label single-arm (n=16)", "src": U["RZLT_dec16"]}])
r["programs"] = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).startswith("Ersodetug congenital HI")]
r["programs"].append({
  "name": "Ersodetug congenital HI (sunRIZE Ph3 missed; FDA advised pre-BLA meeting)", "peak": 150.0e6, "pos": 0.39, "y": 2,
  "stage": "Phase 3", "kind": "pipeline", "pool_key": "hi_tumor",
  "note": "~2K refractory congenital HI x ~25% x ~$300K; filing on a missed Ph3 plus OLE/CGM data",
  "odds_ev": [
    {"f": "prior_failure_same_drug", "lr": 0.3, "why": "The pivotal sunRIZE Ph3 itself missed primary and key secondary endpoints", "src": U["RZLT_mar24"]},
    {"f": "regulator_agreed", "lr": 1.2, "why": "FDA recommended a pre-BLA meeting (Oct 2026); no agreement data suffice", "src": U["RZLT_oct5"]}]})
r["val_note"] = ("Tumor HI (lead, $150M): upLIFT 14/16, p<0.0001, odds from the framework (~89%). Congenital HI ($150M) is a "
                 "separate program at ~39%: sunRIZE missed, FDA only advised a pre-BLA meeting.")
cs = [e for e in (r.get("cat_sched") or []) if e.get("e") != "congenital HI) 2027"]
r["cat_sched"] = cs

# ---------------- TLX: approved lead (imaging) - launch odds stay judged. TLX250 (Zircaix) program evidence + facts.
r = R["TLX"]
x = prog(r, "TLX250")
x["odds_ev"] = [{"f": "cmc_risk", "lr": 0.5, "why": "Two CRL cycles on third-party manufacturing; resubmitted Dec 16 2026", "src": U["TLX_zir"]}]
x["note"] = "Zircaix (89Zr-girentuximab PET, kidney cancer): BLA resubmitted Dec 16 2026 after CRLs on third-party manufacturing"
x.pop("pos_override_why", None)
r["catalyst"] = "Zircaix BLA resubmitted Dec 16 2026 (decision ~mid-2027); ITM merger closing; ProstACT Global Part 2 (US IND amendment)"
for e in r.get("cat_sched") or []:
    if str(e.get("e", "")).startswith("Dec 1 2026 Telix shareholder vote"):
        e.update({"e": "Telix general meeting on the $1.65B ITM merger (Dec 1 2026)", "t": "Dec 1", "out": "All resolutions carried (poll)",
                  "src": U["TLX_gm"], "dd": "2026-12-01"}); e.pop("k", None)
if not any("Zircaix BLA resubmitted" in str(e.get("e", "")) for e in r.get("cat_sched") or []):
    r["cat_sched"].append({"t": "Dec 16 2026", "e": "Zircaix BLA resubmitted to FDA", "s": "2026-12-16", "d": "2026-12-16", "lab": "Dec 16",
                           "p": 3, "st": "done", "out": "Resubmitted (6-K Dec 16)", "dd": "2026-12-16", "src": U["TLX_zir"]})

# ---------------- ZBIO: obexelimab Filed (PDUFA May 27 2027). fw ~97% vs judged 95%: accept. Cash fix. SLE program override.
lead_ev("ZBIO", [
  {"f": "mechanism_validated", "lr": 1.3, "why": "CD19 B-cell targeting approved in IgG4-RD (inebilizumab, MITIGATE Ph3, NEJM 2025)", "src": U["UPLIZNA"]}])
r = R["ZBIO"]
r["cash"] = 647.1e6
r["cash_note"] = "Cash $177.8M + short-term $407.5M + long-term investments $61.8M = $647.1M (Q3 2026 release)"
r["cash_src"] = U["ZBIO_q3"]
r["indication"] = "IgG4-related disease (IgG4-RD); SLE valued as a separate program"
x = prog(r, "Obexelimab in SLE (Ph2)")
x["stage"] = "Phase 2"; x["pos"] = 0.04; x["prevalence"] = 250000   # SLE is not rare; without this it inherits IgG4-RD's
x["odds_ev"] = [{"f": "prior_failure_same_drug", "lr": 0.3, "why": "SunStone Ph2 missed BICLA; SRI-4 61% vs 48% (p=0.12)", "src": U["ZBIO_sle"]}]
x["pos_override_why"] = ("Framework ~8% assumes development continues; Zenas only says further analysis 'will inform any future "
                         "development in SLE', no funded trial, so ~half that (4%).")

for t in ("AKTS", "AUTL", "CHRS", "EVMN", "INBX", "MLYS", "OVID", "RZLT", "TLX", "ZBIO"):
    R[t]["inputs_reviewed"] = REV
json.dump(D, open(p, "w"), ensure_ascii=False); print("w2-a8 applied: odds evidence for 10 names; ZBIO/CHRS cash, RZLT split, MLYS basis, TLX/OVID catalysts")
