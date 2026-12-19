"""Dec 18 2026, wave 2 group a2 (ABSI AMRN BCRX DERM HRMY KOD NTLA RAPP SRPT VNDA): odds framework evidence for every
unapproved lead and judged program, launch-odds reasons for approved leads, and factual fixes found on the way.
Evidence comes from the latest 8-K / 10-Q / 424B5 (SEC EDGAR) and the company releases in our notes. Idempotent.

Odds (framework result vs our earlier judged pos):
- ABSI ABS-201 PHL (Ph1/2): 30% -> 24% (one placebo-controlled interim cohort, higher doses only trend). Accepted.
- ABSI endometriosis (Ph2, STORYLINE starts mid-2027): 8% -> 25% = the Ph2 base rate. No human endometriosis data either
  way, and no citable class failure for anti-PRLR (Bayer/Hope HMI-115 is still in Ph2), so the base rate stands.
- KOD Zenkuda (Ph3 done, BLA Q4 2026): 74% -> 82%. Five positive Ph3s, offset by the DAZZLE/GLEAM/GLIMMER misses and the
  GLEAM/GLIMMER cataract imbalance (10-Q). Accepted.
- NTLA lonvo-z (Filed): framework 97% (allergy Filed base is 100%, a small-sample artifact) vs 90%: kept at 90% with a
  written override.
- NTLA nex-z (Ph3, ATTR-CM/PN): 20% -> 36%. TTR lowering is outcome-validated (HELIOS-B); the Grade 4 liver event, death
  and clinical hold (lifted, HLA-linked) are taken at LR 0.4. Accepted: 20% double-counted the Ph3 base rate's own risk.
- RAPP RAP-219 FOS (Ph3): 45% -> 51% (open-label Ph2a only, AMPA antagonism validated by perampanel). Accepted.
- RAPP bipolar mania (Ph2 positive): 30% -> 18%. Psychiatry Ph2 base is 14%; the RCT met primary but at p=0.045. Accepted.
- SRPT SRP-1001 FSHD1 (Ph1/2 MAD, placebo-controlled): 20% -> 25%. Program modality fixed to siRNA (it inherited the
  lead's gene-therapy tag) and its prevalence to FSHD's. Accepted.
Approved leads: BCRX launch odds 100% (implicit) -> 50%: ORLADEYO guide $625-645M, Q3 $174.8M with growth only ex-inventory,
against a $990M peak and long-acting injectable / one-time competitors. AMRN, SRPT, VNDA get a written pos_comm_why.

Factual fixes: KOD cash text still said "financing likely" after the Dec 17 $413.8M offering; KOD $100M debt is the Baker
Bros royalty-sale liability (debt_note). HRMY text quoted Q2 ($261M); Q3 WAKIX was $269M and VALTOCO is agreed, closing
1Q27 (not "acquired"). BCRX's 2027 "avoralstat" row (discontinued years ago) is BCX17725, early data guided by YE2026.
VNDA val_note said peak $0.5B; the peak is $0.3B. ABSI's endometriosis asset row said Ph2 in 4Q26; STORYLINE starts mid-2027.
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
import odds_framework as OF
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TICK = "ABSI AMRN BCRX DERM HRMY KOD NTLA RAPP SRPT VNDA".split()
R = "2026-12-18"
U = {
 "absi_pr": "https://www.sec.gov/Archives/edgar/data/1672688/000167268826000156/exhibit991-26x12x15pr.htm",
 "absi_q3": "https://www.sec.gov/Archives/edgar/data/1672688/000167268826000150/exhibit991-2026q310xqpr.htm",
 "kod_q3": "https://www.sec.gov/Archives/edgar/data/1468748/000119312526458248/kod-ex99_1.htm",
 "kod_10q": "https://www.sec.gov/Archives/edgar/data/1468748/000119312526458399/kod-20260930.htm",
 "kod_424": "https://www.sec.gov/Archives/edgar/data/1468748/000119312526501548/d184221d424b5.htm",
 "ntla_q3": "https://www.sec.gov/Archives/edgar/data/1652130/000119312526448673/ntla-ex99_1.htm",
 "ntla_10q": "https://www.sec.gov/Archives/edgar/data/1652130/000119312526449862/ntla-20260930.htm",
 "helios_b": "https://www.nejm.org/doi/full/10.1056/NEJMoa2409134",
 "rapp_ole": "https://www.sec.gov/Archives/edgar/data/2012593/000119312526482919/d16445dex991.htm",
 "rapp_bp": "https://www.sec.gov/Archives/edgar/data/2012593/000119312526425647/d185134dex991.htm",
 "fycompa": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2012/202834lbl.pdf",
 "srpt_fshd": "https://www.rttnews.com/3723107/sarepta-reports-new-clinical-data-for-experimental-treatments-in-fshd-and-dm1.aspx",
 "srpt_q3": "https://www.sec.gov/Archives/edgar/data/873303/000119312526449822/srpt-ex99_1.htm",
 "hrmy_q3": "https://www.sec.gov/Archives/edgar/data/1802665/000110465926122377/hrmy-ex99d1.htm",
 "hrmy_neurelis": "https://www.sec.gov/Archives/edgar/data/1802665/000110465926137591/hrmy-ex99d1.htm",
 "bcrx_q3": "https://www.sec.gov/Archives/edgar/data/882796/000117184326007097/exh_991.htm",
 "amrn_q3": "https://www.sec.gov/Archives/edgar/data/897448/000119312526435081/amrn-ex99_1.htm",
 "vnda_q3": "https://www.sec.gov/Archives/edgar/data/1347178/000162828026067886/vnda8-k10282026exhibit991.htm",
}

def prog(r, prefix):
    for x in r.get("programs") or []:
        if str(x.get("name", "")).startswith(prefix): return x
    raise KeyError(prefix)

# ---------------- ABSI
r = IX["ABSI"]
r["odds_ev"] = [
  {"f": "rct_ph2_positive", "lr": 1.3, "why": "Placebo-controlled interim: 300 mg +30.6 hairs/cm2 at 26 wks; one cohort, no dose response yet", "src": U["absi_pr"]}]
r.pop("pos_override_why", None)
r["val_note"] = ("Lead = ABS-201 in pattern hair loss: positive placebo-controlled interim at 300 mg (+30.6 hairs/cm2 at 26 wks), "
                 "odds 24% (framework). Peak $1.2B at a cash-pay ~$8K/yr; endometriosis (Ph2 STORYLINE starts mid-2027) valued as its own program.")
for a in r.get("assets") or []:
    if "ndometriosis" in str(a.get("indication", "")): a["indication"] = "Endometriosis (Ph2 STORYLINE starts mid-2027)"; a["stage"] = "Phase 2 planned"
pe = prog(r, "ABS-201 in endometriosis")
pe.pop("odds_ev", None)
c = OF.compute(pe.get("stage"), r.get("ta"), r.get("modality"), pe.get("name"), r.get("prevalence"), [])
pe["pos"] = c["pos_base"]; pe["pos_chain"] = c["chain"] + " (no in-indication human data: base rate)"
pe["note"] = "Ph2 base rate: no endometriosis efficacy data yet; ~150-pt dose-ranging RCT to start mid-2027 (Q3 2026 release)"

# ---------------- KOD
r = IX["KOD"]
r["odds_ev"] = [
  {"f": "pivotal_positive", "lr": 8, "why": "Five positive Ph3s (DAYBREAK, DAYLIGHT, GLOW1/2, BEACON) across wAMD, DR, RVO", "src": U["kod_q3"]},
  {"f": "prior_failure_same_drug", "lr": 0.6, "why": "DAZZLE (wAMD) and GLEAM/GLIMMER (DME) missed non-inferiority; FDA sees all", "src": U["kod_10q"]},
  {"f": "safety_signal", "lr": 0.85, "why": "Unexpected cataract increase in GLEAM/GLIMMER tarcocimab arms; 0% IOI in DAYBREAK", "src": U["kod_10q"]}]
r.pop("pos_override_why", None)
r["call_reason"] = ("DAYBREAK met non-inferiority vs aflibercept (p=0.0007; 54% at 6-month dosing; 0% IOI), completing the five-Ph3 "
                    "package for a Q4 2026 BLA; KSI-101 PEAK met its primary (Dec 16) and a $413.8M net offering (Dec 17) funds the launch.")
r["stage_full"] = ("GLOW2 Ph3 positive (Mar 2026); DAYBREAK Ph3 (wet AMD) met non-inferiority vs aflibercept on 1-year vision (Zenkuda p=0.0007; "
                   "54% reached q6-month dosing; 0% IOI) on 9/28. Multi-indication Zenkuda BLA (wet AMD, DR, RVO; 5 Ph3s) planned Q4 2026. "
                   "KSI-101 PEAK Pivotal Analysis 1 met its primary (superior vision vs sham, Dec 2026); second pivotal cohort (n=600) reads 2Q 2027, "
                   "BLA planned 2Q 2027. Cash $88.7M at 9/30 + $69M ATM + $413.8M net offering (Dec 17).")
r["catalyst"] = "Zenkuda multi-indication BLA submission (Q4 2026 guided); KSI-101 second pivotal cohort topline 2Q 2027"
r["debt_note"] = "$100M = liability for the sale of future royalties to Baker Bros. Advisors (10-Q, Sep 30 2026), not a loan"
cs = r["cat_sched"]
if not any("second pivotal cohort" in str(x.get("e")) for x in cs):
    cs.append({"t": "2Q27", "e": "KSI-101 second pivotal cohort (PEAK+PINNACLE, n=600) topline; BLA 2Q27", "s": "2027-04-01", "d": "2027-06-30",
               "lab": "2Q27", "p": 4, "st": "up", "src": U["kod_424"]})
for x in cs:
    if x.get("e") == "KSI-101 PEAK Ph3 topline Dec 2026":
        x["out"] = "Pivotal Analysis 1 (n=300) met primary: superior vision gain vs sham, safety comparable to sham; 2nd cohort 2Q27"
        x["src"] = U["kod_424"]

# ---------------- NTLA
r = IX["NTLA"]
r["odds_ev"] = [
  {"f": "regulator_agreed", "why": "BLA accepted with Priority Review (PDUFA Mar 10 2027); FDA plans no advisory committee", "src": U["ntla_q3"]},
  {"f": "novel_modality", "why": "Would be the first in vivo CRISPR therapy approved; first LNP-Cas9 commercial CMC review", "src": U["ntla_q3"]}]
r["pos_override_why"] = ("Kept at 90%: the allergy Filed base (100%) is a small-sample artifact (all areas ~90%); first in vivo CRISPR BLA "
                         "and the same LNP-Cas9 platform's Grade 4 liver event and death in nex-z (10-Q) argue for no more than ~90%.")
r["pos"] = 0.9
px = prog(r, "Nex-z")
px["ta"] = "Cardio"; px["prevalence"] = 150000
px["odds_ev"] = [
  {"f": "mechanism_validated", "lr": 2.0, "why": "TTR lowering cut death/CV events in ATTR-CM (vutrisiran HELIOS-B); nex-z ~87% TTR knockdown at 36 mo", "src": U["helios_b"]},
  {"f": "safety_signal", "lr": 0.4, "why": "Grade 4 transaminases + bilirubin, patient died (Nov 2025), clinical hold; lifted, HLA-allele linked", "src": U["ntla_10q"]},
  {"f": "single_arm_only", "why": "All nex-z efficacy so far is open-label Ph1 biomarker/echo data; MAGNITUDE is the first RCT", "src": U["ntla_10q"]}]
px.pop("pos_override_why", None)
px["note"] = ("One-time ATTR-CM/PN edit; holds lifted (Jan/Mar 2026), MAGNITUDE-2 enrolled, MAGNITUDE enrolling; ~5K treated/yr x $500K gross = $2.5B, "
              "75% to Intellia; odds via framework with the liver death/hold at LR 0.4 (HLA genotyping now given to investigators)")

# ---------------- RAPP
r = IX["RAPP"]
r["odds_ev"] = [
  {"f": "single_arm_only", "why": "FOS efficacy is open-label only: Ph2a (n~30, 72% seizure cut) and the FOS-901 extension", "src": U["rapp_ole"]},
  {"f": "mechanism_validated", "lr": 1.5, "why": "AMPA antagonism is approved for focal seizures (perampanel); TARP-g8 selectivity is new", "src": U["fycompa"]}]
r.pop("pos_override_why", None)
pb = prog(r, "RAP-219 in bipolar mania")
pb["ta"] = "Psych"
pb["odds_ev"] = [
  {"f": "rct_ph2_positive", "why": "Placebo-controlled Ph2 (n=253) met primary (YMRS) and secondary (CGI-BP p=0.024)", "src": U["rapp_bp"]},
  {"f": "small_effect", "lr": 0.85, "why": "3.1-pt placebo-adjusted YMRS at week 3, p=0.045: barely significant at n=253", "src": U["rapp_bp"]}]
pb.pop("pos_override_why", None)

# ---------------- SRPT
r = IX["SRPT"]
pf = prog(r, "SRP-1001")
pf["modality"] = "RNA (siRNA)"; pf["prevalence"] = 35000
pf["odds_ev"] = [
  {"f": "rct_ph2_positive", "lr": 1.5, "why": "Placebo-adj. ~90% DUX4-gene knockdown, CK -55% (sig.); 6MWT +14.6 vs -9.9 m exploratory, small n", "src": U["srpt_fshd"]}]
pf.pop("pos_override_why", None)
r["pos_comm_why"] = ("No launch odds: valued on today's revenue (FY26 net product guide $1.25-1.30B, Q4 ELEVIDYS guided flat to Q3's $83.5M); "
                     "the risk is ELEVIDYS decline, not adoption.")

# ---------------- approved leads: launch odds reasons
r = IX["BCRX"]
r["pos_comm"] = 0.5
r["pos_comm_why"] = ("ORLADEYO guide $625-645M (Q3 $174.8M, growth only ex-inventory) vs a $990M peak; navenibart, garadacimab and "
                     "one-time lonvo-z compete for the same patients.")
for x in r["cat_sched"]:
    if "avoralstat" in str(x.get("e")):
        x.update({"t": "4Q26", "e": "BCX17725 early clinical data (guided by end of 2026)", "s": "2026-10-01", "d": "2026-12-31",
                  "lab": "4Q26", "p": 1, "st": "up", "note": "guided in the Q3 release; no update as of Dec 18", "src": U["bcrx_q3"]})
r = IX["AMRN"]
r["pos_comm_why"] = ("No launch odds: the peak is today's run-rate (Q3 total revenue $39.6M, product $36.9M) for a genericized drug; "
                     "value is the ~$323M debt-free cash.")
r = IX["VNDA"]
r["pos_comm_why"] = ("BYSANTI launch only starting (Q4 2026); it is iloperidone's active metabolite in a generic atypical class, "
                     "so the $300M peak (~12K patients) is far from assured.")
r["val_note"] = "Peak cut $3.75B→$0.3B: BYSANTI is bioequivalent to Fanapt (Q2 Fanapt sales $36M) in a generic class"
r = IX["HRMY"]
r["pos_comm_why"] = ("WAKIX Q3 $269M (FY guide $1.0-1.04B); the $1.68B peak needs pitolisant GR (PDUFA Apr 1 2027), HD and PWS labels "
                     "before March 2030 generics.")
r["call_reason"] = "Long: WAKIX grew to $269M in Q3 (400 net patient adds; FY guide $1.0-1.04B), and cash of {cash} covers a large part of the {cap} cap."
r["pitch"] = ("WAKIX reached $269M in Q3 and the FY guide is $1.0-1.04B; cash after the $585M Neurelis upfront is ~22% of the ~$2.1B cap "
              "(debt $150M). The open question is orexin-agonist erosion; the Apr 1 2027 PDUFA for pitolisant GR extends the franchise.")
r["value_driver"] = "WAKIX plus VALTOCO (Neurelis deal signed Dec 16 2026, closing 1Q27): two CNS products funding the pipeline (EPX-100, pitolisant GR, BP-205)."
for x in r.get("programs") or []:
    if str(x.get("name", "")).startswith("VALTOCO"): x["src"] = U["hrmy_neurelis"]

for t in TICK: IX[t]["inputs_reviewed"] = R

# framework -> pos for these names (same code as scripts/odds_framework.py)
n_fw, n_set, rep = OF.apply(D, only=set(TICK))
json.dump(D, open(p, "w"), ensure_ascii=False)

tp = root / "data/theses.json"; T = json.load(open(tp)); th = T["theses"]
if "HRMY" in th: th["HRMY"]["th_view"] = IX["HRMY"]["call_reason"]
if "KOD" in th and th["KOD"].get("th_view"): th["KOD"]["th_view"] = IX["KOD"]["call_reason"]
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-a2:", n_fw, "leads with evidence;", rep)
