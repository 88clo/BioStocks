"""Dec 18 2026 blind audit (data/audit.json): fixes for the 23 sampled names with call-changing or material findings.
Each finding was re-checked against its source before it was applied; where a reviewer's number was not supported it was not
used (noted per name). Cash, shares and market cap for GUTS, RCUS, SYRE and MDWD are left to the balance-sheet refresh.
Idempotent: sets values, replaces programs and catalyst entries by name. Also writes partner terms (data/partners.json)
for LKFT (royalty from Gilead) and KNSA (50/50 ARCALYST profit split with Regeneron)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"

def prog(t, name, **kw):
    """add or replace the program whose name starts with `name`"""
    r = IX[t]; P = r.get("programs") or []
    P = [q for q in P if not str(q.get("name", "")).startswith(name)]
    P.append(dict(name=name + (kw.pop("tail", "")), **kw)); r["programs"] = P

def cat(t, match, **kw):
    """update the catalyst entries whose text contains `match`"""
    for e in IX[t].get("cat_sched") or []:
        if match in str(e.get("e", "")): e.update(kw)

def add_cat(t, e):
    S = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S): S.append(e)

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

# ---- call-changing ----------------------------------------------------------------------------------------------------
# ACAD: the approved business (Nuplazid $760-775M and Daybue $505-520M 2026 guidance, Q3 net income $54M) was bundled into
# remlifanserin's 25% odds, so "if it fails" was $0. Lead = remlifanserin; the two marketed drugs are valued on their own.
setv("ACAD", drug="Remlifanserin (AD psychosis, Ph3) + marketed Nuplazid (pimavanserin) and Daybue (trofinetide)",
     peak_sales=1.5e9, pos=0.28, prevalence=2_000_000, net_price=15000,
     peak_basis="Remlifanserin in AD psychosis: ~2M US+EU, ~5% treated x $15K = $1.5B; RADIANT 60 mg missed narrowly (p=0.06)",
     val_note="Lead is remlifanserin (28%: RADIANT narrowly missed at 60 mg, consistent trends on all four scales; Ph3 continuing). "
              "Nuplazid and Daybue are valued separately as marketed (2026 guide $760-775M and $505-520M; Q3 net income $54M).",
     call_reason="Profitable base (Nuplazid + Daybue, $1.27-1.30B 2026 guide, $976M cash, no debt) plus a remlifanserin option after a narrow Ph2 miss; Nuplazid's formulation-patent appeal (1H27) decides 2030 vs 2038 exclusivity.")
prog("ACAD", "Nuplazid (Parkinson's psychosis)", peak=770e6, pos=0.85, y=0, kind="marketed",
     tail=" — 2026 guide $760-775M; 85% for the 1H27 patent appeal (lost: generics Oct 2030) and the 2029 IRA price")
prog("ACAD", "Daybue (Rett syndrome)", peak=650e6, pos=1.0, y=0, kind="marketed",
     tail=" — 2026 guide $505-520M, +39% y/y, EU approved Aug 2026")
cat("ACAD", "RADIANT detailed data at CTAD", st="done", out="RADIANT detail presented at CTAD Nov 17 2026", dd="2026-11-17")
add_cat("ACAD", {"t": "1H27", "e": "Federal Circuit ruling on Nuplazid '721 formulation patent (upheld: protection to 2038; lost: 2030)", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": "https://finviz.com/news/419718/"})

# CRSP: Casgevy carried no value. Q3 2026 revenue $99M (+30% q/q, ~6x y/y), >750 patients initiated; CRISPR shares program
# profit/loss 40% (Vertex 60%). Valued as 40% of a ~$2B gross peak, still ramping (launch odds 85%).
prog("CRSP", "Casgevy (CRISPR 40% of program profit/loss with Vertex)", peak=800e6, pos=0.85, y=0, kind="marketed",
     tail=" — 40% of a ~$2B gross peak; Q3 2026 $99M (+30% q/q), >750 patients initiated")
setv("CRSP", call_reason="Casgevy is ramping (Q3 $99M, +30% q/q; CRISPR holds 40%) under a Ph1b in vivo pipeline led by CTX310 (TG -63% at AHA).")
cat("CRSP", "CTX310 (ANGPTL3) in vivo Ph1b lipid data", st="done", out="Presented at AHA Nov 9 2026 (TG -63%, ANGPTL3 -65%)", dd="2026-11-09")
add_cat("CRSP", {"t": "Nov 8", "e": "Zugo-cel Ph1 systemic sclerosis data at ACR 2026", "s": "2026-11-08", "d": "2026-11-08", "lab": "Nov 8", "p": 3, "st": "done", "dd": "2026-11-08"})

# KNSA: valued on a judged 2.5x sales multiple with 70% launch odds, while ARCALYST already runs at ~$1.14B (Q3 $286M, +58%,
# 2026 guide $1.045-1.05B, net income $47M a quarter). The multiple was a proxy for the Regeneron profit split; the split is
# now explicit (partners.json), so ARCALYST goes on the DCF and KPL-387 (pivotal Ph3, data 2H27) is valued as a program.
setv("KNSA", ps_mult=None, pos_comm=0.9,
     val_note="ARCALYST on the DCF with the 50/50 Regeneron profit split (partner terms) instead of a 2.5x multiple; launch odds 90% (run-rate ~$1.14B against a $1.8B peak, +58% y/y). KPL-387 valued as a program (its peak is the extra beyond ARCALYST).",
     call_reason="ARCALYST guide raised to $1.045-1.05B (Q3 $286M, +58%); profitable with $569M cash and no debt; KPL-387 pivotal PASTORALE reads 2H 2027.")
IX["KNSA"].pop("ps_mult", None)
for q in IX["KNSA"].get("programs") or []:
    if q.get("name", "").startswith("KPL-387"): q.update(stage="Phase 3", y=2)

# IRD: LCA5 affects ~170 people in the US (company site), so a one-time therapy treats tens a year, not 1,300. The approved
# phentolamine eye drop (RYZUMVI; presbyopia approved Oct 16 2026) earns royalties from Viatris and was missing.
setv("IRD", prevalence=420, net_price=1_000_000, peak_sales=60e6,
     peak_basis="LCA5: ~170 US (company) + ~250 EU; one-time ~$1M, ~60 treated a year at peak = $60M (a possible PRV is not valued)",
     val_note="LCA5 peak cut $420M -> $60M: ~170 US patients per the company. Phentolamine (RYZUMVI) royalties from Viatris added (rates undisclosed, 'tiered double-digit'; valued at ~$25M a year).")
# BEST1 (Best vitelliform macular dystrophy, ~1 in 16-21K, i.e. far more patients than LCA5) is the larger opportunity
# and was valued only at a default; judged here (Ph1/2 cohort 2 dosed, topline Q1 2027, pivotal 2H27).
prog("IRD", "OPGx-BEST1 (Best disease)", peak=400e6, pos=0.15, y=4, stage="Phase 2", kind="pipeline",
     tail=" — ~15-20K US; one-time subretinal AAV; BIRD-1 topline Q1 2027, pivotal 2H27")
prog("IRD", "Phentolamine (RYZUMVI) royalties from Viatris", peak=25e6, pos=0.7, y=0, kind="marketed",
     tail=" — approved for mydriasis reversal and presbyopia (Oct 16 2026); tiered double-digit royalty, rate undisclosed")

# LKFT: the Dec 13 ASH data are out (ITP 96% complete response, 84% durable at week 24; AIHA 100% response, 55% CR; grade 1
# CRS only, no ICANS; 11% grade 3+ infections). Odds 8% -> 30% (small n, Ph1b; reviewer's 35-40% not used: denominators are
# not disclosed and infections need watching). Gilead books sales and pays a 20-23% tiered royalty (partners.json), so the
# peak is now the gross product peak.
setv("LKFT", pos=0.30, peak_sales=1.5e9, net_price=100000, prevalence=150000,
     peak_basis="Gamgertamig (Gilead books sales) in refractory ITP + wAIHA: ~15K treated x ~$100K = $1.5B gross; LKFT earns 20-23%",
     val_note="30% odds (from 8%): ASH Dec 13 showed ITP 96% complete response (84% durable at week 24) and AIHA 100% response with grade 1 CRS only; Phase 1b, small n. Valued as a 20-23% royalty on Gilead's sales.",
     call_reason="ASH Dec 13: gamgertamig ITP 96% CR, AIHA 100% response, grade 1 CRS only; Gilead runs registrational studies from 2027 and pays LKFT a 20-23% royalty.")
cat("LKFT", "ASH poster Dec 13", out="ITP 96% CR (84% durable wk 24); AIHA 100% response, 55% CR; G1 CRS 18%, no ICANS", dd="2026-12-13")

# LXEO: a $1.56B annual peak for a one-time gene therapy implies ~1,300 FA-cardiomyopathy patients treated a year (~3K US).
# LX2020 (PKP2 arrhythmogenic cardiomyopathy) had a positive interim (high dose n=7: NSVT -80%, PVC -44%), RMAT, and FDA
# openness to NSVT as an accelerated-approval surrogate; pivotal start 2H27.
setv("LXEO", peak_sales=600e6, net_price=2_000_000, prevalence=6000,
     peak_basis="LX2006 one-time AAV in FA cardiomyopathy (~3K US + ~3K EU): ~300 treated a year x ~$2M = $600M",
     call_reason="LX2006 pivotal reads Aug 2027; LX2020 (PKP2) interim positive (high-dose NSVT -80%), RMAT, pivotal 2H 2027.")
prog("LXEO", "LX2020 (PKP2 arrhythmogenic cardiomyopathy)", peak=1.2e9, pos=0.2, y=4, stage="Phase 2", kind="pipeline",
     tail=" — interim NSVT -80% (high dose, n=7); RMAT; FDA open to NSVT surrogate for accelerated approval")

# MNOV: ~480 patients x $150K understated an oral ALS add-on (Relyvrio did ~$380M in its first full year).
setv("MNOV", peak_sales=350e6, prevalence=60000, net_price=60000,
     peak_basis="Ibudilast oral add-on in ALS: ~60K US+EU, ~10% x ~$60K = $350M (Relyvrio ~$380M in year one)")

# RZLT: odds of 65% blend tumor HI with congenital HI, but the $150M peak was tumor HI only; FDA recommended a congenital-HI
# BLA (Oct 2026) and upLIFT is fully positive (14/16, p<0.0001). Peak now covers both, matching the odds.
setv("RZLT", peak_sales=300e6, prevalence=3000, net_price=300000,
     peak_basis="Tumor HI ~$150M (~150/yr US+EU at ~$350K) + congenital HI ~$150M (~2K refractory x ~25% x ~$300K)",
     call_reason="upLIFT fully positive in tumor HI (14/16 responders, p<0.0001); FDA recommended a congenital-HI BLA despite sunRIZE's miss; BLA 2027.")

# GERN: the Royalty Pharma synthetic royalty ($125M, Nov 2024: 7.75% of US RYTELO sales up to $500M a year, capped at 1.65x
# = $206M by mid-2031, else 2.0x) is debt-like; ~$175M remains to the cap. IMpactMF was stopped (Oct 2026).
setv("GERN", debt=297.1e6,
     debt_note="$122.1M Pharmakon loan + ~$175M left to the 1.65x cap on the Royalty Pharma synthetic royalty (7.75% of US RYTELO sales)")
cat("GERN", "IMpactMF myelofibrosis OS data", st="done", out="Discontinued Oct 2026 after a DMC futility finding on OS", dd="2026-10-28")

# CTOR: debt-like obligations were understated: notes $6.4M (incl. the $10M term-loan tranche) + due to Citius Pharma $10.0M
# + license payable $15.65M, all but the notes current (total current liabilities $58.8M vs $16.6M cash at 6/30). Peak $245M
# -> $100M: launch run-rate ~$6M a year in r/r CTCL, where mogamulizumab is entrenched.
setv("CTOR", debt=32.05e6, peak_sales=100e6,
     debt_note="Notes $6.4M + due to related party (Citius Pharma) $10.0M + license payable $15.65M (6/30/26)",
     peak_basis="Lymphir in r/r CTCL: ~570 treated x ~$175K = $100M; run-rate ~$6M a year, mogamulizumab entrenched")

# GUTS (text only; cash, shares and cap are for the balance-sheet refresh): the thesis read Long against an AVOID call.
setv("GUTS", call_reason="Revita's pivotal cohort met its 6-month co-primary (80% vs 67% weight loss kept, p=0.0023); runway only into Q2 2027 with a covenant, so financing decides the outcome. De Novo submission late Q4 2026.")

# ---- material -----------------------------------------------------------------------------------------------------------
# RAPP: the positive bipolar-mania Ph2 (Oct 20 2026; YMRS -3.1 vs placebo, p=0.045, n=253) was not valued.
prog("RAPP", "RAP-219 in bipolar mania", peak=700e6, pos=0.3, y=4, stage="Phase 2", kind="pipeline",
     tail=" — Ph2 met primary (YMRS -3.1, p=0.045, n=253); Ph3s planned 2H27")
setv("RAPP")
# AKTS: second clinical program not valued.
prog("AKTS", "AKY-2519 (Ac-225 B7-H3)", peak=1.0e9, pos=0.06, y=6, stage="Phase 1", kind="pipeline",
     tail=" — Ph1b in mCRPC and NSCLC, data 2027")
setv("AKTS")
# CORT: the lead peak ($3B) described the whole cortisol franchise while Korlym and Cushing's relacorilant are separate
# programs (double count). Lifyorli alone: Q3 $91.4M (+92% q/q). Cushing's PDUFA extended to Mar 17 2027 to agree labeling.
setv("CORT", peak_sales=1.2e9, pos_comm=0.75,
     peak_basis="Lifyorli (relacorilant + nab-paclitaxel) in platinum-resistant ovarian: ~6K treated x ~$200K = $1.2B",
     catalyst="Relacorilant Cushing's PDUFA Mar 17 2027 (extended to agree labeling); EC decision on Lifyorli ovarian by YE2026")
for q in IX["CORT"].get("programs") or []:
    if q.get("name", "").startswith("relacorilant in Cushing"): q.update(pos=0.7, name="relacorilant in Cushing's (NDA resubmitted; PDUFA Mar 17 2027, extended to agree labeling)")
# MDWD: NexoBrid (burns) business missing; odds 30% -> 45% (VALUE uses the complete-debridement endpoint EscharEx met vs
# vehicle in ChronEx; same enzyme approved). Reviewer's 50% trimmed: venous-leg-ulcer Ph3s are hard to run.
prog("MDWD", "NexoBrid (burns)", peak=35e6, pos=0.8, y=0, kind="marketed",
     tail=" — FY25 $17M, 2026 guide $24-26M (at risk), 2027 guide $32-35M; low gross margin")
setv("MDWD", pos=0.45)
# RLAY: vascular anomalies (ReInspire 75% lesion response at ASH; FDA-aligned expansion for accelerated approval, topline
# end-2027) and lirafugratinib royalties (approved; licensed to Elevar) not valued.
prog("RLAY", "Zovegalisib in PIK3CA vascular anomalies", peak=400e6, pos=0.45, y=2, stage="Phase 2", kind="pipeline",
     tail=" — 75% lesion response (ASH Dec 14 2026); FDA-aligned expansion, topline end-2027")
prog("RLAY", "Lirafugratinib royalties (Elevar)", peak=20e6, pos=0.8, y=0, kind="marketed",
     tail=" — approved FGFR2-fusion cholangiocarcinoma; royalty rate undisclosed")
setv("RLAY")
# TRVI: $50K a year is high for an oral antitussive; the $1.5B peak depends on refractory chronic cough (RCC).
setv("TRVI", net_price=25000, prevalence=2_000_000,
     peak_basis="Haduvio: IPF cough + refractory chronic cough (~2M US+EU RCC); ~60K treated x ~$25K = $1.5B, needs RCC (LAKE Ph2b)")
# RCUS: PRISM-1 was discontinued for futility Nov 23 2026 but still listed as upcoming.
cat("RCUS", "Quemliclustat Ph3 PRISM-1", st="done", out="Discontinued for futility Nov 23 2026", dd="2026-11-23")
setv("RCUS")
# VNDA: Quimilza got a CRL (~Dec 14) for third-party fill-finish only (label agreed); Bausch Health's ~$455M bid was rejected.
cat("VNDA", "Quimilza (GPP BLA) PDUFA", st="done", out="CRL: third-party fill-finish (capping/crimping) only; label agreed", dd="2026-12-14")
add_cat("VNDA", {"t": "2027", "e": "Quimilza resubmission after the manufacturing-only CRL", "s": "2027-01-01", "d": "2027-12-31", "lab": "2027", "p": 2, "st": "up"})
setv("VNDA", catalyst="Quimilza CRL (manufacturing only, Dec 14) -> resubmission 2027; BYSANTI launch",
     call_reason="Quimilza CRL was fill-finish only (label agreed), so a delay not a rejection; Vanda rejected Bausch Health's ~$455M bid; BYSANTI launching.")
# ANRO: ALTO-207 is not biomarker-selected; cash $320M with runway through 2030; FDA aligned on Ph3 PACE-2 (Dec 10). The
# reviewer's lower peak (~$1.0-1.5B, off-label substitution by the two generic components) is a judgement, not a sourced
# error, so the $2.4B peak is kept and the risk is written into the basis for the owner to weigh.
setv("ANRO", drug="ALTO-207 (pramipexole + ondansetron fixed-dose combination)",
     peak_basis="Adjunctive TRD: ~150K treated x ~$16K = $2.4B; risk: both components are generic (off-label substitution)",
     catalyst="PACE-1 Ph2b topline 2H 2027; PACE-2 Ph3 starts early 2027 (FDA aligned Dec 10)",
     call_reason="FDA aligned Dec 10 on Ph3 PACE-2 (early 2027) alongside PACE-1 (topline 2H 2027); cash $320M, runway through 2030.")
cat("ANRO", "PACE-2 Ph3 initiation", e="PACE-2 Ph3 initiation early 2027 (FDA aligned Dec 10 2026)")
# RANI: runway is guided through end-2027, not "well under a year".
setv("RANI", val_note="5% odds (was 11%): oral delivery of peptides by device has a long history of failure; bioavailability data but no weight-loss data. Cash $45M, runway guided to end-2027, so a raise is likely before efficacy data.")
# ACHV: renamed AchieveRx, trades as QUIT since Nov 10 2026 (price-feed check left to the balance/price refresh).
setv("ACHV")

json.dump(D, open(p, "w"), ensure_ascii=False)

# ---- partner terms ------------------------------------------------------------------------------------------------------
pp = root / "data/partners.json"; P = json.load(open(pp))
P["LKFT"] = {"program": "Gamgertamig (Gilead)", "books_sales": "Gilead (worldwide ex-Greater China)", "terr": 0, "roy_in": 0.215,
             "dev_share": 0.3, "src": "Gilead press release on completing the Ouro acquisition (Jun 4 2026)", "date": "2026-06-04",
             "why": "Gilead holds worldwide rights ex-Greater China (Keymed) and books sales; Lakefront receives tiered 20-23% royalties (21.5% midpoint). Lakefront runs the Ph1/2, Gilead leads registrational studies, so Lakefront's share of remaining development is small (30% assumed)."}
P["KNSA"] = {"program": "ARCALYST (Regeneron)", "books_sales": "Kiniksa", "terr": 1, "split": 0.5, "dev_share": 1,
             "src": "Kiniksa Q3 2026 8-K (Oct 27 2026); Regeneron license", "date": "2026-10-27",
             "why": "Kiniksa books ARCALYST sales and splits collaboration profit 50/50 with Regeneron (Q3 collaboration expense $105.8M)."}
open(pp, "w").write("{\n" + ",\n".join(f" {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in P.items()) + "\n}\n")  # one line per entry, as the file is kept

# ---- thesis text that contradicted the facts or the call -----------------------------------------------------------------
tp = root / "data/theses.json"; T = json.load(open(tp)); TH = T["theses"]
if "GUTS" in TH: TH["GUTS"]["th_view"] = "Revita met its pivotal co-primary (patients kept ~80% of GLP-1 weight loss vs 67% with sham), but runway only reaches Q2 2027, so financing drives the outcome."
if "RZLT" in TH: TH["RZLT"]["th_view"] = "Ersodetug works in tumor HI (14/16, p<0.0001) and FDA invited a congenital-HI BLA; the question is size: ~$300M peak across both against the {cap} cap."
if "GERN" in TH and "th_miss" in TH["GERN"]: TH["GERN"]["th_miss"] = TH["GERN"]["th_miss"].replace("and $122M of debt", "and ~$300M of debt-like obligations (Pharmakon loan plus the Royalty Pharma royalty to its cap)")
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("audit fixes applied: 23 names")
