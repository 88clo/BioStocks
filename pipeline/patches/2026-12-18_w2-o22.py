"""Dec 18 2026 wave-2 full review, group o22 (Watch/Avoid): ANTX BIOA COYA ENTA HRTX KNSA MESO OCS PYPD SPRB VCRE.
Each name rebuilt from its latest SEC filings (10-Q/10-K/6-K/8-K Ex.99.1, prospectus) before comparing with our inputs.
Idempotent: every edit sets a value or replaces a keyed entry. Edits data/data.json, and for these tickers only
data/partners.json (COYA, PYPD keys) and data/theses.json. Re-run scripts/odds_framework.py and
scripts/build_pipeline_programs.py afterwards (judged programs replace the default rows for MESO, OCS, ANTX).

Main fixes
- COYA: the lead was valued as wholly owned, but Dr. Reddy's holds COYA 302 (ALS) in the US/Canada/EU/UK and pays Coya
  low-to-mid-teens royalties + up to ~$40M development milestones (10-Q Q3 2026, Note 9) -> partners.json.
- PYPD: same: Azurity sells BACFENSSI in the US/Canada; PolyPid gets mid-teen to mid-twenties royalties plus a supply
  transfer price (Q3 2026 6-K) -> partners.json. Cash + $15M Azurity milestone received after Sep 30.
- OCS: cash was the CHF figure (CHF 210.3M = $252.0M) and missed the Dec 7 $50M ATM sale to TCGX (5.405M shares);
  OCS-01 (failed DIAMOND Ph3 in DME, Jun 2026) was still valued by the default pipeline row at a $1.05B peak.
- MESO: the lead peak ($900M) bundled Revascor with Ryoncil while the default row valued rexlemestrocel-L again as
  "Filed" at 77%; the LVAD BLA is not filed (FDA said a filing may proceed, Oct 29 2026). Split into Ryoncil (lead) and
  judged programs (adult SR-aGvHD, CLBP Ph3, LVAD).
- ANTX: Dec 3 offering ($36.8M net; 6.04M shares + 1.75M pre-funded) not in cash or shares.
- BIOA: lead is cardiovascular (hsCRP / residual inflammatory risk), tagged Metabolic lipid -> Cardio; QUELL-DME added.
- KNSA: peak basis used $200K/patient; Q3 implies ~$350K (run-rate $1.14B on ~3.2K active patients).
- HRTX: debt to payoff amounts (Hercules $93.3M + $1.3M PIK + $4.3M end-of-term fee; Rubric converts $35M + $2.6M PIK).
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
import odds_framework as OF

p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pp = root / "data/partners.json"; P = json.load(open(pp))
tp = root / "data/theses.json"; TH = json.load(open(tp)); T = TH["theses"]
R = "2026-12-18"


def set_shares(r, fd):
    inp = r.setdefault("inputs", {}); inp["fd_shares_m"] = fd
    if r.get("price"): r["mc"] = r["price"] * fd * 1e6


def cat_upsert(r, match, row):
    cs = [e for e in (r.get("cat_sched") or []) if not match(e)]
    cs.append(row); r["cat_sched"] = cs


def drop_cat(r, match):
    r["cat_sched"] = [e for e in (r.get("cat_sched") or []) if not match(e)]


def base_pos(stage, ta, mod, prev, name=""):
    return OF.compute(stage, ta, mod, name, prev, [])["pos_base"]


def progs_replace(r, names, new):
    keep = [x for x in (r.get("programs") or []) if x.get("name") not in names]
    r["programs"] = keep + new

# ---------------- ANTX
r = IX["ANTX"]
r["cash"] = 117.0e6
r["cash_note"] = "Sep 30 2026 $80.2M + ~$36.8M net from the Dec 3 2026 offering (424B5)"
set_shares(r, 54.43)   # 37.89M common + 8.74M pre-funded (Sep 30) + 6.04M shares + 1.75M pre-funded (Dec 3)
r["shares_note"] = "37.89M common + 8.74M pre-funded warrants (Sep 30) + 7.80M sold Dec 3 2026 (424B5)"
# no human PV efficacy data: base rate, no evidence factors
r["pos"] = base_pos(r["stage"], r["ta"], r["modality"], r.get("prevalence"))
r["pos_override_why"] = None; r.pop("pos_override_why")
drop_cat(r, lambda e: e.get("e", "").startswith("Epetraborole Ph2 PV first data"))
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("enrollment start by YE 2026"):
        e["note"] = "IND cleared, all jurisdictions; sentinel cohort first (Q3 release Nov 9 2026)"
    if "AN2-502998" in e.get("e", ""):
        e.update({"e": "AN2-502998 Ph2 proof-of-concept in chronic Chagas: start-up activities (no start date given)",
                  "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "note": "Q3 release Nov 9 2026: start-up under way"})
progs_replace(r, {"AN2-502998 (Chagas)"}, [
    {"name": "AN2-502998 (Chagas)", "kind": "pipeline", "stage": "Phase 2", "y": 6, "peak": 100e6,
     "pos": base_pos("Phase 2", "Infectious", "Small molecule", None),
     "note": "Chronic Chagas: ~300K infected in the US, no FDA-approved adult drug; low-price neglected disease; Ph2 not started"}])
r["inputs_reviewed"] = R

# ---------------- BIOA
r = IX["BIOA"]
r["ta"] = "Cardio"   # lead indication is cardiovascular residual inflammatory risk (hsCRP), not lipids
r["odds_ev"] = [{"f": "surrogate_risk", "why": "Ph2 reads 12-wk hsCRP only; CV approval needs an outcomes trial (none planned)",
                 "src": "https://www.sec.gov/Archives/edgar/data/1709941/000119312526450008/"}]
r["call_reason"] = ("BGE-102 cut hsCRP 86% in Ph1; QUELL-CV (n~160) reads 12-week hsCRP in Q4 2026, but approval in CV needs an "
                    "outcomes trial. Cash ($352M) exceeds the market cap.")
progs_replace(r, {"BGE-102 DME (QUELL-DME)"}, [
    {"name": "BGE-102 DME (QUELL-DME)", "kind": "pipeline", "stage": "Phase 2", "y": 5, "peak": 600e6, "pool_key": "dme",
     "pos": base_pos("Phase 2", "Eye", "Small molecule", None),
     "note": "Oral NLRP3 mono/add-on to anti-VEGF; Ph2 n~180, BCVA wk 12, topline 2H 2027; DME 6M US+EU5 x ~2% x ~$5K"}])
r["inputs_reviewed"] = R
T.setdefault("BIOA", {})["th_view"] = ("Oral NLRP3 inhibitor with an 86% hsCRP cut in Ph1; trades below its $352M cash, so the "
                                      "QUELL-CV dose-ranging readout is the swing factor.")

# ---------------- COYA
r = IX["COYA"]
P["COYA"] = {"program": "COYA 302 (ALS) - Dr. Reddy's", "books_sales": "Dr. Reddy's (US, Canada, EU, UK and most other markets)",
             "terr": 0, "roy_in": 0.13, "dev_share": 1, "milestones": 40000000,
             "src": "10-Q Q3 2026 (Nov 10 2026), Note 9", "date": "2026-11-10",
             "why": "Dr. Reddy's holds COYA 302 commercial rights in ALS (US/CA/EU/UK; other countries via the 2023 DRL Agreement); "
                    "Coya runs development and receives low-to-mid-teens royalties (~13%), first $6M waived, up to ~$40M development "
                    "milestones (credited) and ~$677M sales milestones (not credited)."}
r["odds_ev"] = [{"f": "class_failure", "lr": 0.7, "why": "Low-dose IL-2 alone missed survival in MIROCALS (n=220; HR 0.81, p=0.33)",
                 "src": "https://pubmed.ncbi.nlm.nih.gov/40354799/"}]
drop_cat(r, lambda e: e.get("e", "").startswith("COYA-302 (Treg) ALSTARS Ph2 topline"))
r["call_reason"] = ("ALSTARS (n=137, Ph2/3) reads 24-week ALSFRS-R in early Q2 2027; Dr. Reddy's sells COYA 302 in ALS, so Coya "
                    "earns low-to-mid-teens royalties, and cash ($36M) lasts only into 2H 2027.")
r["val_note"] = ("Value is Coya's ~13% royalty on a $788M ALS product plus ~$40M development milestones, not the product itself. "
                 "Low-dose IL-2 alone missed its ALS survival endpoint (MIROCALS).")
r["inputs_reviewed"] = R

# ---------------- ENTA
r = IX["ENTA"]
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "lr": 0.7, "why": "RSVHR Ph2b missed its primary endpoint; benefit in a high-risk subset",
     "src": "https://www.contagionlive.com/view/zelicapavir-shortens-rsv-symptoms-misses-primary-end-point"},
    {"f": "regulator_agreed", "why": "End-of-Phase 2 meeting: FDA agreed a single registrational Ph2b/3 (RESOLVE)",
     "src": "https://www.sec.gov/Archives/edgar/data/1177648/000119312526274950/"}]
r["peak_basis"] = "~400K high-risk adult + pediatric RSV courses US/EU5 a year x ~$1.2K net (judged)"
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("Zelicapavir (oral RSV antiviral) registrational trial"):
        e.update({"st": "done", "out": "RESOLVE Ph2b/3 dosing started", "dd": "2026-11-16",
                  "src": "https://www.sec.gov/Archives/edgar/data/1177648/000119312526463508/"})
r["inputs_reviewed"] = R

# ---------------- HRTX
r = IX["HRTX"]
r["debt"] = 136.5e6
r["debt_note"] = ("Hercules $93.3M principal + $1.3M PIK + $4.3M end-of-term fee; Rubric 2031 converts $35.0M + $2.6M PIK "
                  "(to be exchanged for CorMedix shares) - 10-Q Sep 30 2026")
r["pos_comm"] = 0.6
r["pos_comm_why"] = ("Run-rate ~$141M (Q3 $35.3M) vs $175M peak; CINVANTI patents ruled invalid (Jun 2026), SUSTOL stopped; "
                     "value is set by the CorMedix asset sale")
T.setdefault("HRTX", {})["th_miss"] = "Value depends on the CorMedix price net of ~$137M of debt at payoff and deal costs."
r["inputs_reviewed"] = R

# ---------------- KNSA
r = IX["KNSA"]
r["net_price"] = 350000
r["peak_basis"] = "~5.1K patients (~37% of 14K multiple-recurrence) x ~$350K net = $1.8B; Q3: 23% on drug"
r["pos_comm_why"] = "Q3 $286M (+58% y/y), guide $1.045-1.05B; 23% of 14K multiple-recurrence patients on drug vs ~37% at peak"
for x in r.get("programs") or []:
    if str(x.get("name", "")).startswith("KPL-387"):
        x["odds_ev"] = [{"f": "mechanism_validated", "lr": 2.5, "why": "IL-1 blockade proven in RP: rilonacept RHAPSODY Ph3 cut recurrence ~96%",
                         "src": "https://pubmed.ncbi.nlm.nih.gov/33200890/"}]
        x["stage"] = "Phase 3"
r["inputs_reviewed"] = R

# ---------------- MESO
r = IX["MESO"]
r["drug"] = "Ryoncil (remestemcel-L, MSC) — allogeneic MSC; pediatric SR-aGvHD"
r["indication"] = "Steroid-refractory acute GvHD (pediatric; adult label trial ongoing)"
r["peak_sales"] = 200e6
r["peak_basis"] = "Pediatric SR-aGvHD: FY26 $115M, Sep-qtr $28M (+44% y/y); ~1.7x run-rate at maturity"
r["pos_comm"] = 0.75
r["pos_comm_why"] = "FY26 $115M, Sep-qtr +44% y/y with record new starts in Sep; pediatric label only (adults valued separately)"
progs_replace(r, {"Ryoncil adult SR-aGvHD (2L with ruxolitinib)", "Rexlemestrocel-L CLBP (MSB-DR004)", "Rexlemestrocel-L LVAD (GI-bleeding BLA)"}, [
    {"name": "Ryoncil adult SR-aGvHD (2L with ruxolitinib)", "kind": "pipeline", "stage": "Phase 3", "y": 3, "peak": 400e6,
     "pos": base_pos("Phase 3", "Immuno other", "Cell therapy", 15000),
     "note": "Registration trial enrolling (Ryoncil + rux vs rux); adult population ~3x pediatric (20-F FY26)"},
    {"name": "Rexlemestrocel-L CLBP (MSB-DR004)", "kind": "pipeline", "stage": "Phase 3", "y": 3, "peak": 800e6,
     "pos": 0.4, "prevalence": 5000000, "odds_ev": [
         {"f": "regulator_agreed", "why": "FDA accepted 12-month pain reduction as the efficacy measure",
          "src": "https://finviz.com/news/279885/fda-acknowledges-effects-on-pain-intensity-favor-rexlemestrocel-l-confirms-12-month-reduction-in-back-pain-supports-product-efficacy"},
         {"f": "prior_failure_same_drug", "lr": 0.7, "why": "First CLBP Ph3 was not enough to file: FDA required a second Ph3 on pain",
          "src": "https://finviz.com/news/279885/fda-acknowledges-effects-on-pain-intensity-favor-rexlemestrocel-l-confirms-12-month-reduction-in-back-pain-supports-product-efficacy"}],
     "ta": "Pain", "note": "Ph3 n=350, all treated; 12-month pain primary reads 2027 (4C Oct 29 2026); judged one-time-therapy peak"},
    {"name": "Rexlemestrocel-L LVAD (GI-bleeding BLA)", "kind": "pipeline", "stage": "Phase 3", "y": 2, "peak": 200e6,
     "pos": 0.3, "odds_ev": [{"f": "prior_failure_same_drug", "why": "LVAD RCT (n=159) missed its weaning primary; GI-bleed benefit was secondary",
                              "src": "https://pubmed.ncbi.nlm.nih.gov/30912838/"}],
     "ta": "Cardio", "note": "FDA said a BLA may proceed for major GI bleeding in LVAD patients (Oct 29 2026); not filed"}])
r["call_reason"] = ("Ryoncil sold $115M in FY26 (Sep quarter +44%); the bigger bets are the CLBP Ph3 (n=350, 12-month readout 2027) "
                    "and an LVAD GI-bleeding BLA the FDA said may be filed (no date).")
r["val_note"] = ("Lead is pediatric Ryoncil ($200M peak); adult SR-aGvHD, CLBP and LVAD are valued as separate programs (the LVAD BLA "
                 "is not filed; the earlier default row counted it as Filed).")
r["stage_full"] = ("Ryoncil approved (pediatric SR-aGvHD): FY26 net $115.2M; Sep-qtr $28M (+44%); cash $98.5M, $125M credit line drawn. "
                   "Adult SR-aGvHD registration trial enrolling. Rexlemestrocel-L: FDA cleared an LVAD GI-bleeding BLA filing "
                   "(Oct 2026, not yet filed); CLBP Ph3 (n=350) fully treated, 12-month readout 2027.")
r["inputs_reviewed"] = R

# ---------------- OCS
r = IX["OCS"]
r["cash"] = 300.5e6
r["cash_note"] = "Sep 30 2026 CHF 210.3M = $252.0M + ~$48.5M net from the Dec 7 2026 ATM sale to TCGX ($50M gross)"
set_shares(r, 67.33)   # 61.92M (Sep 30) + 5.405M ATM
r["modality"] = "Small molecule"   # privosegtor is a peptoid filed as an NDA (R&D Day Dec 8 2026)
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 1.2, "why": "ACUITY Ph2 (small): +18 letters LCVA vs placebo + steroid at month 3",
     "src": "https://www.sec.gov/Archives/edgar/data/1953530/000119312526445380/"},
    {"f": "regulator_agreed", "why": "PIONEER-1 (n~210) runs under an FDA Special Protocol Assessment",
     "src": "https://www.sec.gov/Archives/edgar/data/1953530/000119312526491010/"},
    {"f": "class_failure", "why": "Neuroprotection in optic neuritis has failed in RCTs (EPO, TONE: no RNFL benefit)",
     "src": "https://pubmed.ncbi.nlm.nih.gov/37094997/"}]
progs_replace(r, {"OCS-01", "Licaminlimab"}, [
    {"name": "OCS-01", "kind": "pipeline", "peak": 0, "pos": 0,
     "note": "Failed DIAMOND Ph3 in DME (Jun 1 2026); listed only to stop the default row valuing it"},
    {"name": "Licaminlimab", "kind": "pipeline", "stage": "Phase 2/3", "y": 3, "peak": 500e6, "pool_key": "dry_eye", "prevalence": 16000000, "pos": 0.3,
     "odds_ev": [{"f": "biomarker_selected", "lr": 1.4, "why": "TNFR1 CC genotype-selected; larger Ph2b effect in that genotype",
                  "src": "https://www.sec.gov/Archives/edgar/data/1953530/000119312526491010/"},
                 {"f": "high_placebo", "why": "Dry-eye symptom trials have high vehicle response (PREDICT-1 is a symptom trial)",
                  "src": "https://www.sec.gov/Archives/edgar/data/1953530/000119312526491010/"}],
     "ta": "Eye", "modality": "Antibody & protein",
     "note": "PREDICT-1 registrational topline early Jan 2027; DED 36M US+EU5 x ~0.5% genotype-selected x ~$3K net"}])
drop_cat(r, lambda e: e.get("e", "").startswith("licaminlimab PREDICT-1") or e.get("e", "").startswith("Licaminlimab PREDICT-1"))
cat_upsert(r, lambda e: e.get("e", "").startswith("Licaminlimab PREDICT-1"),
           {"t": "Jan '27", "e": "Licaminlimab PREDICT-1 registrational topline (TNFR1 dry eye)", "k": 1, "s": "2027-01-01",
            "d": "2027-01-15", "lab": "early Jan '27", "p": 4, "st": "up", "src": "R&D Day 6-K Dec 8 2026"})
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("privosegtor acute MS IND"):
        e.update({"st": "done", "out": "IND cleared (acute MS relapses)", "dd": "2026-11-30", "src": "R&D Day 6-K Dec 8 2026"})
    if e.get("e", "").startswith("Privosegtor PIONEER Ph3"):
        e.update({"e": "Privosegtor PIONEER-1 (optic neuritis, SPA) last patient enrolled", "s": "2027-07-01", "d": "2027-12-31",
                  "lab": "2H27", "note": "R&D Day: ~30 sites by YE26, last patient before end of 2027"})
r["catalyst"] = "Licaminlimab PREDICT-1 topline early Jan 2027; PIONEER-1 enrollment completes by end 2027"
r["call_reason"] = ("Privosegtor's Ph3 PIONEER-1 runs under an SPA after a small positive Ph2 (+18 letters), but neuroprotection has "
                    "failed before; licaminlimab's registrational dry-eye readout comes in early January 2027.")
r["val_note"] = ("Peak $600M; odds from the framework (Ph3 base, SPA and a small Ph2 up, neuroprotection's failures down). "
                 "OCS-01 failed in DME and is not valued.")
r["inputs_reviewed"] = R
T.setdefault("OCS", {})["th_cat"] = ("Licaminlimab PREDICT-1 topline (early Jan 2027); PIONEER-1 enrollment completes by end 2027. "
                                    "We would cut if PREDICT-1 misses.")

# ---------------- PYPD
r = IX["PYPD"]
r["cash"] = 30.5e6
r["cash_note"] = "Sep 30 2026 $15.5M + $15M Azurity NDA-acceptance milestone received after quarter end (Q3 6-K)"
P["PYPD"] = {"program": "BACFENSSI (D-PLEX100) - Azurity", "books_sales": "Azurity (US, Canada)", "terr": 0, "roy_in": 0.2,
             "dev_share": 0, "src": "Q3 2026 6-K (Nov 11 2026)", "date": "2026-11-11",
             "why": "Azurity sells BACFENSSI in the US/Canada; PolyPid receives tiered mid-teen to mid-twenties royalties (~20%) plus "
                    "a transfer price on supply (margin not modeled) and is eligible for >$290M regulatory/launch/sales milestones "
                    "(not credited). EU rights returned from ADVANZ (Oct 2026); EU MAA decision 2H 2027 is outside our US peak."}
r["pos_comm_why"] = "Approved Nov 24 2026 (colorectal, incisions >20cm); Azurity launch early 2027; NTAP decision Aug 2027"
drop_cat(r, lambda e: e.get("e", "").startswith("D-PLEX100 NDA review") or e.get("e", "").startswith("PDUFA decision (Nov 28"))
r["call_reason"] = ("BACFENSSI approved Nov 24 2026 for large-incision colorectal surgery; Azurity launches in early 2027 and pays "
                    "PolyPid ~20% royalties plus supply, so a $120M product is ~$25M a year to PolyPid.")
r["stage_full"] = ("Approved Nov 24 2026 as BACFENSSI (colorectal surgery, incision >20cm); Azurity US launch early 2027; "
                   "EMA MAA validated (decision 2H 2027); EU rights back from ADVANZ")
r["inputs_reviewed"] = R
T["PYPD"] = {"th_view": "BACFENSSI is approved and partnered; PolyPid earns royalties and supply margin on a small hospital product.",
             "th_cat": "Azurity launch (early 2027) and CMS NTAP decision (Aug 2027). We would cut if launch uptake stalls."}

# ---------------- SPRB
r = IX["SPRB"]
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 4, "why": "Registrational data done: CSF HS-NRE normalized up to 6 yrs (surrogate for AA)",
     "src": "https://www.sec.gov/Archives/edgar/data/1683553/000119312526039399/"},
    {"f": "single_arm_only", "why": "Open-label single-arm data vs natural history; confirmatory TrAnsform not started",
     "src": "https://www.sec.gov/Archives/edgar/data/1683553/000119312526452707/"},
    {"f": "regulator_agreed", "why": "Pre-BLA alignment on accelerated approval on CSF HS-NRE (Q2 2026)",
     "src": "https://www.sec.gov/Archives/edgar/data/1683553/000119312526452707/"},
    {"f": "cmc_risk", "lr": 0.7, "why": "Second PPQ batch due Dec 2026; BLA already slipped for manufacturing",
     "src": "https://www.sec.gov/Archives/edgar/data/1683553/000119312526452707/"}]
r["inputs_reviewed"] = R

# ---------------- VCRE
r = IX["VCRE"]
r["odds_ev"] = [{"f": "single_arm_only", "lr": 0.9, "why": "Only efficacy data: open-label AIR Ph2a vs external controls",
                 "src": "https://www.sec.gov/Archives/edgar/data/2124403/000110465926065450/tm269615-6_20fr12b.htm"}]
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("Buloxibutid ASPIRE Ph2b futility"):
        e.update({"st": "done", "out": "Passed; iDMC: continue unmodified", "dd": "2026-10-22",
                  "src": "https://www.sec.gov/Archives/edgar/data/2124403/000143774926033290/"})
r["stage_full"] = "Ph2b ASPIRE (n=378) passed pre-planned iDMC futility analysis Oct 22 2026 (continue unmodified); 52-week topline mid-2027"
r["call_reason"] = ("Buloxibutid's only efficacy data are open-label (FVC +23 mL vs a 115 mL external-control decline); ASPIRE "
                    "(n=378) passed futility and reads 52-week FVC in mid-2027.")
r["inputs_reviewed"] = R
T.setdefault("VCRE", {})["th_cat"] = ("ASPIRE 52-week topline (mid-2027). We would cut if placebo-controlled FVC benefit is under 50 mL.")

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(P, open(pp, "w"), ensure_ascii=False, indent=1)
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
print("o22 patch applied")
