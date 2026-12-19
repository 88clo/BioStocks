"""Dec 18 2026 wave 2, group o1: full review of AAPG ARCT BNTC CRDL EPRX IBRX KRYS MIRM OMER QURE SRRK VOGX.
Each name rebuilt from its latest SEC filings (Q3 2026 8-K/6-K exhibits, 10-Qs, the VOGX IPO prospectus, the AAPG Nov 2026
deck) before comparing with our inputs; only real, sourced errors are changed. Odds recorded through the odds framework
(r.odds_ev / p.odds_ev) for unapproved leads and judged programs; launch odds (pos_comm + pos_comm_why) for approved leads.
Idempotent. After applying run scripts/odds_framework.py and scripts/build_pipeline_programs.py (judged programs below replace
default rows: AAPG HQP1351/'Phase 1b'/APG-115/APG-1252, ARCT ARCT-021/2301/2303/810, KRYS KB801/KB111, MIRM BJT-778,
OMER OMS906, QURE AMT-191/AAV9-hSyn1-miGRIK2).

Main fixes (details in the code comments):
- MIRM: the $1.44B 'peak' mixed the commercial franchise (LIVMARLI + bile acids, $743M/yr run-rate) into a Phase 3 lead, so
  ~$740M a year of existing sales was worth $0 if volixibat failed. Lead is now volixibat alone (Ph2b VISTAS done; FDA
  recommended a Ph3, NDA planned 1H27 anyway); LIVMARLI, bile acids and ATEBRIOZ valued as marketed programs; brelovitug
  (two positive Ph3s, BLA 1H27) judged; rev_other_q keeps the run-rate from being counted twice. AZURE-4 row closed.
- IBRX: debt counted the Nant convertible at fair value ($835M, marked when the stock was ~$9); at $3.79 vs a $5.427
  conversion price it is $480M principal -> debt $1,261M -> $906M ($480M note + $426M revenue-interest liability).
- OMER: default row valued OMS906 (zaltenibart) as an owned $1.4B Phase 2 drug; it was sold to Novo in 2025 (milestones +
  tiered royalties) -> partnered program. Launch odds recorded (Q3 net $35.9M, +26% q/q).
- AAPG: default rows counted olverembatinib twice (HQP1351) and a trial phase ('Phase 1b') as a drug, and gave APG-115 a
  $3.5B peak; lisaftoclax (approved in China, four registrational trials) was not valued. Catalysts were unsourced.
- ARCT: Meiji's $50M equity (closed Nov 16) added; stale 2H26 data row removed (data Q2 2027); default rows valued two
  versions of the same COVID vaccine at 66% each plus the discontinued ARCT-021.
- VOGX: 'single-arm' was wrong (the PBH Ph2 was placebo-controlled; small, subgroup-level significance); $120K net price for a
  second-to-market oral PBH drug competing with generic acarbose was too high; Kissei high-single-digit royalty added.
- EPRX: net price $120K contradicted the val_note ($20-25K per annual injection); thesis still said 'no placebo data'.
- CRDL, KRYS, SRRK, OMER: stale catalyst rows (enrollment expanded / dates moved / JNDA already submitted).
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
from odds_framework import compute  # same function the build uses

p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
R = "2026-12-18"
E = "https://www.sec.gov/Archives/edgar/data/"


def cat(r, drop=(), add=(), patch=None):
    """Remove rows whose event text contains any string in drop; patch rows by substring; append rows not yet present."""
    cs = [e for e in (r.get("cat_sched") or []) if not any(d in e.get("e", "") for d in drop)]
    for sub, upd in (patch or {}).items():
        for e in cs:
            if sub in e.get("e", ""):
                e.update(upd)
                for k in [k for k, v in upd.items() if v is None]: e.pop(k, None)
    for a in add:
        if not any(e.get("e") == a["e"] for e in cs): cs.append(a)
    r["cat_sched"] = cs


def fw(r, prog=None):
    """pos from the framework (same as scripts/odds_framework.py) unless an override reason is recorded."""
    x = prog or r
    c = compute(x.get("stage") or (prog and r.get("stage")), x.get("ta") or r.get("ta"), x.get("modality") or r.get("modality"),
                x.get("name") if prog else r.get("drug"), x.get("prevalence") or r.get("prevalence"), x.get("odds_ev"),
                x.get("odds_stage_override"))
    if c and not x.get("pos_override_why"): x["pos"] = c["pos_fw"]
    return c


def progs(r, keep_out, new):
    """Replace judged programs by name prefix (idempotent)."""
    names = {q["name"] for q in new}
    L = [q for q in (r.get("programs") or []) if q["name"] not in names and not any(q["name"].startswith(k) for k in keep_out)]
    r["programs"] = L + new
    for q in new:
        if q.get("kind") == "pipeline" and q.get("peak"): fw(r, q)


def mc(r, shares_m):
    r.setdefault("inputs", {})["fd_shares_m"] = shares_m
    r["mc"] = r["price"] * shares_m * 1e6
    if r.get("cash") is not None: r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)


# ---------------------------------------------------------------- AAPG
r = IX["AAPG"]
S = E + "2023311/000121390026120260/"  # Nov 16 2026 6-K: NRDL release (ex 99.2) + Nov 2026 corporate deck (ex 99.5)
r["rev_q"] = 2.08e7  # deck: "$41.6M product sales in 1H:26" (olverembatinib + lisaftoclax, China); HK filer reports half-yearly
r["pos_comm"] = 0.4
r["pos_comm_why"] = ("China sales ~$83M/yr for both drugs (1H26 $41.6M); most of the $700M peak needs US approval from POLARIS-2/-1, "
                     "still enrolling into 1H27")
cat(r, drop=("Olverembatinib US", "Lisaftoclax (Bcl-2) data", "US Ph3 progress; global Ph3 interim"),
    add=[{"t": "2H27", "e": "GLORA-4 topline: lisaftoclax + azacitidine, 1L higher-risk MDS (CR and OS co-primary)", "k": 1,
          "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": S},
         {"t": "1H27", "e": "POLARIS-2 (olverembatinib, CML-CP after >=2 TKIs) enrollment completion", "s": "2027-01-01",
          "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": S},
         {"t": "YE26/1Q27", "e": "POLARIS-1 (1L Ph+ ALL) and GLORA-3 (1L unfit AML) enrollment completion", "s": "2026-11-29",
          "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": S,
          "note": "GLORA-3 completed enrollment Nov 29 2026 (6-K Nov 30)"},
         {"t": "Nov '26", "e": "China NRDL: lisaftoclax added (R/R CLL after BTKi), olverembatinib renewed", "s": "2026-11-16",
          "d": "2026-11-16", "lab": "Nov '26", "p": 4, "st": "done", "out": "Both on the 2026 NRDL", "dd": "2026-11-16", "src": S}])
r["catalyst"] = "GLORA-4 (lisaftoclax, 1L HR-MDS) topline 2H27; POLARIS-2 enrollment completion 1H27"
r["call_reason"] = ("Olverembatinib and lisaftoclax are both on China's 2026 NRDL ($41.6M combined 1H26 sales); the US value rests on "
                    "POLARIS-2/-1 (enrolling into 1H27) and GLORA-4 in HR-MDS (topline 2H27), where venetoclax failed (VERONA).")
LIS = {"name": "Lisaftoclax (APG-2575) Bcl-2: GLORA-4 HR-MDS, GLORA-3 AML, GLORA/GLORA-2 CLL", "kind": "pipeline",
       "stage": "Phase 3", "peak": 9.0e8, "y": 2, "pos": 0.4,
       "note": "approved in China (R/R CLL, Jul 2025; NRDL 2026); global Ph3s read 2H27+; 2nd Bcl-2 after venetoclax (~$900M judged)",
       "odds_ev": [{"f": "mechanism_validated", "lr": 2.0, "why": "Bcl-2 inhibition approved in CLL/AML (venetoclax); lisaftoclax itself approved in China CLL", "src": S},
                   {"f": "class_failure", "lr": 0.6, "why": "venetoclax + AZA failed CR and OS in 1L HR-MDS (VERONA, 2025); GLORA-4 is the lead readout", "src": S}]}
progs(r, (), [
    {"name": "HQP1351 (olverembatinib = the lead)", "peak": 0, "pos": 0, "kind": "pipeline", "note": "same drug as the lead; listed only to stop the default row counting it twice"},
    {"name": "Phase 1b (registry label, not a drug)", "peak": 0, "pos": 0, "kind": "pipeline", "note": "a trial-phase label picked up as an asset"},
    LIS,
    {"name": "APG-115 (alrizomadlin, MDM2-p53)", "kind": "pipeline", "stage": "Phase 2", "peak": 4.0e8, "y": 6, "pos": 0.107,
     "note": "deck: STS/AML/MDS, MPN plan 'under evaluation' - no registrational trial; default $3.5B peak cut to $400M judged"},
    {"name": "APG-1252 (pelcitoclax, Bcl-2/Bcl-xL)", "kind": "pipeline", "stage": "Phase 1", "peak": 4.0e8, "y": 8, "pos": 0.055,
     "note": "deck Nov 2026: Phase 1 'site activating' (was a $1.8B Phase 2 default)"}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- ARCT
r = IX["ARCT"]
Q3 = E + "1768224/000119380526001439/"; MJ = E + "1768224/000119380526001485/"; I25 = E + "1768224/000119380525001499/"
r["cash"] = 184.8e6 + 50e6
r["cash_note"] = "Sep 30 $184.8M + $50M Meiji equity at $20.27/sh, closed Nov 16 2026 (8-K)"
mc(r, round(28.461 + 50e6 / 20.27 / 1e6, 3))
r["inputs"]["events"] = "Nov 16 2026: Meiji bought $50M of stock at $20.27 (2.467M shares, 7.9% post-deal); closed at signing"
r["peak_basis"] = "Class I CF ~9K US+EU5; ~1.2K on drug x $300K (partial efficacy; KB407, 4D-710 rivals)"
r["odds_ev"] = [{"f": "small_effect", "lr": 0.7, "why": "Oct 2025 interim: no protocol-defined FEV1 gain; mucus reduction post hoc only", "src": I25},
                {"f": "single_arm_only", "lr": 0.8, "why": "open-label dose cohorts, no placebo; 12-wk Cohort 4 (n<=20) reads Q2 2027", "src": Q3}]
fw(r)
cat(r, drop=("ARCT-032 12-week Ph2b data (Class I CF)",),
    add=[{"t": "1Q27", "e": "ARCT-2601 (LUNAR 2.0, OTC deficiency) Ph2 dosing start; topline 2H27", "s": "2027-01-01",
          "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": Q3}])
r["catalyst"] = "ARCT-032 Cohort 4 12-week data Q2 2027 (Ph3 go/no-go decision before); ARCT-2601 OTC topline 2H27"
r["call_reason"] = ("The Oct 2025 interim showed no protocol-defined FEV1 gain, only post-hoc mucus reduction; the 12-week Cohort 4 "
                    "(enrolling to YE26, data Q2 2027) is the real test. Meiji's $50M at an 80% premium adds cash, not validation of ARCT-032.")
progs(r, (), [
    {"name": "ARCT-021 (first-gen COVID vaccine, discontinued)", "peak": 0, "pos": 0, "kind": "pipeline", "note": "superseded by ARCT-154/KOSTAIVE"},
    {"name": "ARCT-2301 (KOSTAIVE variant; counted under ARCT-2303)", "peak": 0, "pos": 0, "kind": "pipeline", "note": "same franchise as ARCT-2303; listed to stop a double count"},
    {"name": "ARCT-2303 (KOSTAIVE sa-mRNA COVID vaccine: EU/UK rights regained, Japan via Meiji)", "kind": "marketed",
     "peak": 6.0e7, "pos": 0.6, "note": "EU/UK MAH transferred Sep/Oct 2026 for 2027 sales; single-digit royalties owed to CSL; shrinking COVID market (judged $60M)"},
    {"name": "ARCT-810 (OTC deficiency; LUNAR 2.0 successor ARCT-2601)", "kind": "pipeline", "stage": "Phase 2", "peak": 5.0e8,
     "y": 5, "pos": 0.2, "ta": "Metabolic", "prevalence": 10000, "modality": "RNA (siRNA, ASO, mRNA)",
     "note": "Ph2 interim: ammonia kept normal, glutamine down at 0.5 mg/kg; ~6K US OTCD, ~1K treated x $400K + EU (judged)"}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- BNTC
r = IX["BNTC"]
O28 = E + "1808898/000119312526435159/"; TC = E + "1808898/000119312526413177/"
r["odds_ev"] = [{"f": "single_arm_only", "lr": 0.9, "why": "9/9 responders open-label vs natural history; FDA still reviewing a single-arm pivotal", "src": TC}]
fw(r)
r["call_reason"] = ("All 9 treated patients are responders in open-label Ph1b/2a (ESGCT Oct 2026), but FDA has not yet accepted a "
                    "single-arm pivotal; design due 1Q27, start mid-2027; $176M cash.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- CRDL
r = IX["CRDL"]
S23 = E + "1702123/000127956926000905/"; MDA = E + "1702123/000110465926126269/"
cat(r, drop=("enrollment completes end Q4 2026", "MAVERIC topline guided 12-18 months from Aug 2026"),
    patch={"Mid 2027 CardiolRx MAVERIC Ph3 topline": {"k": 1, "src": MDA, "t": "mid-27"}},
    add=[{"t": "Sep '26", "e": "MAVERIC reached 110 patients; enrollment expanded to ~150 after fewer-than-expected blinded recurrences",
          "s": "2026-09-23", "d": "2026-09-23", "lab": "Sep '26", "p": 4, "st": "done", "out": "Topline moved from Q1 2027 to mid-2027",
          "dd": "2026-09-23", "src": S23}])
r["catalyst"] = "MAVERIC Ph3 topline (recurrent pericarditis) mid-2027, after expanded enrollment to ~150"
r["odds_ev"] = [{"f": "single_arm_only", "lr": 0.6, "why": "only prior pericarditis data: open-label Ph2, n=27, pain endpoint (Ph3 primary is recurrence)", "src": MDA},
                {"f": "prior_failure_same_drug", "lr": 0.7, "why": "ARCHER myocarditis Ph2 missed both primaries (ECV p=0.054, GLS ns); other indication", "src": MDA},
                {"f": "high_placebo", "lr": 0.85, "why": "blinded pooled recurrence lower than planned; n raised 110->150 to keep power", "src": S23}]
c = fw(r)
r["call_reason"] = ("MAVERIC (randomized withdrawal, n~150) reads mid-2027; the only pericarditis efficacy data are an open-label n=27 "
                    "Ph2, and the drug missed its myocarditis Ph2 (ARCHER). Cash $29M with a $75M ATM.")
r["val_note"] = (f"Odds {round(r['pos']*100)}% from the framework (Ph3 base, cut for open-label-only prior data, the ARCHER miss and a "
                 "low blinded event rate); peak $250M: oral CBD behind entrenched IL-1 blockade (Arcalyst).")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- EPRX
r = IX["EPRX"]
D7 = E + "1581178/000117184326007925/"
r["net_price"] = 25000
r["peak_basis"] = "EoE 450K US+400K EU5; ~20K pts/yr on one annual injection x ~$25K net = $500M"
r["moa"] = "Single-injection sustained-release fluticasone propionate depot in the esophageal wall (Diffusphere polymer microspheres)"
cat(r, drop=("EP-104GI RESOLVE Ph2b placebo-controlled topline (EoE)",),
    patch={"RESOLVE Ph2b interim analysis": {
        "e": "RESOLVE Ph2b interim: 120 mg met primary (EoEHSS grade p=0.025, stage p=0.041); PEC -47% vs placebo (p=0.055)",
        "out": "Primary met at 120 mg; small histology effect (grade -0.10 placebo-adjusted); stock -60%", "dd": "2026-12-07",
        "src": D7, "s": "2026-12-07", "d": "2026-12-07", "lab": "Dec 7 '26", "t": "Dec '26"}})
r["odds_ev"] = [{"f": "rct_ph2_positive", "lr": 1.5, "why": "Ph2b interim (n=73 at wk24) met primary EoEHSS grade+stage at 120 mg", "src": D7},
                {"f": "small_effect", "lr": 0.6, "why": "EoEHSS grade -0.10 vs placebo; PEC -47% (p=0.055); no histologic remission rate given", "src": D7},
                {"f": "mechanism_validated", "lr": 1.5, "why": "topical corticosteroids approved in EoE (budesonide, Eohilia)", "src": D7}]
fw(r)
r["call_reason"] = ("The Dec 7 Ph2b interim met its primary at 120 mg, but the histology effect is small (EoEHSS grade -0.10 vs placebo; "
                    "eosinophils -47%, p=0.055) and placebo symptom remission rose to 33%; Ph3 still needed.")
r["val_note"] = (f"Odds {round(r['pos']*100)}% from the framework (Ph2 base; positive but small Ph2b; proven local-steroid mechanism). "
                 "Peak $500M: a periodic endoscopic injection against Dupixent, Eohilia and oral steroids, ~20K pts/yr at ~$25K net.")
r["inputs_reviewed"] = R
TH = json.load(open(root / "data/theses.json"))
TH["theses"]["EPRX"] = {
    "th_view": "Ph2b interim (Dec 7) met its primary at 120 mg but with a small histology effect (EoEHSS grade -0.10 vs placebo, eosinophils p=0.055); a Ph3 is still needed.",
    "th_cat": "Full RESOLVE Ph2b dataset and End-of-Phase-2 meeting (2Q27). We would turn constructive if the full dataset shows histologic remission clearly above placebo."}
json.dump(TH, open(root / "data/theses.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- IBRX
r = IX["IBRX"]
Q = E + "1326110/000132611026000099/"; N23 = E + "1326110/000119312526470955/"
r["debt"] = 480.0e6 + 426.3e6
r["debt_note"] = ("Nant convertible $480M principal (conv. $5.427; out of the money at $3.79, so principal not the $835M fair value) + "
                  "revenue-interest liability $426M (Sep 30 10-Q). Nov 23 RIPA amendment: purchasers may take up to $400M of it in "
                  "stock at market by Apr 15 2027 (dilutive, debt-reducing)")
r["cash_note"] = "Sep 30 $334.3M; Altor CVR settlement Nov 30: $15M cash due by early Jan 2027 plus 1.67M shares"
r["pos_comm"] = 0.55
r["pos_comm_why"] = ("Q3 $48.7M (+53% y/y), papillary label added Oct 14 and BCG-naive sBLA due Q4 2026; $195M/yr run-rate vs $1.3B "
                     "peak, against TAR-200 and cretostimogene")
r["call_reason"] = ("ANKTIVA sold $48.7M in Q3 (+53% y/y); the papillary label (Oct 14) and BCG-naive QUILT-2.005 (primary met, sBLA "
                    "due Q4 2026) widen the market, but a $906M debt stack and a $400M stock-settlement option weigh on equity.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- KRYS
r = IX["KRYS"]
K3 = E + "1711279/000171127926000072/"; K16 = E + "1711279/000171127926000076/"
cat(r, drop=("KB803 (IOLITE) topline",), patch={"KB801 (EMERALD-1) enrollment completion": {
    "e": "KB801 EMERALD-1 (neurotrophic keratitis) topline", "t": "2027", "s": "2027-01-01", "d": "2027-12-31", "lab": "2027",
    "p": 1, "note": None, "src": K3}},
    add=[{"t": "2H27", "e": "KB111 (Hailey-Hailey) registrational study start after FDA alignment (1Q27 meeting)", "s": "2027-07-01",
          "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": K16}])
for e in r["cat_sched"]:
    if e.get("e", "").startswith("KB803 IOLITE topline"): e.update({"k": 1, "src": K3})
r["catalyst"] = "KB803 IOLITE topline shortly after the Feb 2027 last patient visit; KB111 registrational start 2H27; KB801 topline 2027"
r["call_reason"] = ("VYJUVEK sold $127.3M in Q3 (+30% y/y, 94% gross margin) with $1.2B cash and a $400M buyback; KB111 showed proof "
                    "of concept in Hailey-Hailey (Dec 16) but the rare DEB base limits room.")
r["val_note"] = ("Launch odds 85%: Q3 $127.3M (+30% y/y), profitable, EU/Japan launches under way. Ophthalmic B-VEC (KB803), KB801, "
                 "KB111 and KB707 valued as programs.")
progs(r, ("ophthalmic B-VEC",), [
    {"name": "ophthalmic B-VEC (KB803, DEB corneal abrasions)", "kind": "pipeline", "stage": "Phase 3", "peak": 1.5e8, "y": 1,
     "pos": 0.8, "pool_key": "deb", "ta": "Eye", "prevalence": 3000,
     "note": "registrational IOLITE (placebo crossover); LPV Feb 2027; add-on for VYJUVEK patients",
     "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "lr": 2.5, "why": "B-VEC is approved (VYJUVEK) for DEB skin wounds; same vector and gene", "src": K3}]},
    {"name": "KB801 (neurotrophic keratitis)", "kind": "pipeline", "stage": "Phase 3", "peak": 3.0e8, "y": 3, "pos": 0.5,
     "ta": "Eye", "prevalence": 65000, "note": "EMERALD-1 registrational, ~60 pts, enrolling slowly; Oxervate is approved (judged $300M)"},
    {"name": "KB111 (Hailey-Hailey disease)", "kind": "pipeline", "stage": "Phase 1/2", "peak": 4.0e8, "y": 4, "pos": 0.2,
     "prevalence": 13000, "note": "HALITE-1 n=5 open-label: all improved, 90% of lesions >=2 points; ~1/50K US+EU, ~2.6K x $150K (judged)"}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- MIRM
r = IX["MIRM"]
M3 = E + "1759425/000175942526000061/"; MQ = E + "1759425/000175942526000062/"; A4 = E + "1759425/000175942526000064/"
r["stage"] = "Phase 2b/3"
r["drug"] = "Volixibat — oral IBAT inhibitor (PSC/PBC pruritus); LIVMARLI, bile acids, ATEBRIOZ, brelovitug valued separately"
r["peak_sales"] = 6.0e8
r["peak_basis"] = "PSC+PBC pruritus: ~6K treated US+EU x ~$100K net; PSC first, PBC crowded (judged)"
r["rev_other_q"] = 185.7e6  # Q3 LIVMARLI $133.4M + bile acids $52.3M, valued as marketed programs below
r["odds_ev"] = [{"f": "rct_ph2_positive", "lr": 2.0, "why": "VISTAS Ph2b in PSC (topline May 2026) supports a planned NDA; Breakthrough", "src": MQ},
                {"f": "mechanism_validated", "lr": 2.0, "why": "IBAT inhibition approved for cholestatic pruritus (LIVMARLI, Bylvay)", "src": M3}]
fw(r)
cat(r, drop=("VANTAGE Q1 27",), patch={
    "Brelovitug HDV topline Q4 2026": {"st": "done", "k": 0, "out": "AZURE-4 met primary: 59% (300 mg QW) / 44% (900 mg Q4W) combined response at wk24",
                                       "dd": "2026-11-10", "src": A4, "note": None},
    "Volixibat PSC pre-NDA meeting + NDA": {"st": "done", "out": "Pre-NDA held; FDA recommended a Ph3 in PSC; Mirum still plans the NDA in 1H27",
                                            "dd": "2026-11-03", "src": MQ, "note": None}},
    add=[{"t": "1Q27", "e": "Volixibat VANTAGE Ph2b topline (PBC pruritus)", "k": 1, "s": "2027-01-01", "d": "2027-03-31",
          "lab": "1Q27", "p": 3, "st": "up", "src": M3},
         {"t": "1H27", "e": "Brelovitug BLA (HDV) and LIVMARLI EXPAND sNDA submissions", "s": "2027-01-01", "d": "2027-06-30",
          "lab": "1H27", "p": 2, "st": "up", "src": M3}])
r["catalyst"] = "Volixibat VANTAGE (PBC) topline Q1 2027; volixibat PSC NDA and brelovitug BLA 1H27"
r["call_reason"] = ("LIVMARLI ($133M in Q3, +45%) and bile acids ($52M) run at ~$740M a year, ATEBRIOZ launched and brelovitug won "
                    "both HDV Ph3s (BLA 1H27); volixibat's PSC NDA (1H27) rests on a Ph2b after FDA recommended a Ph3.")
r["val_note"] = ("Lead = volixibat only (Ph2b done, FDA wants a Ph3): framework odds. Commercial products and brelovitug are valued as "
                 "separate programs; Q3 sales are taken out of the lead's run-rate.")
MK = lambda name, peak, pos, note: {"name": name, "kind": "marketed", "peak": peak, "pos": pos, "note": note}
progs(r, (), [
    MK("LIVMARLI (maralixibat; ALGS, PFIC; EXPAND sNDA 1H27)", 8.0e8, 0.9,
       "Q3 2026 $133.4M (+45% y/y, ~$534M/yr); EXPAND (biliary atresia etc.) positive; level ~$800M net of ~12% Takeda royalty (judged)"),
    MK("Bile acid medicines (CHOLBAM, CTEXLI)", 2.2e8, 0.95, "Q3 2026 $52.3M (+28% y/y); high-single to mid-teens royalties owed"),
    MK("ATEBRIOZ (zilurgisertib, FOP)", 1.5e8, 0.6, "approved Sep 25 2026, launched; Ipsen's Sohonos competes; Incyte royalties (judged $150M)"),
    {"name": "BJT-778 (brelovitug, chronic HDV)", "kind": "pipeline", "stage": "Phase 3", "peak": 6.0e8, "y": 1, "pos": 0.9,
     "ta": "Infectious HDV", "prevalence": 60000,
     "note": "AZURE-1 and AZURE-4 Ph3 both met primary; BLA 1H27; Hepcludex sells modestly ex-US (judged $600M); Novartis royalty owed",
     "odds_ev": [{"f": "pivotal_positive", "lr": 8, "why": "two Ph3s met primary (AZURE-1 Sep-Oct 2026, AZURE-4 Nov 10 2026)", "src": A4}]}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- OMER
r = IX["OMER"]
O3 = E + "1285819/000143774926037166/"
r["pos_comm"] = 0.75
r["pos_comm_why"] = ("Q3 net $35.9M (+26% q/q), cash-flow positive, NTAP from Oct 1 and 340B outpatient pay from Jan 1; EU rejected "
                     "twice, so the $375M peak is US-only")
cat(r, patch={"YARTEMLEA (narsoplimab) HSCT-TA-TMA launch ramp": {
        "st": "done", "out": "Q3 net $35.9M (+26% q/q), gross $41.8M; operating cash flow +$13.3M", "dd": "2026-11-16", "src": O3, "note": None}},
    add=[{"t": "Oct '26", "e": "CHMP negative opinion confirmed on re-examination (narsoplimab TA-TMA, EU)", "s": "2026-10-16",
          "d": "2026-10-16", "lab": "Oct '26", "p": 4, "st": "done", "out": "No EU approval", "dd": "2026-10-16", "src": O3},
         {"t": "1Q27", "e": "Zaltenibart (Novo) Ph3 start: up to $100M near-term milestones to Omeros", "s": "2027-01-01",
          "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": O3}])
r["call_reason"] = ("YARTEMLEA net sales rose 26% q/q to $35.9M in Q3 and the company is cash-flow positive; the EU said no twice, so "
                    "value rests on the US ramp (NTAP, 340B pay from Jan 1) plus Novo milestones and royalties on zaltenibart.")
progs(r, (), [
    {"name": "OMS906 (zaltenibart, MASP-3; sold to Novo 2025)", "kind": "pipeline", "stage": "Phase 2", "peak": 1.0e9, "y": 5,
     "pos": 0.2, "ta": "Blood", "prevalence": 10000,
     "note": "Novo owns it and is starting Ph3; Omeros gets >$1.8B milestones (up to $100M near term) + tiered royalties (~10% assumed)",
     "partner": {"books_sales": "Novo Nordisk", "terr": 0, "roy_in": 0.1, "dev_share": 0, "milestones": 1.0e8,
                 "src": O3, "why": "Novo acquired zaltenibart in 2025; near-term milestones up to $100M; royalty rate undisclosed (10% assumed)"}}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- QURE
r = IX["QURE"]
U3 = E + "1590560/000110465926122362/"; UQ = E + "1590560/000110465926122367/"
r["debt_note"] = "Hercules term loan $50.3M + HemB royalty-financing liability $497.3M (serviced from Hemgenix royalties) (Sep 30 10-Q)"
r["odds_ev"] = [{"f": "single_arm_only", "lr": 0.6, "why": "accelerated-approval BLA: 12 high-dose pts vs propensity-matched external control", "src": U3},
                {"f": "small_effect", "lr": 0.6, "why": "48-mo cUHDRS (prespecified) 44% slowing, p=0.144 (ns); TFC nominal only", "src": U3},
                {"f": "regulator_agreed", "lr": 1.3, "why": "BLA accepted with priority review; confirmatory RCT design aligned with FDA", "src": U3}]
r["pos_override_why"] = ("Filed base rates come from randomized pivotal packages; this is an accelerated-approval filing on n=12 vs an "
                         "external control after FDA first refused it, with an AdCom pending: judged 50%")
r["pos"] = 0.5
fw(r)
r["call_reason"] = ("PDUFA May 1 2027 (priority review, accelerated approval) on 12 high-dose patients vs an external control: 36-mo "
                    "cUHDRS 75% slowing, but the 48-mo update was not significant (p=0.144); confirmatory RCT starts screening YE26.")
progs(r, (), [
    {"name": "AMT-191 (Fabry disease)", "kind": "pipeline", "stage": "Phase 1/2", "peak": 5.0e8, "y": 6, "pos": 0.15,
     "ta": "Metabolic", "prevalence": 15000, "note": "Ph I/II; dosing resumed Aug 2026 after liver-enzyme pause; crowded Fabry market (judged $500M)"},
    {"name": "AAV9-hSyn1-miGRIK2 (AMT-260, refractory MTLE)", "kind": "pipeline", "stage": "Phase 1/2", "peak": 1.0e9, "y": 6,
     "pos": 0.12, "ta": "Neuro", "prevalence": 150000, "note": "Ph I/IIa, cohort 2 enrolled; data 1H27; one-time neurosurgical AAV (judged $1.0B)"}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- SRRK
r = IX["SRRK"]
S3 = E + "1727196/000119312526454423/"
cat(r, patch={
    "Japan JNDA submission (apitegromab, SMA)": {"st": "done", "out": "Submitted and accepted under priority review (~9-month review)",
                                                "dd": "2026-11-10", "src": S3, "note": None},
    "SRK-439 Ph1 data YE 2026": {"e": "SRK-439 Ph1 data (completion YE26, data early 2027)", "t": "1Q27", "s": "2027-01-01",
                                 "d": "2027-03-31", "lab": "1Q27", "note": None, "src": S3}},
    add=[{"t": "Apr 1 '27", "e": "ISEMBYLD-specific J-code effective (applied Sep 2026)", "s": "2027-04-01", "d": "2027-04-01",
          "lab": "Apr 1 '27", "p": 3, "st": "up", "src": S3}])
r["pos_comm_why"] = ("Approved Sep 11; +1.8 HFMSE is modest, Q3 sales were $0.6M (stocking) and the J-code starts Apr 2027, so the "
                     "launch at ~$0.5M a year is unproven")
progs(r, (), [
    {"name": "Apitegromab FSHD (FORGE Ph2)", "kind": "pipeline", "stage": "Phase 2", "peak": 5.0e8, "y": 5, "pos": 0.2,
     "prevalence": 30000, "note": "randomized Ph2, ~60 pts, lean-muscle primary at 12 mo; Fast Track/orphan (judged $500M)",
     "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "same antibody won its SMA Ph3 (SAPPHIRE) and is approved; FSHD efficacy untested", "src": S3}]}])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- VOGX
r = IX["VOGX"]
V3 = E + "1903784/000118518526005214/"; VP = E + "1903784/000118518526003448/"
r["net_price"] = 35000
r["peak_sales"] = 4.2e8
r["peak_basis"] = "PBH 160K US+150K EU5; ~12K on drug (2nd to avexitide; generic acarbose) x $35K net"
r["odds_ev"] = [{"f": "rct_ph2_positive", "lr": 1.2, "why": "placebo-controlled repeat-dose Ph2: L3 hypo -67% at 5 mg (p=0.03); small, subgroup-level", "src": VP}]
fw(r)
r["call_reason"] = ("Mizagliflozin's small placebo-controlled PBH Ph2 cut severe hypoglycemia (-67% at 5 mg, p=0.03, subgroup-level); "
                    "EMERGE Ph2b (n~36) reads 2H27 while Amylyx's avexitide files first. Kissei takes a high-single-digit royalty.")
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False)

# partner terms for VOGX's lead (only this ticker's key)
pp = root / "data/partners.json"; PJ = json.load(open(pp))
PJ["VOGX"] = {"program": "Mizagliflozin", "books_sales": "Vogenx (ex-Japan/Korea/Taiwan)", "roy_out": 0.08,
              "src": "424B4 IPO prospectus (Aug 12 2026)", "date": "2026-08-12",
              "why": "Vogenx owes Kissei a high-single-digit royalty on net sales (8% assumed) plus ~$27M of development/regulatory milestones (not charged)."}
json.dump(PJ, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o1 applied")
