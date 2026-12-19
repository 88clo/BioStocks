"""Dec 18 2026, wave 2 full review (branch w2-o11): ADMA ATTO CGON DNTH GALT IONS LTGO NBP PHVS RYTM TRDA XERS.
Protocol: own view first from primary sources (Q3 2026 8-K exhibits / 6-Ks / 10-Qs on EDGAR), then compared with our inputs;
only real, sourced errors changed. Odds evidence recorded in odds_ev (scripts/odds_framework.py turns it into pos).
Idempotent: every edit sets a value or matches catalyst entries by text.
Sources (SEC EDGAR):
- ADMA Q3 8-K Ex.99.1 (Nov 4): rev $141.1M, ASCENIV $124.7M (+31% y/y, +21% q/q); FY26 >= $530M reiterated, adj. EBITDA >= $275M;
  SG-001 pre-IND feedback. https://www.sec.gov/Archives/edgar/data/1368514/000114036126041959/ef20084542_ex99-1.htm
- ATTO Q3 8-K (Nov 9): 12-wk Ph1b topline (CP 82% vs 22% PP-NRS4); ATTUNE Ph2s 1H27; cash $395.9M.
  https://www.sec.gov/Archives/edgar/data/2058707/000119312526453592/atto-ex99_1.htm
- CGON PIVOT-006 8-K (Nov 16): HR 0.32; IR BLA Q2 2027; BCG-unresponsive BLA broadened, completion by end-Mar 2027.
  https://www.sec.gov/Archives/edgar/data/1991792/000119312526462199/ck0001991792-ex99_1.htm
- DNTH Q3 8-K (Nov 4): cash $1,243.8M (55.7 + 782.1 + 406.0 LT); CAPTIVATE Part A YE27 / Part B YE28; EMERGE 2H28.
  https://www.sec.gov/Archives/edgar/data/1690585/000169058526000039/dnth-ex99_1.htm ; MoMeNtum (MMN) positive Dec 9:
  https://www.sec.gov/Archives/edgar/data/1690585/000169058526000051/dnth-ex99_1.htm ; offering 4,472,222 sh at $90 (8-K Dec 14).
- GALT Q3 8-K/10-Q (Nov 16): cash $11.7M + $10M chairman line; convertible notes $33.2M + derivatives $5.5M due Jun 30 2027;
  going-concern doubt. 8-K Dec 8: authorized shares 150M -> 250M. https://www.sec.gov/Archives/edgar/data/1133416/000114036126043989/ef20085500_ex99-1.htm
- IONS Q3 8-K + 10-Q (Nov 9): TRYNGOLZA $9M in Q3, 2026 guide cut to ~$50M; cash $1,884M; converts $754M + $570M; Royalty
  Pharma liability $566M; HIBSAGO royalty 10-12% ex-China; sefaxersen (Roche) royalty high-teens to 20% (10-K FY25);
  Roche ended the HD collaboration (tominersen) Oct 2026; zilganersen ex-US to Recordati.
  https://www.sec.gov/Archives/edgar/data/874015/000114036126042598/ef20085128_ex99-1.htm ; https://www.sec.gov/Archives/edgar/data/874015/000087401526000271/form10q.htm
- LTGO Q3 8-K (Nov 5): Ph3 bunionectomy (~480 pts, + Percocet arm) and safety trial, topline 2H27; cash $401.2M.
  https://www.sec.gov/Archives/edgar/data/2056611/000119312526448537/ltgo-ex99_1.htm
- NBP H1 6-K (Aug 20): 10 ADS = 23 ordinary shares; 266.2M weighted ordinary shares; givastomig rights shared equally with
  ABL Bio (ex Greater China/Korea); ESMO 6-K (Oct 26): ORR 79% (23/29) at 8 mg/kg, mPFS 16.9 mo.
  https://www.sec.gov/Archives/edgar/data/1778016/000119312526357819/nbp-ex99_1.htm
- PHVS Q3 6-K (Nov 12): PDUFA Apr 23 2027; CREAATE part 1 1Q27; XR NDA 1H27; cash EUR283M.
  https://www.sec.gov/Archives/edgar/data/1830487/000119312526456847/phvs-ex99_1.htm
- RYTM Q3 8-K (Nov 3): IMCIVREE $92.1M (+29% q/q); cash $320.9M excludes the $250M term-loan draw and the $70M due to LG Chem;
  $350M fixed payments to LG Chem over 4 years. https://www.sec.gov/Archives/edgar/data/1649904/000162828026069106/q32026earningspr.htm
- TRDA Q3 8-K (Nov 5): cash $193.0M, runway into Q4 2027; ELEVATE-45 Cohort 1 (Oct 14) +0.10% dystrophin at 5 mg/kg.
  https://www.sec.gov/Archives/edgar/data/1689375/000168937526000063/entradatherapeuticsq32026e.htm
- XERS Q3 8-K (Nov 5): rev $107.2M, Recorlev $71.5M (+93%); FY26 guide $395-405M; 2030 outlook > $1B.
  https://www.sec.gov/Archives/edgar/data/1867096/000186709626000114/exh991q32026earningsrelease.htm
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
pp = root / "data/partners.json"; PT = json.load(open(pp))
TODAY = "2026-12-18"
S = {  # sources
 "ADMA": "https://www.sec.gov/Archives/edgar/data/1368514/000114036126041959/ef20084542_ex99-1.htm",
 "ATTO": "https://www.sec.gov/Archives/edgar/data/2058707/000119312526453592/atto-ex99_1.htm",
 "CGON": "https://www.sec.gov/Archives/edgar/data/1991792/000119312526462199/ck0001991792-ex99_1.htm",
 "DNTH": "https://www.sec.gov/Archives/edgar/data/1690585/000169058526000051/dnth-ex99_1.htm",
 "DNTHq": "https://www.sec.gov/Archives/edgar/data/1690585/000169058526000039/dnth-ex99_1.htm",
 "GALT": "https://www.sec.gov/Archives/edgar/data/1133416/000114036126043989/ef20085500_ex99-1.htm",
 "GALT10q": "https://www.sec.gov/Archives/edgar/data/1133416/000114036126043988/ef20080546_10q.htm",
 "GALTnav": "https://www.sec.gov/Archives/edgar/data/1133416/000114036125041275/",
 "GALTfda": "https://www.sec.gov/Archives/edgar/data/1133416/000114036126026031/",
 "GALT8k": "https://www.sec.gov/Archives/edgar/data/1133416/000114036126047368/ef20087174_8k.htm",
 "IONS": "https://www.sec.gov/Archives/edgar/data/874015/000114036126042598/ef20085128_ex99-1.htm",
 "IONS10q": "https://www.sec.gov/Archives/edgar/data/874015/000087401526000271/form10q.htm",
 "IONS10k": "https://www.sec.gov/Archives/edgar/data/874015/000087401526000115/form10k.htm",
 "LTGO": "https://www.sec.gov/Archives/edgar/data/2056611/000119312526448537/ltgo-ex99_1.htm",
 "NBP": "https://www.sec.gov/Archives/edgar/data/1778016/000119312526357819/nbp-ex99_1.htm",
 "NBPesmo": "https://www.sec.gov/Archives/edgar/data/1778016/000119312526430974/nbp-ex99_1.htm",
 "PHVS": "https://www.sec.gov/Archives/edgar/data/1830487/000119312526456847/phvs-ex99_1.htm",
 "RYTM": "https://www.sec.gov/Archives/edgar/data/1649904/000162828026069106/q32026earningspr.htm",
 "TRDA": "https://www.sec.gov/Archives/edgar/data/1689375/000168937526000063/entradatherapeuticsq32026e.htm",
 "TRDAc1": "https://www.sec.gov/Archives/edgar/data/1689375/000168937526000057/entradatherapeuticselevate.htm",
 "XERS": "https://www.sec.gov/Archives/edgar/data/1867096/000186709626000114/exh991q32026earningsrelease.htm",
 "FDA24": "https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2024",
 "FDA25": "https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025",
}

def cats(t): return R[t].setdefault("cat_sched", [])
def drop(t, e): R[t]["cat_sched"] = [c for c in cats(t) if c.get("e") != e]
def add(t, c):
    if not any(x.get("e") == c["e"] for x in cats(t)): cats(t).append(c)
def done(t, e, out, dd, src):
    for c in cats(t):
        if c.get("e") == e: c.update(st="done", out=out, dd=dd, src=src); c.pop("note", None)
def progs(t, add_, drop_=()):
    P = [x for x in (R[t].get("programs") or []) if x.get("name") not in drop_ and x.get("name") not in {a["name"] for a in add_}]
    R[t]["programs"] = P + add_

# ---------------- ADMA (approved): launch odds were unjudged (model fell back to the 50% median); text said demand was deteriorating
r = R["ADMA"]
r["pos_comm"] = 0.5
r["pos_comm_why"] = ("ASCENIV $124.7M in Q3 (+31% y/y), ~$565M total run-rate vs $1.2B peak: needs ASCENIV to roughly double; "
                     "BIVIGAM shrinking under IG price competition")
r["call_reason"] = ("ASCENIV grew 31% y/y to $124.7M in Q3 and FY26 revenue of at least $530M was reiterated (cut from ~$635M in May); "
                    "the Culper short-seller allegations and class actions are unresolved, and our $1.2B peak needs ASCENIV to double.")
progs("ADMA", [{"name": "SG-001 (pneumococcal hyperimmune globulin; pre-IND)", "kind": "pipeline", "stage": "Preclinical", "y": 6,
    "peak": 3.0e8, "pos": 0.08, "ta": "Infectious", "prevalence": 250000,
    "odds_ev": [{"f": "regulator_agreed", "lr": 1.1, "why": "Constructive FDA pre-IND feedback on the clinical plan and assay (Q3 2026)", "src": S["ADMA"]}],
    "note": "judged: prophylaxis for immunocompromised patients poorly protected by vaccines; niche plasma product"}])

# ---------------- ATTO: the 12-week Ph1b readout already happened (Q3 8-K); odds evidence recorded
r = R["ATTO"]
done("ATTO", "ATTO-1310 (long-acting anti-IL-31) full Ph1 data", "12-wk Ph1b topline: CP 82% vs 22% PP-NRS4; high-itch AD 44% vs 25% at wk 4", "2026-11-09", S["ATTO"])
add("ATTO", {"t": "1H27", "e": "ATTO-2306 (IL-13 x IL-31) and ATTO-1091 (TL1A/IL-23/a4b7) Ph1 starts", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 1, "st": "up"})
add("ATTO", {"t": "2H27", "e": "ATTO-1310 Ph1b cholestatic pruritus (PBC/PSC, China) topline", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up"})
r["odds_ev"] = [
    {"f": "mechanism_validated", "why": "IL-31 blockade approved: nemolizumab (Nemluvio) for prurigo nodularis and AD (2024)", "src": S["FDA24"]},
    {"f": "rct_ph2_positive", "lr": 1.3, "why": "Ph1b placebo-controlled: CP 82% vs 22% PP-NRS4 at wk 12 (nominal p<0.01); small n, so low end", "src": S["ATTO"]}]
r["call_reason"] = ("Short no longer holds: Ph1b 82% vs 22% >=4-pt itch drop in chronic pruritus at wk 12, and IL-31 is validated by "
                    "Nemluvio; but it is Phase 1, Nemluvio is already in Ph3 in CPUO, and the Ph2s only start in 1H 2027.")
TH["theses"].setdefault("ATTO", {})["th_cat"] = ("Ph2 starts in CPUO and high-itch AD (1H 2027). We would cover if Ph2 shows dosing "
    "every 3-6 months with itch relief beyond nemolizumab.")

# ---------------- CGON: catalysts stale (SUO done; BLA moved to end-Mar 2027; second BLA Q2 2027); odds evidence
r = R["CGON"]
drop("CGON", "BLA submission (BCG-unresponsive) \u2014 accelerated from prior 2027 guidance")
for c in cats("CGON"):
    if c.get("e") == "BLA completion by Mar 2027":
        c["e"] = "BLA completion by Mar 2027 (broadened to all BCG-unresponsive: CIS and papillary-only)"; c["k"] = 1
    if c.get("e") == "PIVOT-006 SUO late-breaker Dec 2 2026": c.pop("k", None)
add("CGON", {"t": "Q2 2027", "e": "Second BLA: intermediate-risk and HG Ta NMIBC (PIVOT-006)", "s": "2027-04-01", "d": "2027-06-30", "lab": "2Q27", "p": 3, "st": "up"})
r["catalyst"] = "BOND-003 Cohort P 12m data Dec 2026; BLA (all BCG-unresponsive) complete by end-Mar 2027; IR BLA Q2 2027"
r["odds_ev"] = [{"f": "regulator_agreed", "why": "FDA feedback widened the BCG-unresponsive BLA to CIS + papillary-only; Breakthrough designation", "src": S["CGON"]}]
r["call_reason"] = ("PIVOT-006 Ph3 cut recurrence 68% in intermediate-risk NMIBC (HR 0.32, no Gr3+ TRAEs), but the first BLA only "
                    "completes by end-March 2027 and the IR filing follows in Q2 2027; the price already assumes approval and a $2B+ franchise.")

# ---------------- DNTH: peak text contradicted the number; stale Part B / MMN catalysts; MMN Ph2 positive (Dec 9)
r = R["DNTH"]
r["net_price"] = 300000; r["peak_sales"] = 5.1e9
r["peak_basis"] = "~17K on drug (gMG ~8K, CIDP ~7K, MMN ~2K; US+EU) x ~$300K net (FcRn/C5 comps) = $5.1B"
drop("DNTH", "Claseprubart CAPTIVATE (CIDP) Part B update"); drop("DNTH", "MMN Ph2 topline")
add("DNTH", {"t": "Q1 2027", "e": "DNTH212 (BDCA2 x BAFF/APRIL) Ph1 SAD healthy-volunteer data", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up"})
add("DNTH", {"t": "2027", "e": "Claseprubart Ph3 in MMN (vs IVIg) start", "s": "2027-01-01", "d": "2027-12-31", "lab": "2027", "p": 1, "st": "up"})
for c in cats("DNTH"):
    if c.get("e") == "CAPTIVATE Part A YE27, Part B YE28": c["k"] = 1
r["catalyst"] = "CAPTIVATE (CIDP) Part A topline YE27, Part B YE28; EMERGE gMG topline 2H28; MMN Ph3 start 2027"
r["cash_note"] = "Q3 2026 $1,243.8M (cash 55.7 + ST 782.1 + LT investments 406.0) + Dec 2026 offering 4.47M sh at $90 (~$378M net)"
r["odds_ev"] = [
    {"f": "rct_replicated", "lr": 1.7, "why": "Randomized Ph2 wins in gMG (MaGic) and MMN (MoMeNtum, grip +20.7 kPa, p<0.0001); different diseases, so low end", "src": S["DNTH"]},
    {"f": "mechanism_validated", "lr": 1.3, "why": "Complement inhibitors approved in gMG; C1s (sutimlimab) approved in CAD; classical C1s itself unproven in gMG", "src": S["DNTHq"]}]
r["call_reason"] = ("MoMeNtum (MMN) was positive on Dec 9 (grip +20.7 kPa vs placebo, 0/15 deteriorations vs 9/15) and CIDP Part A "
                    "shows a 75% interim response; the next decisive data are CAPTIVATE Part A (YE27), Part B and EMERGE gMG (2H28).")
r["val_note"] = "Dec 10 raise: 4.47M shares at $90 (~$402M gross). Peak $5.1B across gMG, CIDP and MMN."

# ---------------- GALT: annual meeting passed (only an authorized-share increase); odds evidence; financing
r = R["GALT"]
done("GALT", "Annual stockholders meeting Dec 3 2026 with additional Ph3 information expected; Ph3 start not yet guided",
     "Authorized shares raised 150M -> 250M; no Ph3 start or funding announced", "2026-12-08", S["GALT8k"])
for c in cats("GALT"):
    if c.get("e", "").startswith("Annual stockholders meeting Dec 3 2026"): c.pop("k", None)
add("GALT", {"t": "1H27", "e": "Financing or partner for the belapectin Ph3; related-party notes ($33M) due Jun 30 2027", "k": 1,
             "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 3, "st": "up"})
r["catalyst"] = "Ph3 funding/partner and start (not guided); cash runs to June 2027 when the related-party notes mature"
r["debt_note"] = "Related-party convertible notes $33.2M + derivative liabilities $5.5M (Sep 30 2026), due Jun 30 2027"
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "lr": 0.4, "why": "Two missed primaries: NASH-CX (HVPG, 2017) and NAVIGATE (varices, FAS p=0.13)", "src": S["GALTnav"]},
    {"f": "regulator_agreed", "why": "FDA Type C (Jun 2026): traditional approval on a composite liver-outcome endpoint, single 2 mg/kg dose", "src": S["GALTfda"]},
    {"f": "financing_risk", "lr": 0.7, "why": "$11.7M cash + $10M line funds to Jun 2027; going-concern doubt; Ph3 unfunded", "src": S["GALT10q"]}]
r["call_reason"] = ("FDA agreed a traditional pathway on a composite clinical endpoint in MASH cirrhosis, but belapectin has missed "
                    "two primaries (NAVIGATE p=0.13) and $12M of cash runs only to June 2027 with the Ph3 unfunded.")

# ---------------- IONS: launch stalling (TRYNGOLZA $9M in Q3, guide halved); Royalty Pharma liability missing from debt;
# partnered programs mis-valued as owned (sefaxersen), approved ultra-rare drug at a $1.2B default (zilganersen), HIBSAGO royalty missing
r = R["IONS"]
r["pos_comm"] = 0.35
r["pos_comm_why"] = ("TRYNGOLZA sold $9M in Q3 2026 and 2026 guidance was cut from $100-110M to ~$50M; $1.8B needs ~60K sHTG "
                     "patients, with Arrowhead's plozasiran following")
r["val_note"] = "Launch odds 35%: TRYNGOLZA's sHTG launch is ramping slowly ($9M Q3; 2026 guide ~$50M vs $100-110M)."
r["debt"] = 1.890e9
r["debt_note"] = "0% converts due 2030 $754M + 1.75% converts due 2028 $570M + Royalty Pharma royalty-sale liability $566M (Sep 30 2026)"
r["call_reason"] = ("TRYNGOLZA's sHTG launch is slow ($9M in Q3; 2026 guide cut to ~$50M), while DAWNZERA ($37M) and the partnered book "
                    "carry the year: HIBSAGO approved (10-12% royalty), sefaxersen and ulefnersen Ph3s positive; pelacarsen failed.")
r["catalyst"] = "EU approval decision for TRYNGOLZA in sHTG (CHMP positive), guided Q4 2026; sefaxersen and ulefnersen US filings 2027"
for c in cats("IONS"):
    if c.get("e") == "2027 Broad antisense pipeline readouts": c["e"] = "2027: obudanersen REVEAL Ph3 (Angelman) data; sefaxersen and ulefnersen US submissions"
progs("IONS", [
    {"name": "HIBSAGO royalties (bepirovirsen, GSK; CHB)", "kind": "marketed", "royalty": True, "peak": 1.0e8, "pos": 0.6, "yrs_left": 12, "rev": 0,
     "note": "approved US/Japan Oct 2026; 10-12% royalty ex-China; ~$100M/yr average judged (~$1B+ ex-China sales at peak); launch risk"},
    {"name": "Zilganersen (ZANVASTRO, Alexander disease)", "kind": "pipeline", "stage": "Filed", "y": 1, "peak": 1.5e8, "pos": 0.85,
     "note": "approved Sep 2026, $2M first-quarter sales; ultra-rare (~1K US+EU); ex-US via Recordati (royalty to mid-20s); replaces the $1.2B default row"},
    {"name": "Sefaxersen (factor B antisense, IgAN; Roche)", "kind": "pipeline", "stage": "Phase 3", "y": 2, "peak": 1.0e9, "pos": 0.5,
     "ta": "Kidney", "prevalence": 150000,
     "partner": {"terr": 0, "roy_in": 0.19, "milestones": 1.85e8, "dev_share": 0, "books_sales": "Roche",
                 "src": S["IONS10k"], "why": "Roche holds rights; tiered high-teens to 20% royalty (19% used); $90M regulatory + $280M sales milestones (half counted)"},
     "odds_ev": [{"f": "pivotal_positive", "why": "IMAgINATION Ph3 interim: proteinuria -43.1% vs placebo at wk 37 (p<0.0001)", "src": S["IONS"]}],
     "basis": "IgAN ~350K US+EU5; crowded (sparsentan, atrasentan, APRIL/BAFF); ~$1B product peak judged"},
    {"name": "Ulefnersen (FUS antisense, FUS-ALS)", "kind": "pipeline", "stage": "Phase 3", "y": 2, "peak": 1.2e8, "pos": 0.8, "ta": "Neuro", "prevalence": 500,
     "odds_ev": [{"f": "pivotal_positive", "why": "FUSION Ph3 met its primary endpoint (p=0.0005); US submission planned 2027", "src": S["IONS"]}],
     "note": "Ionis-owned antisense; FUS-ALS ~400 patients US+EU x ~$300K"},
    {"name": "Tominersen (Huntington's; Roche collaboration ended)", "kind": "pipeline", "peak": 0, "pos": 0,
     "note": "Roche terminated the HD collaboration effective Oct 2026 (10-Q Q3 2026); no Ionis plan; stops the default Ph2 row"},
])

# ---------------- LTGO: per-course price was ~5x too high (an acute-pain Nav1.8 course is ~10 days at Journavx-like pricing)
r = R["LTGO"]
r["net_price"] = 330; r["peak_sales"] = 4.0e8
r["peak_basis"] = "~1.2M courses/yr US+EU (#2 Nav1.8 after Journavx) x ~$330 net (~10 days at ~$31/day WAC)"
drop("LTGO", "2027 LTG-001 (oral Nav1.8) Ph3 initiation (acute pain)")
for c in cats("LTGO"):
    if c.get("e") == "Ph3 bunionectomy and safety trials start (undated, on track)":
        c.update(t="1H27", e="Onzotrigine Ph3 bunionectomy (~480 pts, + Percocet arm) and safety trial start", s="2027-01-01", d="2027-06-30", lab="1H27"); c.pop("k", None)
    if c.get("e") == "topline 2H 2027": c.update(e="Onzotrigine Ph3 bunionectomy topline", k=1)
add("LTGO", {"t": "2H27", "e": "LTG-321 Ph2 (knee osteoarthritis pain) topline", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up"})
r["catalyst"] = "Onzotrigine Ph3 bunionectomy + safety trial start; topline 2H 2027; LTG-321 Ph2 OA topline 2H 2027"
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 2.0, "why": "Ph2b abdominoplasty (n=343, NEJM Jul 2026) met SPID48 at both doses vs placebo", "src": S["LTGO"]},
    {"f": "mechanism_validated", "why": "Nav1.8 inhibition approved for acute pain (suzetrigine/Journavx, Jan 2025)", "src": S["FDA25"]}]
r["call_reason"] = ("Fast-follower Nav1.8 acute-pain drug with a positive NEJM Ph2b; Ph3 topline 2H 2027 and $401M of cash, "
                    "but behind Journavx in a market priced per short course (our peak $0.4B).")

# ---------------- NBP: ADS price applied to the ordinary-share count (10 ADS = 23 ordinary): market cap was 2.3x too high;
# givastomig economics are shared 50/50 with ABL Bio
r = R["NBP"]
r["ads_ratio"] = 2.3
inp = r.setdefault("inputs", {})
inp["fd_shares_m"] = round(266.798 / 2.3, 4)
r["mc"] = r["price"] * inp["fd_shares_m"] * 1e6
if r.get("mc_basic"): r["mc_basic"] = round(r["price"] * 247.9652e6 / 2.3, 0)
inp["events"] = "Dec 18 2026: count is ADS-equivalent (266.8M ordinary / 2.3; 10 ADS = 23 ordinary, H1 2026 6-K)"
PT["NBP"] = {"program": "Givastomig (ABL Bio)", "books_sales": "NovaBridge (lead party)", "terr": 1, "split": 0.5, "dev_share": 0.5,
             "src": S["NBP"], "date": "2026-08-20",
             "why": "NovaBridge and ABL Bio share worldwide rights (ex Greater China and South Korea) equally; costs assumed shared equally"}
for c in list(cats("NBP")):
    if c.get("e") in ("Givastomig registrational Ph3 initiation (1L gastric)", "Ph3 initiation planned YE26 \u2014 second pipeline asset entirely missing"):
        drop("NBP", c["e"])
r["cash_note"] = "Jun 30 2026 (H1 6-K); no Q3 report (foreign filer); H1 net loss $37.9M"
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "Ph1b single-arm: ORR 79% (23/29) at 8 mg/kg, mPFS 16.9 mo with nivolumab + chemo", "src": S["NBPesmo"]},
    {"f": "mechanism_validated", "lr": 1.5, "why": "CLDN18.2 targeting approved in 1L gastric (zolbetuximab); 4-1BB arm unproven", "src": S["NBPesmo"]},
    {"f": "regulator_agreed", "lr": 1.2, "why": "FDA Type B (Mar 2026): ORR-based accelerated approval path; Fast Track", "src": S["NBP"]}]
r["call_reason"] = ("Ph1b ORR 79% and mPFS 16.9 months in 1L CLDN18.2 gastric with an ORR-based accelerated path, but the data are "
                    "single-arm, economics are split 50/50 with ABL Bio and the Ph3 start (targeted YE2026) is not yet announced.")

# ---------------- PHVS: peak had no basis; odds evidence
r = R["PHVS"]
r["net_price"] = 300000
r["peak_basis"] = "~4K of ~14K US+EU5 HAE patients (on-demand + oral prophylaxis) x ~$300K blended net"
r["odds_ev"] = [
    {"f": "rct_replicated", "why": "Two positive pivotals: RAPIDe-3 on-demand (Lancet) and CHAPTER-3 prophylaxis (-83% attacks)", "src": S["PHVS"]},
    {"f": "mechanism_validated", "why": "Bradykinin B2 antagonism approved for HAE attacks (icatibant)", "src": S["PHVS"]}]
for c in cats("PHVS"):
    if c.get("e") == "Prophylaxis (CHAPTER-3) data": c.update(st="done", out="CHAPTER-3 positive: -83% monthly attacks vs placebo (p<0.0001)", dd="2026-09-08", src=S["PHVS"])
    if c.get("e") == "CREAATE Part 1 topline 1Q27": c["e"] = "CREAATE Part 1 topline (AAE-C1INH prophylaxis) 1Q27"

# ---------------- RYTM: post-quarter term-loan draw and LG Chem fixed payments missing; launch odds reason
r = R["RYTM"]
r["cash"] = 500.9e6; r["cash_note"] = "Q3 2026 $320.9M + $250M term-loan draw (Nov 2) - $70M due to LG Chem"
r["debt"] = 632.7e6
r["debt_note"] = "Existing debt $102.7M + $250M HCR/Blackstone term loan + remaining ~$280M of $350M fixed LG Chem payments (4 yrs)"
r["pos_comm_why"] = "IMCIVREE $92.1M in Q3 (+29% q/q), 700+ HO start forms; $2.7B peak needs ~7x today's sales"
for c in cats("RYTM"):
    if c.get("e", "").startswith("Bivamelagon Ph3 initiation (acquired HO) by YE2026"):
        c["e"] = "Bivamelagon pivotal Ph3 start (acquired HO) by YE2026"; c.pop("k", None)
r["catalyst"] = "AstraZeneca acquisition close (1H 2027): $128 cash + $14 CVR"

# ---------------- TRDA: modality missing; broken reason text; exon-45 program not valued; odds evidence
r = R["TRDA"]
r["modality"] = "RNA (siRNA, ASO, mRNA)"
r["drug"] = "ENTR-601-44 \u2014 cell-penetrating (EEV) exon-44 oligonucleotide (PMO)"
drop("TRDA", "ENTR-601-44 Cohort 2 (12mg/kg) MAD data (DMD exon 44)")
add("TRDA", {"t": "1H27", "e": "ENTR-601-45 Cohort 2 (10 mg/kg) data", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up"})
progs("TRDA", [{"name": "ENTR-601-45 (EEV-oligonucleotide, DMD exon 45)", "kind": "pipeline", "stage": "Phase 1/2", "y": 5,
    "peak": 4.6e8, "pos": 0.08, "ta": "Muscle", "prevalence": 1200, "modality": "RNA (siRNA, ASO, mRNA)",
    "odds_ev": [{"f": "financing_risk", "lr": 0.85, "why": "Cash $193M funds only into Q4 2027", "src": S["TRDA"]}],
    "note": "exon 45 ~8% of DMD (~2.6K US+EU5) x 30% x $600K; Cohort 1 +0.10% dystrophin at 5 mg/kg (safety dose)"}])
r["odds_ev"] = [
    {"f": "small_effect", "why": "Cohort 1 (6 mg/kg): dystrophin +2.36% vs guided double digits; Avidity del-zota far higher", "src": S["TRDAc1"]},
    {"f": "financing_risk", "lr": 0.85, "why": "Cash $193M funds operations only into Q4 2027", "src": S["TRDA"]}]
r["call_reason"] = ("Cash of $193M is about the market cap, which cushions the downside; Cohort 1 (n=8) moved dystrophin only +2.36% "
                    "over a 4.00% baseline; Cohort 1 open-label data are due by YE2026 and Cohort 2 (12 mg/kg) in Q1 2027.")

# ---------------- XERS: lead (XP-8121) peak with no basis and odds above what the evidence supports; stale guidance text
r = R["XERS"]
r["peak_sales"] = 1.2e9
r["peak_basis"] = "~3M US hypothyroid not at TSH goal on oral; ~5% on weekly SC levothyroxine x ~$8K net"
r["odds_ev"] = [{"f": "mechanism_validated", "lr": 2.5, "why": "Same API (levothyroxine) long approved; efficacy read on TSH", "src": S["XERS"]}]
done("XERS", "Recorlev ramp + XP-8121 Ph3 (weekly levothyroxine)", "Q3: Recorlev $71.5M (+93% y/y); FY26 guide raised to $395-405M; 2030 >$1B", "2026-11-05", S["XERS"])
r["call_reason"] = ("Recorlev grew 93% y/y to $71.5M in Q3; FY26 revenue guidance was raised to $395-405M and the 2030 outlook to >$1B. "
                    "XP-8121 (weekly levothyroxine) starts Ph3 by YE2026 with topline late 2028.")

for t in "ADMA ATTO CGON DNTH GALT IONS LTGO NBP PHVS RYTM TRDA XERS".split():
    R[t]["inputs_reviewed"] = TODAY
import sys; sys.path.insert(0, str(root / "scripts")); import odds_framework  # pos := framework for these names now
odds_framework.apply(D, only=set("ADMA ATTO CGON DNTH GALT IONS LTGO NBP PHVS RYTM TRDA XERS".split()))
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
json.dump(PT, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o11 review applied: 12 names")
