"""Dec 21 2026 weekly run: filings since the Dec 18-20 reviews that change inputs. Idempotent.

MLYS  FDA approved Lohypto (lorundrostat) on Dec 21, a day before the PDUFA date (8-K Ex.99.1): 25/50 mg, add-on for adults not
      adequately controlled on other antihypertensives; no boxed warning listed in the release (warnings: hyperkalemia,
      hyponatremia); eGFR >= 30. WAC $900 per 30 tablets = $10,950 a year, level with Baxfendy (~$10.8K), so the ~$6K net price and
      the $1.2B peak stand. Launch early Jan 2027. Lead -> Approved; the approval odds (90%) become launch odds, judged 45%: the
      class is off to a slow start (Baxfendy, on the market since May, sold $9M in Q3 2026: AstraZeneca 6-K Oct 30), full
      Medicare formulary access is planned only for 2028 (Guggenheim conference, Nov 2026), and it is second to AstraZeneca.
ELDN  $110M offering priced Dec 18 at $1.25 (8-K Dec 21): 83.677M shares + 4.323M pre-funded = 88.0M; net ~$104.4M. Attached
      Series A/B/C/D warrants at $1.25 (120M A+C now; 100M B after a share increase; up to 73M D) could add ~$275M and ~293M
      shares: not in the count, stated in the text. Financing-risk factor 0.8 -> 0.9 (Ph3 can start; it is not funded to the end).
SANA  FDA cleared the SC451 IND; Ph1/2 in type 1 diabetes open at the first site (8-K Dec 21). Preclinical -> Phase 1. No human
      data; runway still only into mid-2027.
IAM   IAM-C1 IND filed and $4M Takeda milestone (Dec 17): catalyst row closed, no value change.
NBTX  NANORAY-312 primary completion Q4 2028 was already in the schedule; the one-liner still described a shortened Ph3. $21M second
      HealthCare Royalty tranche (Dec 21): added to cash and to royalty debt, net zero.
VRXA  J&J T-cell engager deal signed Dec 18: $35M upfront added to cash; financing-risk factor 0.8 -> 0.9. The lead is unchanged.
BCRX  Netherton data (BCX17725) came out on Dec 16 by press release only (no 8-K): schedule row closed, stale call text rewritten.
SRRK  events line updated (voucher sale closed Dec 8; the cash was already in).
SRZN  cash $220.3M -> $276.1M (Nov 16 offering, already in the share count) and 3.83M pre-funded warrants added to the count.
Text  peak figures in prose brought in line with the live peaks: CTMX, BBOT, DMAC, ABEO, DERM, ODTX. PVLA: evidence recorded."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-21"; SEC = "https://www.sec.gov/Archives/edgar/data/"

# ---------------------------------------------------------------- MLYS
r = IX["MLYS"]; src = SEC + "1933414/000193341426000146/mlys202612178kex991.htm"
r.update({
    "stage": "Approved", "approved_on": TODAY, "pos": 1.0, "yrs_appr": 0,
    "drug": "Lohypto (lorundrostat) — oral aldosterone synthase inhibitor",
    "stage_full": "FDA approved Dec 21 2026 (Lohypto, 25/50 mg): add-on for hypertension not adequately controlled on other drugs, down to eGFR 30. US launch early January 2027; list price $900 a month.",
    "pos_comm": 0.45,
    "pos_comm_why": "Class off to a slow start: Baxfendy (AZ, launched May) sold $9M in Q3 2026; second entrant at the same ~$10.9K list price; full Medicare formulary access planned for 2028",
    "probadj_sales": 0.45 * r["peak_sales"],
    "efficacy": "TWO positive pivotals, now approved: Ph3 Launch-HTN 50 mg cut systolic BP 16.8 mmHg at week 6 (−8.9 vs placebo) and 19.0 at week 12 (−11.6 vs placebo, exploratory); Ph2 Advance-HTN −7.9 mmHg vs placebo at week 12, both on background drugs. Warnings: hyperkalemia, hyponatremia.",
    "eff_short": "Approved on two positive pivotals: Ph3 Launch-HTN −8.9 mmHg vs placebo at week 6 (label); Ph2 Advance-HTN −7.9 mmHg at week 12, both on background therapy. 374× selective for aldosterone synthase vs cortisol.",
    "catalyst": "Lohypto US launch (early January 2027), then the first quarter of sales",
    "cat_timing": "Q1 2027", "cat_date": "2027-01-31", "cat_lab": "1Q27", "cat_mos": 1.3,
    "cat_sched": [
        {"t": "Q4 2026", "e": "Lorundrostat FDA PDUFA decision (Dec 22, 2026)", "k": 0, "s": "2026-12-21", "d": "2026-12-21", "lab": "Dec 21", "p": 5, "st": "done",
         "dd": "2026-12-21", "out": "Approved a day early (Lohypto): broad add-on label, eGFR down to 30, no boxed warning listed; list $900 a month", "outcome": "good", "src": src},
        {"t": "Jan 2027", "e": "Lohypto US launch (hypertension)", "k": 1, "s": "2027-01-01", "d": "2027-01-31", "lab": "Jan '27", "p": 4, "st": "up", "src": src},
        {"t": "2Q27", "e": "First quarter of Lohypto sales (1Q27 results)", "k": 1, "s": "2027-05-01", "d": "2027-05-31", "lab": "May '27", "p": 4, "st": "up", "note": "our estimate of the results date"}],
    "next_cat": {"lab": "Jan '27", "d": "2027-01-31", "s": "2027-01-01", "e": "Lohypto US launch (hypertension)", "k": 1, "n": 2},
    "nc": "Jan 2027 Lohypto US launch (hypertension)", "sc": "Launch",
    "call_reason": "Lohypto was approved Dec 21, a day early, with a broad add-on label. The question is now uptake: AstraZeneca's Baxfendy, first in the class, sold only $9M in its first full quarter, and we give the launch 45% odds of reaching our {peak} peak.",
    "pitch": "Approved Dec 21 with a broad label and priced level with Baxfendy; the {cap} cap holds {cash} of cash against $98M of debt. The first full quarter of the class sold $9M, so the launch, starting in January, is the whole debate.",
    "pitch_concise": "Approved Dec 21 (−8.9 mmHg vs placebo at week 6); launches in January, second to AstraZeneca's Baxfendy, which sold $9M in Q3. The debate is class uptake.",
    "val_risk": "Launch risk: a price-pressured, generic-heavy market, a standalone sales force, and Medicare formulary access planned only for 2028.",
    "sci_risk": "Hyperkalemia and hyponatremia need lab monitoring, which slows primary-care use.",
    "val_note": str(r.get("val_note") or "").split(" Approved Dec 21")[0] + " Approved Dec 21 2026 at a list price of $10,950 a year, level with Baxfendy, so price and peak stand; launch odds 45% replace the approval odds. $150M more of the Pharmakon loan becomes available on approval (adds cash and debt equally; not counted).",
    "hf_verdict": None, "hf_bull": None, "hf_bear": None, "hf_risk": None, "hf_wrong": None,
    "ol_me": "Approved; now a launch story behind AstraZeneca. ✅", "ol_me_tone": "y", "ol_asof": TODAY,
    "ol_sum": "Lohypto was approved on Dec 21, a day early and with a broad label; what is left is the launch, where AstraZeneca's rival pill sold only $9M in its first full quarter.",
    "last_verified": TODAY, "inputs_reviewed": TODAY})
r["ol_sum_hand"] = r["ol_sum"]
for k in ("odds_ev", "pos_base", "pos_fw", "pos_chain", "odds_stage_override", "pos_override_why"): r.pop(k, None)
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, events="Dec 21 2026: FDA approved Lohypto (lorundrostat); launch early Jan 2027; WAC $900 per 30 tablets. Cash and shares unchanged since Sep 30.")

# ---------------------------------------------------------------- ELDN
r = IX["ELDN"]; src = SEC + "1404281/000119312526503799/d129437d8k.htm"
FD, CASH = 120.67 + 83.677 + 4.323, 69.7e6 + 104.4e6
r["mc"] = r["price"] * FD * 1e6; r["cash"] = CASH; r["runway_q"] = 8.2; r["cash_pct_mc"] = round(CASH / r["mc"], 4)
r.update({
    "call_reason": "BESTOW missed 12-month eGFR superiority (69 vs 66) with a 22% vs 17% efficacy-failure composite, though eGFR separated by month 24 (71 vs 58). The Dec 18 raise ($110M at $1.25) funds the start of the ~600-patient Ph3 but came with warrants on up to ~293M more shares at $1.25, which cap the upside.",
    "pitch": "Zero biopsy-proven rejections after month 6 and eGFR 71 vs 58 are strong, and the Dec 18 raise lifts cash to {cash}; warrants on ~293M more shares at $1.25 take most of any gain.",
    "pitch_concise": "Good month-24 kidney function (71 vs 58), now funded to start the ~600-patient Ph3; warrants on ~293M shares at $1.25 take most of any gain.",
    "val_risk": "A {cap} cap on Phase 2 data; ~293M warrant shares at $1.25 sit on top of ~209M shares and pre-funded warrants.",
    "val_note": "Odds from the framework: Ph2 base, small effect in BESTOW, costimulation blockade validated (belatacept), some financing risk left after the Dec 18 raise ($104.4M net); peak $600M. The raise's warrants ($1.25; up to ~293M shares, ~$275M of cash) are not in the share count.",
    "ol_sum": "Zero biopsy-proven rejections and better kidney function vs tacrolimus are strong, and a $110M raise on Dec 18 funds the start of the 600-patient Phase 3, but its warrants at $1.25 take much of any upside.",
    "ol_me": "Mixed Ph2; funded at a heavy price in warrants.", "ol_me_tone": "y", "ol_asof": TODAY,
    "last_verified": TODAY, "inputs_reviewed": TODAY})
r["ol_sum_hand"] = r["ol_sum"]
r["stage_full"] = str(r.get("stage_full") or "").replace("Cash $88.8M at Jun 30 2026, runway into Q2 2027, so Phase 3 funding is needed.", "A Dec 18 2026 offering ($104.4M net) funds the start of Phase 3.")
for e in r["odds_ev"]:
    if e["f"] == "financing_risk":
        e.update({"lr": 0.9, "why": "~$174M after the Dec 18 raise starts the ~600-patient Ph3; finishing it leans on $1.25 warrants", "src": src})
if not any("offering" in e.get("e", "") for e in r["cat_sched"]):
    r["cat_sched"].append({"t": "Dec '26", "e": "$110M stock and warrant offering", "s": "2026-12-18", "d": "2026-12-18", "lab": "Dec 18", "p": 1, "st": "done", "dd": "2026-12-18",
                           "out": "88.0M shares and pre-funded at $1.25, net $104.4M, with warrants on up to ~293M more shares at $1.25", "src": src})
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, conf="high", fd_shares_m=round(FD, 3), src_bal=src,
                   events="Sep 30 cash $69.7M + $104.4M net (Dec 18 offering, closed ~Dec 21); 120.67M FD + 83.677M shares + 4.323M pre-funded. Series A-D warrants at $1.25 excluded.")

# ---------------------------------------------------------------- SANA
r = IX["SANA"]; src = SEC + "1770121/000119312526504334/sana-20261221.htm"
r.update({"stage": "Phase 1", "stage_full": "SC451 (hypoimmune iPSC islets, type 1 diabetes): FDA cleared the IND Dec 21 2026; Ph1/2 open at the first US site. UP421 (donor islets, same edits): one patient, 14+ months.",
          "catalyst": "First SC451 patient dosed and first Ph1/2 data (timing not given)", "cat_timing": "2027", "cat_date": "2027-12-31", "cat_lab": "2027", "nc": "2027 First SC451 Ph1/2 patients and SG293 initial data",
          "call_reason": "Short: the 14-month islet result that drives the stock is one patient given donor cells (UP421). SC451 itself was cleared for its first human trial on Dec 21 and has no human data; cash runs only into mid-2027.",
          "last_verified": TODAY, "inputs_reviewed": TODAY})
for e in r["cat_sched"]:
    if e["e"].startswith("SC451 IND filing/clearance") and e["st"] != "done":
        e.update({"st": "done", "k": 0, "s": TODAY, "d": TODAY, "lab": "Dec 21", "dd": TODAY, "out": "FDA cleared the IND; Ph1/2 in type 1 diabetes open at the first US site", "outcome": "good", "src": src}); e.pop("note", None)
if not any("SG293" in e["e"] for e in r["cat_sched"]):
    r["cat_sched"].append({"t": "2027", "e": "SG293 (in vivo CD19 CAR-T) initial clinical data", "k": 1, "s": "2027-01-01", "d": "2027-12-31", "lab": "2027", "p": 2, "st": "up", "src": src})
r["next_cat"] = {"lab": "2027", "d": "2027-12-31", "s": "2027-01-01", "e": "SG293 (in vivo CD19 CAR-T) initial clinical data", "k": 1, "n": 2}
for e in r["odds_ev"]:
    if e["f"] == "novel_modality": e["why"] = "First hypoimmune-edited iPSC-derived islet product; IND cleared Dec 21 2026, no approved precedent"
r["val_note"] = "Odds from the framework at Phase 1 (IND cleared Dec 21 2026): islet replacement is validated (Lantidra; UP421 in one patient), first product of its kind, cash only into mid-2027. Peak $2.5B kept (a few thousand one-time treatments a year at ~$0.7-1M is conservative)."
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, events="Dec 21 2026: SC451 IND cleared, Ph1/2 open at the first site; SG293 initial data guided for 2027. Cash $121.7M at Sep 30, runway into mid-2027.")

# ---------------------------------------------------------------- IAM (short): IAM-C1 IND filed, $4M Takeda milestone (Dec 17)
r = IX["IAM"]; src = "https://ca.investing.com/news/stock-market-news/iambic-stock-jumps-after-ind-filing-and-takeda-milestone-payment-5019420"
for e in r["cat_sched"]:
    if e["e"].startswith("IAM-C1 IND") and e["st"] != "done":
        e.update({"st": "done", "k": 0, "s": "2026-12-17", "d": "2026-12-17", "lab": "Dec 17", "dd": "2026-12-17", "out": "IND filed for IAM-C1 (CDK2/4); $4M Takeda milestone; stock +24% that day", "src": src}); e.pop("note", None)
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- NBTX (short): one-liner said "shortened" Phase 3; J&J now expects the primary completion in Q4 2028
r = IX["NBTX"]
r["ol_sum"] = r["ol_sum_hand"] = "A radioenhancer with only Phase 1 survival data and small J&J economics; J&J's Phase 3 primary completion has slipped from 1H27 to late 2028, so the test is two years further away."
src = SEC + "1760854/000117184326008180/"
r["cash"] = 126.3e6 + 21e6; r["debt"] = 121.5e6 + 21e6; r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
r["pitch"] = "The Phase 3 (NANORAY-312) now finishes in late 2028, not 1H27, and the evidence so far is single-arm Phase 1 (median survival 23 vs ~12 months historical); the {cap} cap already pays for a win."
r["pitch_concise"] = "Phase 3 primary completion slipped to Q4 2028; the evidence so far is single-arm Phase 1 survival against a {cap} cap."
r["next_cat"] = {"lab": "1H27", "d": "2027-06-30", "s": "2027-01-01", "e": "CONVERGE randomized Ph2 (stage III NSCLC) data analysis (J&J)", "k": 0, "n": 4}
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, src_bal=src, events="Dec 21 2026: $21M second HealthCare Royalty tranche (added to cash and to royalty debt); runway into 2029. NANORAY-312 primary completion Q4 2028 (Dec 18).")
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- VRXA (avoid): J&J T-cell engager collaboration, $35M upfront (6-K Dec 21)
r = IX["VRXA"]; src = SEC + "2079109/000182912626013635/"
r["cash"] = 19.8e6 + 35e6; r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
for e in r["odds_ev"]:
    if e["f"] == "financing_risk": e.update({"lr": 0.9, "why": "J&J's $35M upfront (Dec 18) roughly triples cash, but the lead is IND-ready only in early 2028 with ~$22M of debt", "src": src})
r["call_reason"] = "VXA-102 is preclinical (IND ~2028). J&J's Dec 18 research deal ($35M upfront, up to $1.1B of milestones) buys time and backs the platform, but covers new molecules, not VXA-102, and the company is still worth {cap}."
r["pitch"] = "Veraxa leads with VXA-102, a preclinical EpCAM x TAA x CD3 T-cell engager (IND ~2028). J&J's $35M upfront lifts cash to about {cash}; a {cap} cap still pays for years of preclinical work."
if not any("J&J" in e.get("e", "") for e in r["cat_sched"]):
    r["cat_sched"].append({"t": "Dec '26", "e": "J&J T-cell engager collaboration (BiTAC platform)", "s": "2026-12-18", "d": "2026-12-18", "lab": "Dec 18", "p": 3, "st": "done", "dd": "2026-12-21",
                           "out": "$35M upfront incl. R&D funding, up to $1.112B milestones plus royalties; Veraxa keeps its own pipeline", "outcome": "good", "src": src})
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, events="Dec 18 2026: J&J collaboration, $35M upfront incl. R&D funding (counted in cash; receipt date not given). Balance sheet otherwise Jun 30 2026.")
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- BCRX (book long): BCX17725 Netherton data were out on Dec 16 (press release, no 8-K, so the scan missed them)
r = IX["BCRX"]; src = "https://www.globenewswire.com/news-release/2026/12/16/3422480/29446/en/biocryst-reports-positive-early-clinical-data-from-ongoing-study-of-bcx17725-in-people-living-with-netherton-syndrome.html"
for e in r["cat_sched"]:
    if e["e"].startswith("BCX17725 early clinical data") and e["st"] != "done":
        e.update({"st": "done", "s": "2026-12-16", "d": "2026-12-16", "lab": "Dec 16", "dd": "2026-12-16", "src": src,
                  "out": "Open-label Ph1b, 9 completers: mean IASI -32% at week 12, 5 of 9 improved 30%+; well tolerated. Dose optimization next, update 2H27"}); e.pop("note", None)
if not any("BCX17725 program update" in e["e"] for e in r["cat_sched"]):
    r["cat_sched"].append({"t": "2H27", "e": "BCX17725 program update (Netherton syndrome)", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 1, "st": "up", "src": src})
r["next_cat"] = {"lab": "3Q27", "d": "2027-09-30", "s": "2027-07-01", "e": "navenibart ALPHA-ORBIT Ph3 topline (both dosing arms) expected Q3 2027", "k": 1, "n": 3}
r["call_reason"] = "Long: ORLADEYO sells $625-645M this year (company guide) and pays the bills; navenibart's Phase 3 (n=145, enrolled six months early) reads out in Q3 2027. $817M of debt against {cash} of cash and one-time lonvo-z are the risks."
r["ol_sum"] = r["ol_sum_hand"] = "Orladeyo sells over $600M a year and the price gives little credit for it; navenibart's Q3 2027 Phase 3 is the swing, and heavy debt is the risk."
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- SRRK (book short): PRV cash is in; the events line still said the sale had not closed
r = IX["SRRK"]
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, src_bal=SEC + "1727196/000119312526496036/", events="Dec 8 2026: sale of the priority review voucher to BioNTech closed, $205M cash received (in our $618.6M).")
r["next_cat"] = {"lab": "1Q27", "d": "2027-03-31", "s": "2027-01-01", "e": "SRK-439 Ph1 data (completion YE26, data early 2027)", "k": 0, "n": 4}
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- stale peak figures in text (consistency check, long/short names): the peaks were re-derived Dec 18-19, the prose was not
def sub(t, k, a, b):
    v = str(IX[t].get(k) or "")
    if a in v: IX[t][k] = v.replace(a, b)
sub("CTMX", "val_note", "peak $3B", "peak $2.2B")
sub("BBOT", "val_note", "Peak $1.0B: the realistic market is 2L+ G12C-inhibitor-experienced NSCLC (~5K US patients a year, ~2x worldwide) at ~$150K per treated patient, plus first-line optionality that Lilly and Merck lead.",
    "Peak $660M: 2L+ KRAS G12C lung cancer in the US and EU5 (~21K patients a year) at 25% share and ~$125K a course; first line, which Lilly and Merck lead, is not counted.")
sub("DMAC", "val_note", "Peak $900M: ischemic-stroke patients not given thrombolysis/thrombectomy; ~10% uptake.", "Peak $620M: US ischemic-stroke patients not given thrombolysis or thrombectomy (~207K), 15% uptake at ~$20K a course.")
sub("ABEO", "val_note", "Peak $250M: ZEVASKYN for RDEB wounds (~1,500 US patients), $3.1M per treatment, ~70-80 treatments a year at peak;", "Peak $185M: ZEVASKYN for RDEB wounds (~750 eligible US patients), ~80 treatments a year at ~$2.3M net each;")
sub("ABEO", "val_note", "~$250M needs ~80 treatments a year", "the peak needs ~80 treatments a year")
sub("DERM", "pitch", "the $300M peak estimate", "our {peak} peak")
sub("DERM", "ol_sum", "yet the company trades at ~0.35x our $300M peak", "yet the {cap} cap is well below our {peak} peak")
sub("DERM", "ol_sum_hand", "yet the company trades at ~0.35x our $300M peak", "yet the {cap} cap is well below our {peak} peak")
sub("ODTX", "val_note", "Peak $3B: UC ~2M US+EU5, ~75K on an oral advanced therapy at ~$40K net.", "Peak $1.4B: UC ~1.8M US+EU5, 20% on an advanced therapy, 12% share at ~$32K net.")

# ---------------------------------------------------------------- PVLA: odds evidence recorded (Filed stage already assumes the pivotal data)
if not IX["PVLA"].get("odds_ev"):
    IX["PVLA"]["odds_ev"] = [{"f": "regulator_agreed", "why": "FDA Breakthrough designation; single-arm Ph3 SELVA accepted for filing with Priority Review", "src": SEC + "1583648/000119312526448594/pvla-ex99_1.htm"}]

# ---------------------------------------------------------------- SRZN (short): the share count had the Nov 16 offering, the cash did not; pre-funded warrants were missing
r = IX["SRZN"]; src = SEC + "1824893/000119312526453790/srzn-20260930.htm"
FD = 20.956 + 1.373 + 2.4565
r["cash"] = 220.3e6 + 55.8e6; r["mc"] = r["price"] * FD * 1e6; r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
r["cash_note"] = "Pro forma: $100.4M at Sep 30 + $95.1M gross October PIPE tranche + $29.8M net ATM (less fees) + $55.8M net from the Nov 16 offering"
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, conf="med", fd_shares_m=round(FD, 3), src_bal=src,
                   events="19.06M shares (Nov 5 cover) + 1.89M sold Nov 16 + 3.83M pre-funded warrants from the 2025 PIPE tranches (upper bound: some may have been exercised). Series E and older warrants excluded.")
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- TARA: the balance refresh counted only the 27.0M common shares sold, not the 9.6M pre-funded
r = IX["TARA"]; src = SEC + "1359931/000121390026130921/ea0315933-8k_protara.htm"
r["cash"] = 213.2e6; r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, src_bal=src, cash_note="Sep 30 cash + the Dec 16-18 offering: $75.0M gross (27.0M shares + 9.6M pre-funded at $2.05), ~$70M net")
r["inputs_reviewed"] = TODAY

# ---------------------------------------------------------------- WVE (book long), VXRT: patient pools now cite a source instead of a judgement
IX["WVE"]["peak_build"]["pool_src"] = "https://doi.org/10.1186/s13023-020-01430-8 (Crisafulli 2020, pooled 7.1 per 100,000 males x ~335M males = ~24K)"
IX["VXRT"]["peak_build"].update({"pool": 61200000, "pool_src": "https://www.census.gov/newsroom/press-releases/2025/older-adults-outnumber-children.html (61.2M aged 65+ in 2024)"})

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched MLYS, ELDN, SANA, IAM, NBTX, TARA, VRXA, BCRX, SRRK, SRZN + stale peak text + PVLA evidence")

# ================================================================ data/theses.json (only when run on the live data)
if p.resolve() == (root / "data/data.json").resolve():
    import re
    TP = root / "data/theses.json"; TT = json.load(open(TP)); TH = TT["theses"]
    TH["MLYS"].update({
        "th_view": "Long: Lohypto (lorundrostat) was approved on Dec 21 with a broad add-on label, and {cap} against {cash} of cash gives the launch little credit.",
        "th_miss": "At {cap} with {cash} of cash, the price implies ~{imp} odds of reaching a {oursales} peak; we use {ours}. Approval is settled. The debate is uptake as the #2 aldosterone synthase inhibitor: AstraZeneca's Baxfendy sold only $9M in its first full quarter.",
        "th_cat": "US launch in early January 2027, first sales with 1Q27 results (~May), and Baxfendy sales as the class read-across. We are wrong if Baxfendy sales stay flat through mid-2027 or potassium monitoring keeps primary-care doctors away."})
    TH["SANA"]["th_cat"] = "First SC451 patient dosed (the FDA cleared the trial on Dec 21 2026) and first data, no date given. We would turn more positive if SC451 itself shows C-peptide production without immunosuppression in its first patients."
    TH["VRXA"].update({"th_view": "Avoid: VXA-102 is preclinical (IND ~2028); J&J's $35M upfront helps fund it but covers different molecules.",
                       "th_cat": "Partnering of VXA-901 (2027) and the first J&J milestones. We would look again if a partner takes on VXA-102 itself."})
    TH["NBTX"]["th_cat"] = "CONVERGE randomized Phase 2 in lung cancer (1H27); NANORAY-312 Phase 3 now completes in Q4 2028. We would cover if CONVERGE is positive and J&J expands into lung cancer."
    # AVOID names whose hand view still opened with "Short:": same negative reasons, wording matched to the call (build audit call_mismatch)
    for t in ("SLBT", "GNLX", "ANIX", "NTHI", "CNXU", "LCTX", "ELOX", "TTRX", "ARMP", "PLYX", "MENS", "CAMP", "NTRB", "RTSN"):
        if IX[t].get("call") == "AVOID": TH[t]["th_view"] = re.sub(r"^(?:Strong short|Short):", "Avoid:", TH[t]["th_view"])
    json.dump(TT, open(TP, "w"), ensure_ascii=False, indent=1)
    print("theses updated")
