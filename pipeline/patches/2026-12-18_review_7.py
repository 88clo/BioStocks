"""Dec 18 2026 name-by-name review, group 7 (ALEC ATYR CCCC DMRA GYRE JANX NVAX RIGL TARA XBIT).
Protocol: an independent view from primary sources (Q3 2026 releases/10-Qs, Dec 2026 8-Ks, conference data), then reconciled
with our inputs; only sourced errors are changed, judgement calls we agree with are left. Idempotent.
- ALEC: cash 193.7M -> 293.9M. Q3 release: $138.7M at 9/30 "plus the $100M Genentech upfront payment and ~$75M gross from the
  October offering" fund operations into 2H 2029; less the $15M Spur option paid Nov 2. The upfront is contractual cash the
  company counts in its runway, so leaving it out understated value by ~$100M.
- ATYR: text said "Strong short" while the model calls it a long; after the 1-for-40 split (Oct 29) the company trades far
  below its ~$49M of 9/30 cash, burning ~$4M a month while it looks for a Phase 3 partner. The Ph3-start event is partner-
  dependent, not guided.
- CCCC: peak $2.4B -> $1.2B. Cemsidomide's registrational path is MOMENTUM (single-arm, ~100 pts, 4L+ after an IKZF1/3 degrader,
  anti-CD38, PI and a TCE or CAR-T); earlier lines need Phase 3s against BMS's mezigdomide/iberdomide, which are years ahead.
  Two stale 2H26 events moved: the elranatamab data are guided mid-2027 (Q3 release).
- GYRE: CONPRAY (hydronidone) received FULL NMPA approval Dec 16 2026 (launch 1H27, NRDL application summer 2027). Gyre owns
  69.7% of Gyre Pharmaceuticals, which holds ETUARY and hydronidone, so the company keeps 69.7% of product economics
  (econ_share). Net price $40K -> $3K (China, NRDL-level; the basis already said so); pool = 2.6M diagnosed CHB liver fibrosis.
- JANX: call_reason was the placeholder "Agree."; JANX013 + JANX007 Phase 1 dosed (Q3 release) and JANX011 healthy-volunteer data
  (Nov 9: >90% B-cell depletion at 3 mg, grade 1 CRS only) recorded as done.
- RIGL: call_reason was the placeholder "Agree."
- TARA: odds 0.33 -> 0.45. ADVANCED-2 BCG-unresponsive (Nov 30): CR any time 63% (35/56), 6-mo 70%, 12-mo 43% (KM 49%). That
  clears the bar FDA has approved on in BCG-unresponsive NMIBC (pembrolizumab ~19% and nadofaragene ~24% CR at 12 months);
  Inlexzo's 82% limits share (peak), not approvability. Registrational cohort completes enrollment YE2026, BLA mid-2028.
- XBIT: vilamakitug TASKIN (randomized, double-blind Ph2, investigator-sponsored, n=159) met its prespecified 12-month OS criterion
  in refractory mCRC (61.3% vs 55.7%; right-sided subgroup HR 0.38, n=37, exploratory), Oct 19 2026. Not in our inputs; added as
  a judged program (registrational trial still needed) and the call text replaced.
- DMRA, NVAX: reviewed, no sourced error (DMRA inputs match the Q3 release; NVAX's royalty/milestone case is a judgement we keep)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p))
tp = root / "data/theses.json"; TH = json.load(open(tp))
R = {r["ticker"]: r for r in D}
DAY = "2026-12-18"
def ev(r, match, **kw):
    for e in r.get("cat_sched") or []:
        if match.lower() in str(e.get("e", "")).lower(): e.update(kw); return e
def add_ev(r, e):
    cs = r.setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in cs): cs.append(e)
def add_prog(r, pr):
    ps = r.get("programs") if isinstance(r.get("programs"), list) else []
    r["programs"] = [x for x in ps if x.get("name") != pr["name"]] + [pr]
def th(t, **kw):
    TH.setdefault("theses", {}).setdefault(t, {}).update(kw)

r = R.get("ALEC")
if r:
    r["cash"] = 293.9e6
    r["val_note"] = ("PoS 8%: preclinical, but both legs are validated (amyloid removal by lecanemab/donanemab; TfR shuttling by "
                     "trontinemab). Peak $2B: ~10-15% of a $12-15B anti-amyloid market for a later shuttle entrant. Cash $294M = "
                     "$138.7M at 9/30 + $100M Genentech upfront + ~$70M net Oct offering - $15M Spur payment (Q3 release: runway into 2H 2029).")
    r["inputs_reviewed"] = DAY

r = R.get("ATYR")
if r:
    r["call_reason"] = ("Efzofitimod missed its Ph3 primary endpoint (p=0.33); a partner-dependent FVC Ph3 is the path. After the "
                        "1-for-40 split the stock trades well below its {cash} of cash, but ~$4M a month of burn erodes it.")
    th("ATYR", th_view=r["call_reason"],
       th_cat="A Phase 3 partner or a return of capital. We would cut if burn continues with no partner by mid-2027.")
    ev(r, "global Ph3 initiation", st="und", note="partner-dependent (Q3 2026: 60% headcount cut; Ph3 only with a partner)")
    r["inputs_reviewed"] = DAY

r = R.get("CCCC")
if r:
    r["peak_sales"] = 1.2e9
    r["peak_basis"] = "4L+ RRMM post-degrader/TCE ~8K pts/yr US+EU x $150K course; earlier lines need Ph3s behind BMS CELMoDs"
    ev(r, "elranatamab combo update", st="moved", note="Q3 2026 release: data from all elranatamab cohorts mid-2027",
       s="2027-04-01", d="2027-09-30", lab="mid-27", t="mid-27")
    ev(r, "Cemsidomide", st="moved", note="Q3 2026 release: MOMENTUM enrollment completes 1Q27, initial ORR 2H27",
       s="2027-07-01", d="2027-12-31", lab="2H27", t="2H27")
    r["inputs_reviewed"] = DAY

r = R.get("GYRE")
if r:
    r["econ_share"] = 0.697
    r["net_price"] = 3000
    r["prevalence"] = 2600000
    r["peak_basis"] = "CHB liver fibrosis China ~2.6M diagnosed; ~170K treated x ~$3K NRDL-level = $500M; Gyre keeps 69.7%"
    r["call_reason"] = ("Long: CONPRAY (hydronidone) won full NMPA approval for CHB liver fibrosis on Dec 16 with no approved "
                        "competitor; launch 1H27, NRDL 2027. Gyre owns 69.7% of the operating company, which also sells ETUARY.")
    th("GYRE", th_view=r["call_reason"])
    r["val_note"] = ("Peak $500M at China NRDL-level pricing (~$3K a year); ETUARY (China IPF) is the existing business. Gyre keeps "
                     "69.7% of both (its stake in Gyre Pharmaceuticals). Launch odds 50%: first-in-class, uptake unproven.")
    r["inputs_reviewed"] = DAY

r = R.get("JANX")
if r:
    r["call_reason"] = ("Long on cash: {cash} of cash exceeds the {cap} cap. JANX007 (PSMA TRACTr) has a 7.3-month median PFS, "
                        "in line with xaluritamig and pasritamig, so the edge is CRS control, not efficacy; JANX011 (CD19 ARM) "
                        "showed >90% B-cell depletion in healthy volunteers.")
    ev(r, "JANX013 clinical initiation", st="done", out="JANX013 + JANX007 Phase 1 in mCRPC: first patient dosed",
       dd="2026-11-05", src="Q3 2026 release (Nov 5)")
    add_ev(r, {"t": "Nov 9", "e": "JANX011 (CD19 ARM) healthy-volunteer Phase 1 data", "s": "2026-11-09", "d": "2026-11-09",
               "lab": "Nov '26", "p": 3, "st": "done", "dd": "2026-11-09",
               "out": ">90% peripheral B-cell depletion in 3 of 5 at 3 mg; grade 1 CRS only; ITP study 1H27, RA 2H27",
               "src": "BioPharm International, Nov 9 2026"})
    r["inputs_reviewed"] = DAY

r = R.get("RIGL")
if r:
    r["call_reason"] = ("Long: a profitable base of TAVALISSE, REZLIDHIA, GAVRETO and newly launched VEPPANU (2026 guide "
                        "$290-295M ex-VEPPANU) carries the value; R289 in lower-risk MDS is the upside.")
    r["inputs_reviewed"] = DAY

r = R.get("TARA")
if r:
    r["pos"] = 0.45
    r["val_note"] = ("Approval odds 45%: BCG-unresponsive CR 63% any time, 43% at 12 months (KM 49%) clears the bar FDA approved "
                     "pembrolizumab (~19% at 12 mo) and nadofaragene (~24%) on; Inlexzo's 82% caps share, which the peak carries. "
                     "Registrational cohort completes enrollment YE2026; BLA mid-2028.")
    r["call_reason"] = ("Long: TARA-002's BCG-unresponsive 12-month CR of 43% clears FDA's past approval bar, the BCG-naive cohort "
                        "(BCG shortage) is the bigger prize, and the company trades near its {cash} of cash.")
    r["inputs_reviewed"] = DAY

r = R.get("XBIT")
if r:
    add_prog(r, {"name": "Vilamakitug, refractory right-sided mCRC (TASKIN Ph2 met 12-mo OS criterion)", "kind": "pipeline",
                 "stage": "Phase 2", "peak": 400e6, "pos": 0.10, "y": 5,
                 "src": "Targeted Oncology, Oct 20 2026; basis: ~12K right-sided 3L+ mCRC/yr US+EU x 30% x $110K course"})
    add_ev(r, {"t": "Oct 19", "e": "TASKIN Ph2 (vilamakitug + TAS-102 in refractory mCRC) final efficacy", "s": "2026-10-19",
               "d": "2026-10-19", "lab": "Oct '26", "p": 3, "st": "done", "dd": "2026-10-19",
               "out": "12-mo OS 61.3% vs 55.7% (criterion met, not powered for difference); right-sided HR 0.38 (n=37)",
               "src": "Targeted Oncology, Oct 20 2026"})
    r["call_reason"] = ("Long on cash: {cash} of cash against a {cap} cap; vilamakitug met its OS criterion in a randomized Ph2 in "
                        "refractory colorectal cancer (strongest in right-sided tumours) and is in a Ph2 in axial spondyloarthritis.")
    r["inputs_reviewed"] = DAY

for t in ("DMRA", "NVAX"):
    if t in R: R[t]["inputs_reviewed"] = DAY

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
print("review 7: 10 names reviewed (8 changed)")
