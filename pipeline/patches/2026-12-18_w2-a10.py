"""Dec 18 2026, wave 2 group a10: odds framework evidence for ALLO AVXL CRBP FDMT IRD NBTX PHAR SEPN TRXB ZURA.
Each unapproved lead and judged program gets odds_ev (catalog factors, cited); scripts/odds_framework.py turns it into pos.
Where no catalog factor applies, the framework answer is the base rate (pos := pos_base, computed here with the same code).
Where the framework and the judged pos differ by >10 points, the framework is accepted unless pos_override_why says why not.
Also fixes factual errors found on the way (sourced). Idempotent: sets values; catalysts matched by text.
Sources: SEC 8-K/6-K exhibits (Q3 2026 releases and later), listed per factor below."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
import odds_framework as OF
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
TODAY = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"
U = dict(
    ALLO_Q1=SEC + "1737287/000162828026034583/",
    ALLO_Q3=SEC + "1737287/000162828026071040/",
    ALLO_10Q=SEC + "1737287/000162828026071191/allo-20260930.htm",
    AVXL_EU=SEC + "1314052/000173112226000482/",
    AVXL_OCT=SEC + "1314052/000173112226001351/",
    CRBP_FDA=SEC + "1595097/000119312526144588/",
    CRBP_Q3=SEC + "1595097/000119312526454476/",
    CRBP_OW=SEC + "1595097/000119312526462186/",
    CRBP_TOP=SEC + "1595097/000119312526389829/",
    FDMT_Q3=SEC + "1650648/000119312526458394/",
    IRD_Q3=SEC + "1228627/000162828026072493/",
    IRD_RIO=SEC + "1228627/000114036126039781/",
    NBTX_DEC=SEC + "1760854/000117184326008149/",
    NBTX_MAR=SEC + "1760854/000117184326001999/",
    PHAR_Q3=SEC + "1828316/000182831626000049/a2026q3pressrelease.htm",
    PHAR_CVID=SEC + "1828316/000182831626000055/pharmingreportspositivepha.htm",
    PHAR_PID=SEC + "1828316/000182831626000045/pharmingpresentspositiveph.htm",
    PHAR_RUC=SEC + "1828316/000182831626000053/pharmingtemporarilypausesr.htm",
    PHAR_PDUFA=SEC + "1828316/000182831626000041/pharmingannouncesusfdaacce.htm",
    SEPN_Q3=SEC + "1984086/000119312526453547/",
    TRXB_Q3=SEC + "2139097/000119312526460588/",
    ZURA_HS=SEC + "1855644/000110465926124149/",
    ZURA_Q3=SEC + "1855644/000185564426000012/",
    EVMN="https://biospace.com/press-releases/evommune-reports-third-quarter-2026-financial-results-and-provides-business-highlights",
    REZPEG="https://www.nasdaq.com/articles/nektars-rezolve-ad-phase-2b-study-meets-primary-endpoint-atopic-dermatitis",
    RIMO="https://www.ema.europa.eu/en/medicines/human/EPAR/acomplia",
)

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def ev(f, why, src, lr=None):
    e = {"f": f, "why": why, "src": src}
    if lr is not None: e["lr"] = lr
    return e

def prog(t, prefix):
    for q in IX[t].get("programs") or []:
        if str(q.get("name", "")).startswith(prefix): return q
    raise KeyError(f"{t}: program {prefix}")

def cat(tk, match, **kw):
    for e in IX[tk].get("cat_sched") or []:
        if match in str(e.get("e", "")): e.update(kw)

def drop_cat(tk, match, keep_first=False):
    S, seen, out = IX[tk].get("cat_sched") or [], False, []
    for e in S:
        if match in str(e.get("e", "")):
            if keep_first and not seen: seen = True; out.append(e)
            continue
        out.append(e)
    IX[tk]["cat_sched"] = out

def add_cat(t, e):
    S = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S): S.append(e)

def base_rate(r, q=None):
    """Framework answer when no catalog factor applies: base x structural (pos_base)."""
    s = q or r
    c = OF.compute(s.get("stage") or s.get("st"), s.get("ta") or r.get("ta"), s.get("modality") or r.get("modality"),
                   s.get("name") or r.get("drug"), s.get("prevalence") or r.get("prevalence"), [], s.get("odds_stage_override"))
    return c["pos_base"]

# ---------------- ALLO: cema-cel, ALPHA3 = pivotal randomized Ph2 (EFS primary) -> stage for odds is Ph3 (registrational).
setv("ALLO", odds_stage_override="p3", odds_ev=[
    ev("biomarker_selected", "Only ctDNA-MRD+ patients after 1L (Natera assay): residual CD19+ disease the CAR-T targets", U["ALLO_10Q"], 1.3),
    ev("novel_modality", "No allogeneic CAR-T approved anywhere; autologous CD19 CAR-T is (cell-therapy row already applied)", U["ALLO_Q3"], 0.85),
    ev("financing_risk", "10-Q runway only 'at least 12 months'; enrollment ends YE27, EFS readout after that", U["ALLO_10Q"], 0.9)],
    catalyst="ALPHA3 next clinical update (mid-2027; EFS primary still blinded, enrollment completes YE27)",
    call_reason="ALPHA3 (pivotal, randomized vs observation) interim: MRD clearance 58% vs 17% (n=24); EFS primary is blinded, next update mid-2027, enrollment ends YE27.")
IX["ALLO"].pop("pos_override_why", None)
cat("ALLO", "ALPHA3 interim EFS", e="ALPHA3 next clinical update (mid-2027; EFS primary still blinded, enrollment completes YE27)", src=U["ALLO_Q3"])
drop_cat("ALLO", "ALLO-329 (CD19/CD70 autoimmune) proof-of-concept update", keep_first=True)

# ---------------- AVXL: blarcamesine in early AD. The Ph2b/3 did not support approval (EMA MAA withdrawn Mar 2026); a new
# US Ph3 is needed and not started -> odds stage Ph2 (completed), not Ph2/3.
setv("AVXL", odds_stage_override="p2", odds_ev=[
    ev("prior_failure_same_drug", "Ph2b/3 ANAVEX2-73-AD-004 not approvable: CHMP negative, MAA withdrawn Mar 25 2026", U["AVXL_EU"]),
    ev("small_effect", "Effect on ADAS-Cog13 small and ADCS-ADL co-primary not met; CHMP found it insufficient", U["AVXL_EU"]),
    ev("financing_risk", "$118M cash (Jun 30) vs a US AD Ph3 costing far more; no Ph3 started, Rett/FXS prioritized", U["AVXL_OCT"], 0.7)],
    val_note="Peak cut $6.0B->$2.0B: CHMP would not back the Ph2b/3 and the EU MAA was withdrawn (Mar 2026); a new US Ph3 is needed and unfunded.")
cat("AVXL", "confirmatory-trial / regulatory path", t="1H27")

# ---------------- CRBP: CRB-701 (sutantatug envedotin) TEMPO-1 randomized registrational trial vs chemo (n=250, ORR for AA).
setv("CRBP", odds_ev=[
    ev("single_arm_only", "All efficacy so far is the single-arm Ph1/2 (~40% cORR 2L OPSCC); TEMPO-1 is randomized", U["CRBP_Q3"]),
    ev("regulator_agreed", "FDA alignment on randomized ORR-for-AA / OS-for-full design (Apr 2026); TEMPO-1 cleared Jul 2026", U["CRBP_FDA"])],
    val_note="Odds from the framework (~50%): TEMPO-1 is a randomized registrational trial (n=250) vs chemo/cetuximab with ORR for accelerated approval, an FDA-agreed design; ~40% single-arm cORR vs ~10-15% for comparators; no randomized data yet.")
IX["CRBP"].pop("pos_override_why", None)
q = prog("CRBP", "CRB-913")
q.update(ta="Metabolic obesity", modality="Small molecule", prevalence=100000000)  # obesity: not rare (pool table key obesity)
q["odds_ev"] = [
    ev("rct_ph2_positive", "CANYON-1 DB RCT n=254: -5.0% pbo-adjusted at 12 wk (60 mg), p<0.0001; short, dose-ranging", U["CRBP_OW"], 1.5),
    ev("class_failure", "CB1 inverse agonists failed on psychiatric AEs (rimonabant withdrawn); peripheral restriction mitigates", U["RIMO"], 0.7),
    ev("financing_risk", "Cash into 2028 funds TEMPO-1; obesity Ph2/3 needs a partner or new capital (company says so)", U["CRBP_OW"], 0.8)]
q.pop("pos_override_why", None)
cat("CRBP", "CANYON-1 Ph1b", e="CRB-913 (CB1 inverse agonist, obesity) CANYON-1 Ph1b (n=254) topline", dd="2026-09-14", src=U["CRBP_TOP"],
    out="CANYON-1 Ph1b: -5.0% placebo-adjusted weight at 60 mg, 12 weeks (p<0.0001)")
cat("CRBP", "CRB-701 (Nectin-4 ADC) dose-expansion data", st="moved",
    note="Not in Q3 2026 guidance; the 1L Keytruda combination data moved to Q1 2027")

# ---------------- FDMT: 4D-150 Ph3 (4FRONT-1/2, non-inferior BCVA vs aflibercept); expresses aflibercept.
setv("FDMT", odds_ev=[
    ev("mechanism_validated", "Expresses aflibercept (approved in wet AMD); PRISM 2-yr BCVA maintained with fewer injections", U["FDMT_Q3"])],
    val_note="Peak $2.0B: wet AMD is ~1.5M US patients on anti-VEGF; a one-time intravitreal gene therapy could treat ~13K a year at ~$150K, competing with long-acting TKIs and other gene therapies. DME Ph3 (4SIGHT) started, not valued.")
IX["FDMT"].pop("pos_override_why", None)

# ---------------- IRD: OPGx-LCA5 registrational Ph3 (8 pts, dosing Q4 2026); BEST1 is a Ph1/2.
setv("IRD", odds_ev=[
    ev("single_arm_only", "Ph1/2 evidence is 6 uncontrolled patients; Ph3 n=8 (untreated-eye control likely), so modest", U["IRD_RIO"], 0.9)])
IX["IRD"].pop("pos_override_why", None)
q = prog("IRD", "OPGx-BEST1")
q.update(stage="Phase 1/2", prevalence=20000, odds_ev=[
    ev("regulator_agreed", "FDA aligned on pivotal endpoint (>=3 dB microperimetry in >=5 loci + PRO)", U["IRD_Q3"], 1.2),
    ev("single_arm_only", "Cohort 1: 3/4 evaluable improved, n=5, uncontrolled, 3-6 months", U["IRD_RIO"])])
q.pop("pos_override_why", None)
cat("IRD", "OPGx-BEST1 BIRD-1 data (Best disease)", st="moved", note="Cohort 2 topline moved to Q1 2027 (Q3 2026 release)", src=U["IRD_Q3"])

# ---------------- NBTX: JNJ-1900 (NBTXR3) NANORAY-312 Ph3 (J&J sponsor).
setv("NBTX", odds_ev=[
    ev("same_molecule_ph3_elsewhere", "Randomized Ph2/3 in soft-tissue sarcoma met primary (2018); other tumor, same physical MoA", U["NBTX_DEC"], 1.5),
    ev("single_arm_only", "HNSCC efficacy is single-arm Study 102 only; CONVERGE (randomized) has 7 evaluable pts", U["NBTX_MAR"])])
IX["NBTX"].pop("pos_override_why", None)
add_cat("NBTX", {"t": "1H27", "e": "CONVERGE randomized Ph2 (stage III NSCLC) data analysis (J&J)", "s": "2027-01-01", "d": "2027-06-30",
                 "lab": "1H27", "p": 2, "st": "up", "src": U["NBTX_DEC"]})

# ---------------- PHAR: approved lead (Joenja) -> pos_comm judged; CVID program gets the framework.
r = IX["PHAR"]
setv("PHAR", cash=190900000.0, cash_note="Q3 2026: cash, restricted cash and marketable securities $190.9M",
     pos_comm_why="Joenja Q3 $23.8M (+58% y/y, ~$95M run-rate) vs $450M peak: US pediatric label (Sep 2026), DE/JP launches; APDS pool is small.",
     call_reason="Joenja grew 58% in Q3 with a US pediatric label and a lower-dose sNDA (PDUFA Jan 30 2027); CVID Ph2 positive (single-arm). Risk: RUCONEST fill-finish paused Nov 25 (US supply gap).")
q = prog("PHAR", "Leniolisib in CVID")
q.update(stage="Phase 2", prevalence=13000, odds_ev=[
    ev("same_molecule_ph3_elsewhere", "Approved in APDS (PI3Kd-driven); CVID biology related but mostly non-genetic", U["PHAR_CVID"], 1.5),
    ev("single_arm_only", "Both Ph2s single-arm open-label (CVID n=26, genetic PIDs n=13)", U["PHAR_CVID"])])
q.pop("pos_override_why", None)
S = r.get("cat_sched") or []
r["cat_sched"] = [e for e in S if not str(e.get("e", "")).startswith("Joenja lower-dose pediatric (13-27kg) sNDA PDUFA — FDA approved")]
for e in r["cat_sched"]:
    if e.get("e") == "CVID Phase 3 design": e.update(e="Joenja lower-dose pediatric (13-27 kg) sNDA PDUFA (Priority Review)", src=U["PHAR_PDUFA"])
for e in r["cat_sched"]:
    if str(e.get("e", "")).startswith("CVID Ph2 topline Nov 30 2026"):
        e.update(e="CVID Ph2 topline Nov 30 2026: positive (single-arm, n=26); Ph3 planned", dd="2026-11-30", src=U["PHAR_CVID"])
add_cat("PHAR", {"t": "2027", "e": "Leniolisib CVID Phase 3 design / start", "s": "2027-01-01", "d": "2027-12-31", "lab": "2027", "p": 3, "st": "up", "src": U["PHAR_CVID"]})
add_cat("PHAR", {"t": "1Q27", "e": "RUCONEST manufacturing restart / US supply update (fill-finish paused Nov 25 2026)", "s": "2026-12-01",
                 "d": "2027-03-31", "lab": "1Q27", "p": 3, "st": "up", "src": U["PHAR_RUC"]})

# ---------------- SEPN: SEP-479 Ph1 (healthy volunteers). No catalog factor applies yet; base rate with rare adjustment
# (prevalence corrected: hypoparathyroidism ~80K US + ~90K EU5 per the pool table; 1.5M was wrong).
setv("SEPN", prevalence=170000, odds_ev=[], pos=0.15,
     pos_override_why="Base 22% (Ph1, rare). Two prior oral PTH1R agonists stopped in Ph1 (SEP-786 bilirubin; Chugai PCO371): not a catalog class failure, but real chemistry risk; 15%.",
     val_note="PoS 15%: PTH1R agonism is validated by injected PTH (Yorvipath), but oral small-molecule PTH1R agonists have a poor record (SEP-786 dropped for bilirubin rises; PCO371 discontinued) and SEP-479 has only preclinical data. Peak $1.5B: ~15-20K of ~170K US+EU5 chronic hypopara patients at ~$80-100K net.")
cat("SEPN", "SEP-479 Ph1 SAD/MAD data Q1 2027", t="1Q27")
q = prog("SEPN", "SEP-631")
q.update(stage="Phase 1", ta="Immuno skin", prevalence=1500000)  # chronic urticaria: not rare (estimate, rare flag only)
q["odds_ev"] = [ev("class_failure", "Same target: Evommune's MRGPRX2 antagonist EVO756 failed Ph2s in CSU (Jun 2026) and AD (Sep 2026)", U["EVMN"])]
q.pop("pos_override_why", None)
q = prog("SEPN", "SEP-204")
q.update(stage="Preclinical (IND-enabling; Ph1 start 1Q27)", prevalence=1500000)  # Graves: common, not rare (~0.5% of US adults; estimate)
q["pos"] = base_rate(IX["SEPN"], q)
th = TH["theses"].get("SEPN")
if th:
    th["th_miss"] = ("At {cap}, the price is more than certain success on SEP-479 would justify; we use {ours} odds. Septerna's first oral "
                     "PTH1R agonist (SEP-786) was dropped for bilirubin rises, so the chemistry risk is not priced.")

# ---------------- TRXB: TRB-061 Ph1 (TNFR2 agonist). No catalog factor applies: base rate. The old note said Treg
# expansion had no clinical efficacy anywhere; Nektar's rezpegaldesleukin (Treg-expanding IL-2) met its Ph2b in AD (Jun 2025).
r = IX["TRXB"]; setv("TRXB", odds_ev=[])
r.pop("pos_override_why", None); r["pos"] = base_rate(r)
r["val_note"] = ("PoS = framework base (~13%, Ph1 autoimmune antibody): no efficacy data yet. Treg expansion has a positive Ph2b in AD "
                 "(Nektar rezpegaldesleukin, IL-2 pathway) but IL-2 muteins failed in SLE/UC, and TNFR2 agonism is untested in patients. "
                 "Peak $1.5B: late entrant to a crowded AD market. Short on value; low urgency (no catalyst until mid-2027, cash into 2H29).")

# ---------------- ZURA: tibulizumab, SSc Ph2 (n=91, topline 1H27). Failed HS Ph2 despite IL-17 being validated in HS.
setv("ZURA", odds_ev=[
    ev("prior_failure_same_drug", "TibuSHIELD Ph2 in HS missed (AN -56/-58% vs -52.5% pbo) though IL-17 works in HS", U["ZURA_HS"], 0.7)],
    val_note="Framework odds ~17%: HS failed although IL-17 is validated there; SSc readout 1H27 (n=91) with no validated IL-17 or BAFF role in SSc.")
IX["ZURA"].pop("pos_override_why", None)

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
n_fw, n_set, rep = OF.apply(D, only={"ALLO", "AVXL", "CRBP", "FDMT", "IRD", "NBTX", "PHAR", "SEPN", "TRXB", "ZURA"})
json.dump(D, open(p, "w"), ensure_ascii=False)
print("w2-a10:", n_fw, "leads on the framework;", ", ".join(f"{t} {a}->{b}" for t, a, b in rep))
