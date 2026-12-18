"""Dec 18 2026 review, group 9 (ALMS AVLN CGEM EBS IAM KURA OLMA SANA TLX ZBIO). Each name rebuilt from its latest
10-Q / 8-K / press release before comparing with our inputs; only real errors are changed. Idempotent.
Reviewed and left as they were (inputs agree with the filings): AVLN, OLMA (catalyst duplicate removed only), SANA, ZBIO.
After applying, re-run scripts/build_pipeline_programs.py so TLX's judged programs replace the default rows.

- CGEM: zipalertinib was not valued at all. Taiho's NDA (2L EGFR ex20ins NSCLC) has a PDUFA date of Feb 27 2027 and the
  1L chemo-combination NDA is rolling; Cullinan holds a 50/50 US profit share plus $30M (2L) and $100M (1L) US approval
  milestones (Q3 2026 release). Valued as a judged program at Cullinan's half of US sales (US peak ~$350M: ~3K new ex20ins
  NSCLC a year, 2L plus a 1L combination share, ~10 months at ~$20K/month) and the milestones as a one-off stream.
  The key catalyst row carried the PDUFA date on the CLN-978 webcast; fixed.
- KURA: peak $900M assumed relapsed NPM1 plus a KMT2A label Komzifti does not have; two menin inhibitors share a relapsed
  market now running ~$0.4B a year combined (Komzifti Q3 $13.9M, +53% q/q; Revuforj with the broader label ~$45M/q),
  so relapsed NPM1 alone is ~$450M at peak (US+EU). Frontline (KOMET-017, 2028) stays a separate judged program.
  Call reason quoted the Q2 launch quarter.
- TLX: the default pipeline rows valued Zircaix (TLX250-CDx, kidney-cancer PET, CRL, resubmitting) at a $2.0B peak and
  Pixclara/TLX-101 (glioma PET, approved Sep 2026) twice ($800M as "TLX-101" plus "Floretyrosine F 18"), adding ~$2.45B.
  Imaging agents for these indications are small next to PSMA prostate imaging (Illuccix took years to ~$0.8B a year):
  Zircaix judged at $250M peak, 75% (resubmission), Pixclara as a marketed agent at $60M a year; duplicate suppressed.
- IAM: cash $387M -> $455M, the company's pro forma (Sep 30 $252.0M + ~$156M IPO net + $47M AbbVie upfront in Oct).
- EBS: FY26 revenue guide was cut on Nov 2 to $600-645M (from $645-675M), adj. EBITDA $110-140M; peak and note updated.
- ALMS: NDA submitted Dec 9 2026 (stale "filing 1H27" row closed); LUMUS SLE Ph2b already read out (missed overall,
  IFNGS-high subgroup only), so its 2027 row is closed as done.
- OLMA: duplicate OPERA-01 topline row removed.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
R = "2026-12-18"

# CGEM
r = IX["CGEM"]
progs = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).lower().startswith("zipalertinib")]
progs += [
    {"name": "Zipalertinib (Taiho; Cullinan 50% of US profit) 2L + 1L EGFR ex20ins NSCLC", "peak": 175e6, "pos": 0.8, "y": 1,
     "stage": "Filed", "kind": "pipeline",
     "note": "Cullinan's half of ~$350M US peak; PDUFA Feb 27 2027 (2L), 1L NDA rolling; Q3 2026 release"},
    {"name": "Zipalertinib US approval milestones (2L $30M, 1L $100M)", "peak": 130e6, "pos": 0.75, "kind": "marketed",
     "royalty": True, "yrs_left": 1, "note": "one-off milestones on US approvals; Q3 2026 release"},
]
r["programs"] = progs
cs = r.get("cat_sched") or []
for e in cs:
    if e.get("e", "").startswith("December 2026 webcast: CLN-978"):
        e.update({"t": "Dec '26", "s": "2026-12-01", "d": "2026-12-31", "lab": "Dec '26", "k": 0, "p": 4})
if not any("PDUFA" in e.get("e", "") and "ipalertinib" in e.get("e", "") for e in cs):
    cs.insert(0, {"t": "2/27/27", "e": "Zipalertinib 2L EGFR ex20ins NSCLC PDUFA (Taiho; Cullinan 50% US profit)", "k": 1,
                  "s": "2027-02-27", "d": "2027-02-27", "lab": "Feb 27 '27", "p": 5, "st": "up", "src": "Q3 2026 release Nov 2026"})
r["cat_sched"] = cs
r["catalyst"] = "Zipalertinib PDUFA Feb 27 2027 (2L EGFR ex20ins; 50/50 US profit share); CLN-978 multi-dose autoimmune data (Dec 2026)"
r["call_reason"] = ("Zipalertinib (Taiho) has a Feb 27 2027 PDUFA with Cullinan holding half of US profit plus $130M of approval "
                    "milestones; CLN-978's autoimmune data (71% hSLEDAI response in 14 SLE patients) are early. Cash {cash} vs a {cap} cap.")
r["inputs_reviewed"] = R

# KURA
r = IX["KURA"]
r["peak_sales"] = 450e6
r["peak_basis"] = "Relapsed NPM1m AML US+EU ~3K/yr x ~50% share x ~$140K/course (5 mo); frontline separate"
r["call_reason"] = ("Komzifti sold $13.9M in Q3 (+53% q/q, ~150 new starts), sharing the relapsed NPM1 market with Revuforj; "
                    "the value case is frontline (KOMET-007 CR 92% with 7+3 + quizartinib at ASH; KOMET-017 topline 2028), "
                    "with US profit split 50/50 with Kyowa Kirin.")
r["val_note"] = ("Relapsed NPM1 peak $450M (was $900M, which assumed a KMT2A label Komzifti does not have); frontline combinations "
                 "are a separate program. Launch odds 55% on a $56M run-rate.")
r["inputs_reviewed"] = R

# TLX
r = IX["TLX"]
progs = [x for x in (r.get("programs") or []) if x.get("name") not in ("TLX250", "TLX-101", "Floretyrosine F 18 ([18F]FET)")]
progs += [
    {"name": "TLX250", "peak": 250e6, "pos": 0.75, "y": 1, "stage": "Filed", "kind": "pipeline",
     "note": "Zircaix (89Zr-girentuximab PET, kidney cancer): CRL on third-party manufacturing, resubmission near term"},
    {"name": "TLX-101", "peak": 60e6, "pos": 0.8, "kind": "marketed",
     "note": "Pixclara (18F-FET glioma PET) approved Sep 2026, first doses Sep; small indication"},
    {"name": "Floretyrosine F 18 ([18F]FET)", "peak": 0, "pos": 0, "kind": "pipeline",
     "note": "same agent as TLX-101/Pixclara; listed only to stop the default row counting it twice"},
]
r["programs"] = progs
r["inputs_reviewed"] = R

# IAM
r = IX["IAM"]
r["cash"] = 455e6
r["cash_note"] = "pro forma: Sep 30 $252.0M + ~$156M IPO net (Oct) + $47M AbbVie upfront (Oct); 8-K Nov 16 2026"
r["inputs_reviewed"] = R

# EBS
r = IX["EBS"]
r["peak_sales"] = 622e6
r["peak_basis"] = "Product revenue: FY26 guide cut Nov 2 to $600-645M (NARCAN + biodefense); adj. EBITDA $110-140M"
r["val_note"] = ("Sales multiple 1.5x (judged): government biodefense contracts plus declining OTC NARCAN, with net debt. "
                 "FY26 guide cut twice (now $600-645M revenue, $110-140M adj. EBITDA); Q3 revenue $110M, -52%.")
r["inputs_reviewed"] = R

# ALMS
r = IX["ALMS"]
cs = []
for e in r.get("cat_sched") or []:
    if e.get("e") == "Envudeucitinib NDA filing (psoriasis)":
        continue  # superseded: NDA submitted Dec 9 2026 (row below)
    if e.get("e") == "LUMUS Ph2b SLE":
        e = dict(e, s="2026-08-01", d="2026-08-31", lab="2026", st="done",
                 out="LUMUS Ph2b SLE missed primary and secondary endpoints overall; IFNGS-high subgroup responded",
                 src="Q3 2026 release Nov 12 2026")
    cs.append(e)
r["cat_sched"] = cs
r["call_reason"] = ("Long: envudeucitinib hit two Ph3s in psoriasis (PASI90 68.0% and 62.1% at week 24, beating apremilast); "
                    "the NDA was submitted Dec 9 2026.")
r["inputs_reviewed"] = R

# OLMA
r = IX["OLMA"]
seen, cs = set(), []
for e in r.get("cat_sched") or []:
    if "OPERA-01" in e.get("e", "") and "topline" in e.get("e", "").lower():
        if "opera01" in seen:
            continue
        seen.add("opera01")
    cs.append(e)
r["cat_sched"] = cs
r["inputs_reviewed"] = R

for t in ("AVLN", "SANA", "ZBIO"):
    IX[t]["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False)
print("review 9: CGEM, KURA, TLX, IAM, EBS, ALMS, OLMA fixed; AVLN, SANA, ZBIO reviewed ok")
