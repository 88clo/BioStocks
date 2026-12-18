"""Dec 18 2026 full review, group 10 of 10: ALNY AVXL CHRS EIKN IMCR LENZ PBYI SEPN TRAX ZVRA.
Protocol: an independent view from primary sources first (Q3 2026 releases / 10-Qs), then reconciled with our inputs.
Only real errors are changed; where we agreed, the inputs stand (inputs_reviewed set on every name).
Sources:
- ALNY Q3 2026 8-K (Nov 2026): net product revenue $1,291.9M (+52%), AMVUTTRA $1,130.4M (+65%); FY26 guidance
  $4.7-5.1B reiterated (not cut); cash+investments ~$3.6B; converts ~$1.01B.
  https://www.sec.gov/Archives/edgar/data/0001178670/000117867026000074/alny2026q3earningsrelease.htm
- CHRS Q3 2026 release: cash $83.6M includes collections owed on as $19.6M of TSA payables; term loan $52.6M; LOQTORZI $14.0M
  (+25% y/y); 30% headcount cut; casdozokitug Ph2 data 1H27; tagmokitug refocused on esophageal cancer.
  https://biospace.com/press-releases/coherus-oncology-reports-third-quarter-2026-financial-results-and-announces-strategic-prioritization-plan
- IMCR Q3 2026 8-K: KIMMTRAK $102.2M; TEBE-AM (KIMMTRAK, 2L+ cutaneous melanoma) enrolled 540, OS topline Q2 2027;
  PRISM-MEL-301 (brenetafusp + nivolumab, 1L) still enrolling. https://www.sec.gov/Archives/edgar/data/0001671927/000167192726000034/pressrelease-q32026.htm
- PBYI Q3 2026 8-K: royalty revenue guided $18-19M for 2026 (ex-US partners), not in our NERLYNX run-rate; cash $108.5M, no debt.
  https://www.sec.gov/Archives/edgar/data/0001401667/000143774926035279/ex_1011140.htm
- SEPN Q3 2026 release: SEP-631 (MRGPRX2 NAM) positive Ph1 (Mar 2026); SEP-204 (oral TSHR NAM, Graves/TED) Ph1 start 1Q27;
  Novo Nordisk oral cardiometabolic collaboration ($195M upfront, milestones). https://biospace.com/press-releases/septerna-highlights-business-progress-and-reports-third-quarter-2026-financial-results
- TRAX Q3 2026 release: cash $155.6M at Sep 30, pro forma $343M after the $200M October private placement (market cap already
  counts the new shares). https://biospace.com/press-releases/first-tracks-biotherapeutics-reports-third-quarter-2026-financial-results-and-provides-business-update
- EIKN Q3 2026 release: EIK1001 = BDB001 (in-licensed), so the default pipeline row 'BDB001' double-counted the lead (fixed in
  data/drug-aliases.json + scripts/build_pipeline_programs.py). https://biospace.com/press-releases/eikon-therapeutics-reports-third-quarter-2026-financial-results-and-provides-clinical-updates
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p))
R = {r["ticker"]: r for r in D}

def progs(t, add, drop=()):
    r = R[t]; P = [x for x in (r.get("programs") or []) if x.get("name") not in drop]
    names = {x.get("name") for x in P}
    for x in add:
        if x["name"] not in names: P.append(x)
    r["programs"] = P

# ALNY: inputs agree (peak $12B on a $4.5B AMVUTTRA run-rate, debt incl. royalty liabilities verified); the reason said
# guidance was cut, but Q3 reiterated $4.7-5.1B.
R["ALNY"]["call_reason"] = ("AMVUTTRA sold $1.13B in Q3 (+65%) and 2026 product guidance of $4.7-5.1B was reiterated; "
    "the stock fell ~25% on slower new-patient growth, while our $12B peak needs ~40K patients on drug worldwide.")

# AVXL: inputs agree (cash $118M at Jun 30, no debt; EU path closed, US Ph3 still to be agreed: odds 1%). Text only.
R["AVXL"]["call_reason"] = ("Long as cash value: {cash} of cash and no debt against a {cap} cap; blarcamesine needs a new "
    "US Phase 3 (EU path closed), so we give it ~1% and value the company on cash less burn.")

# CHRS: $19.6M of the reported cash is owed back under the transition-services agreement.
R["CHRS"]["cash"] = 64.0e6
R["CHRS"]["cash_note"] = "Q3 2026 cash $83.6M less $19.6M TSA payables (collections owed to the Udenyca buyer)"
R["CHRS"]["call_reason"] = ("LOQTORZI sold $14.0M in Q3 (+25% y/y); after a 30% headcount cut the company needs $25-30M a "
    "quarter to cover core burn, with ~$64M of own cash and a $52.6M term loan, so a raise is likely before casdozokitug data (1H27).")

# EIKN: the lead's odds stand (single-arm ORR 63% vs ~48-58% for pembro-chemo alone; IO add-ons in 1L NSCLC have a poor
# record). Pipeline double count fixed outside this patch (BDB001 alias).
# IMCR: the next catalyst (TEBE-AM, Q2 2027) is KIMMTRAK in 2L+ cutaneous melanoma and was not valued.
progs("IMCR", [{"name": "Tebentafusp TEBE-AM Ph3 (2L+ cutaneous melanoma, OS topline Q2 2027)", "peak": 5.0e8, "pos": 0.35,
    "y": 1, "kind": "pipeline", "note": "HLA-A*02:01+ (~45%) of ~15K post-PD-1 advanced melanoma patients/yr US+EU; ~25% share x $300K; Ph2 OS signal, Ph3 OS endpoint"}],
    drop=())
for x in R["IMCR"]["programs"]:
    if x.get("name") == "Brenetafusp (PRAME) Ph3 in melanoma":
        x["name"] = "Brenetafusp PRISM-MEL-301 Ph3 (1L cutaneous melanoma + nivolumab; enrolling)"
R["IMCR"]["call_reason"] = ("KIMMTRAK is a ~$410M-a-year franchise (Q3 $102.2M); the next test is TEBE-AM, KIMMTRAK in "
    "2L+ cutaneous melanoma (540 patients, OS topline Q2 2027), with brenetafusp's 1L Phase 3 behind it.")
R["IMCR"]["cat_sched"] = [c for c in (R["IMCR"].get("cat_sched") or []) if c.get("e") != "Brenetafusp TEBE-AM Ph3 (cutaneous melanoma) + PRISM-MEL-301"]

# PBYI: ex-US royalties ($18-19M guided for 2026) were not valued.
progs("PBYI", [{"name": "NERLYNX ex-US royalties (licensees)", "kind": "marketed", "peak": 1.85e7, "pos": 1.0, "royalty": True,
    "yrs_left": 4, "rev": 1.85e7, "note": "2026 royalty revenue guided $18-19M; falling with generic neratinib in China"}])

# SEPN: real programs beyond SEP-479 were not listed (short thesis stands: odds and peak on SEP-479 agree).
progs("SEPN", [
    {"name": "SEP-631 (oral MRGPRX2 NAM, chronic urticaria; Ph1 positive Mar 2026)", "peak": 8.0e8, "pos": 0.07, "y": 6, "kind": "pipeline"},
    {"name": "SEP-204 (oral TSHR NAM, Graves/TED; Ph1 start 1Q27)", "peak": 1.0e9, "pos": 0.05, "y": 7, "kind": "pipeline"}])

# TRAX: cash on the same date as the share count.
R["TRAX"]["cash"] = 343.0e6
R["TRAX"]["cash_note"] = "Pro forma: $155.6M at Sep 30 2026 + $200M October private placement (company: pro forma $343M)"

# LENZ, ZVRA: inputs agree (LENZ cash $197.3M, 31.4M shares, VIZZ $2.6M in Q3; ZVRA cash $270.9M, no debt, MIPLYFFA $34.0M).
for t in ("ALNY", "AVXL", "CHRS", "EIKN", "IMCR", "LENZ", "PBYI", "SEPN", "TRAX", "ZVRA"):
    R[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("review group 10 applied")
