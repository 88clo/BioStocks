"""Dec 18 2026 long/short review, group 1 of 10 (ABEO ALT BBTX COAG EVMN IMRX LYCA PEPG SION TVTX).
Audit protocol: each name built independently from its Q3 2026 release / 10-Q / 8-Ks first, then compared with our inputs.
Only real errors are changed; where our number was defensible it is left as is (IMRX). Idempotent: sets values, replaces
programs and catalyst entries by name. Judged programs in r.programs replace the default pipeline entry of the same drug
the next time scripts/build_pipeline_programs.py runs (ABEO ABO-801, COAG sutacimig, TVTX pegtibatinase).
Sources (Q3 2026 releases unless noted):
  ABEO https://biospace.com/press-releases/abeona-therapeutics-reports-third-quarter-2026-financial-results-and-zevaskyn-commercial-progress
  ALT  https://www.biospace.com/press-releases/altimmune-announces-positive-topline-results-from-reclaim-phase-2-trial-of-pemvidutide-in-alcohol-use-disorder
       https://www.panabee.com/news/altimmune-earnings-q3-2026
  BBTX https://www.sec.gov/Archives/edgar/data/0002044950/000162828026078023/ex991-bambusaxq32026quarte.htm
  COAG https://nasdaq.com/articles/hemab-coag-q3-2026-earnings-call-transcript
  EVMN https://biospace.com/press-releases/evommune-reports-third-quarter-2026-financial-results-and-provides-business-highlights
  IMRX https://biospace.com/press-releases/immuneering-reports-third-quarter-2026-financial-results-and-provides-business-updates
  LYCA https://www.sec.gov/Archives/edgar/data/0001806540/000162828026076810/lyciaex991.htm
  PEPG https://biospace.com/press-releases/pepgen-announces-pricing-of-125-million-public-offering
       https://finviz.com/news/419875/pepgen-announces-positive-phase-2-freedom2-dm1-10-mgkg-results-demonstrating-highest-reported-splicing-correction-and-improvements-across-multiple-functional-measures
  SION https://biospace.com/press-releases/sionna-therapeutics-reports-third-quarter-2026-financial-results
  TVTX https://www.sec.gov/Archives/edgar/data/0001438533/000143853326000074/a2026q3_8-kxex991.htm
       https://nasdaq.com/articles/travere-tvtx-q3-2026-earnings-call-transcript"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def prog(t, name, **kw):
    r = IX[t]; P = [q for q in (r.get("programs") or []) if not str(q.get("name", "")).startswith(name)]
    P.append(dict(name=name + kw.pop("tail", ""), **kw)); r["programs"] = P

def cat(t, match, **kw):
    for e in IX[t].get("cat_sched") or []:
        if match in str(e.get("e", "")): e.update(kw)

def drop_cat(t, match):
    IX[t]["cat_sched"] = [e for e in (IX[t].get("cat_sched") or []) if match not in str(e.get("e", ""))]

def add_cat(t, e):
    S = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S): S.append(e)

# ABEO: two assets beyond ZEVASKYN were mis-valued. (1) FAYUVI (Ultragenyx UX111, Sanfilippo A) was approved Sep 2026 and
# pays Abeona tiered royalties of up to 8% plus commercial milestones: not valued at all. (2) ABO-801 (APT-1011 fluticasone
# ODT for EoE, Phase 3-ready, bought from Ellodi) was carried by the default pipeline at a $1.68B oncology-style peak; an
# oral steroid in EoE competes with Dupixent and Eohilia, and Abeona owes low-to-mid-teens royalties and a $30M approval
# milestone. ZEVASKYN inputs agree with the Q3 facts (15 patients treated, $13.5M Q3, 8 QTCs); cash $134.9M + $30M PIPE.
prog("ABEO", "FAYUVI royalties (Ultragenyx, Sanfilippo A)", peak=1.2e7, pos=0.9, y=0, kind="marketed", royalty=True, yrs_left=8, rev=1.2e7,
     note="Approved Sep 2026; up to 8% tiered royalty on a one-time gene therapy (~$150M/yr average sales judged) = ~$12M/yr")
prog("ABEO", "ABO-801", peak=2.2e8, pos=0.45, y=4, stage="Phase 3", kind="pipeline",
     tail=" (fluticasone ODT, eosinophilic esophagitis)",
     note="Phase 3-ready oral steroid in EoE vs Dupixent/Eohilia; ~$250M product peak less low-to-mid-teens royalty to Ellodi")
setv("ABEO")

# ALT: the positive RECLAIM Phase 2 in alcohol use disorder (n~100, heavy drinking days -1.45/wk vs placebo, p=0.0014;
# EOP2 meeting Dec 2026) is a second indication the model did not value. MASH lead inputs unchanged (cash $480M, debt $35M ok).
prog("ALT", "Pemvidutide in alcohol use disorder", peak=1.0e9, pos=0.30, y=4, stage="Phase 2", kind="pipeline",
     note="RECLAIM Ph2 met primary (HDD -1.45/wk vs placebo, p=0.0014, -9.1% weight); EOP2 Dec 2026; AUD drugs are rarely used, GLP-1s competing")
setv("ALT")

# BBTX: cash was below the post-IPO figure ($57.2M at 9/30 + ~$170M net IPO in Nov + ~$18M over-allotment in Dec).
# Odds 8% -> 12%: Phase 1 immunology base rate (~10-12%) with a validated target (IL-4Ra, as Dupixent) and a double-blind
# PoC that was significant from week 1; held at the base rate because differentiation vs Dupixent is unproven.
# BBT002 (IL-4Ra x IL-5; COPD/CRSwNP data 1H27) was not valued at all.
setv("BBTX", cash=245e6, pos=0.12,
     val_note="Odds 12%: Phase 1 immunology base rate; IL-4Ra is validated (Dupixent) and the double-blind PoC was significant from week 1, but quarterly dosing and benefit over Dupixent are unproven.")
prog("BBTX", "BBT002", peak=1.5e9, pos=0.08, y=7, stage="Phase 1", kind="pipeline", tail=" (IL-4Ra x IL-5; COPD, CRSwNP)",
     note="4-week COPD and 12-week CRSwNP data 1H27; Dupixent already approved in both")

# COAG: the lead peak ($2.4B) mixed two assets at one odds. HMB-002 alone: ~50K US VWD patients need treatment (company);
# ~10K prophylaxis candidates US+EU x ~$200K = $2.0B. Sutacimig (Glanzmann + FVII deficiency, ~10K patients in key markets)
# is now in a single-arm Phase 3 (SOLARA, ~75 pts, run-in starting before YE26), not Phase 2 as the default pipeline had it.
setv("COAG", peak_sales=2.0e9,
     peak_basis="HMB-002 only: ~10K VWD prophylaxis candidates US+EU x ~$200K; sutacimig valued separately")
prog("COAG", "Sutacimig", peak=5.0e8, pos=0.50, y=3, stage="Phase 3", kind="pipeline", tail=" (Glanzmann thrombasthenia; FVII deficiency)",
     note="SOLARA single-arm Ph3 (~75 pts) starting; Ph2 LTE ATBR -62% to -84%; ~10K GT+FVII patients x 20% x ~$250K")
cat("COAG", "SOLARA Ph3 run-in", st="done", dd="2026-11-12", out="SOLARA initiated; first participants enter run-in before YE26 (Q3 call)", src="Q3 2026 call")
drop_cat("COAG", "HMB-002 Ph1/2 bleed-reduction data (VWD)")   # the next HMB-002 update is EAHAD Feb 2027 (already listed)

# EVMN: the call reason ("too small to short") contradicted the model's Short and cited the old CSU miss; EVO301's Ph2a
# met its primary endpoint (EASI -55% vs -22% placebo at week 12, two doses). Peak and odds left: defensible judgements.
setv("EVMN", call_reason="EVO301 (IL-18BP) met its Ph2a (EASI -55% vs -22% placebo at wk 12, two doses); Ph2b (~200 pts) starts mid-2027, so no efficacy test before 2028; EVO756 dropped in AD, migraine Ph2b 2H27.")

# IMRX: inputs agree with the Q3 release (cash $166.1M, runway into 4Q28, MAPKeeper 301 enlarged to ~570 pts, topline
# mid-2028). Odds 30% are generous for a PDAC Phase 3 but supported by the 17.3-month single-arm OS; left as judged.
drop_cat("IMRX", "Atebimetinib Ph2a 1L PDAC survival updates")    # follow-up extended; the update moved to 1H27 (listed)
setv("IMRX")

# LYCA: cash below the post-IPO figure ($138.2M at 9/30 + ~$335M net IPO in Oct). Odds 6% -> 10%: IgE is a validated
# target in food allergy (Xolair approved 2024) and one dose removed 96% of IgE; still Phase 1 with a new modality.
setv("LYCA", cash=473e6, pos=0.10,
     val_note="Odds 10%: Phase 1 base rate; IgE is validated in food allergy (Xolair) and one 70 mg dose removed 96% of IgE, but there are no patient data and catalytic degraders are a new modality.")

# PEPG: cash missed the $125M offering (25M shares at $5.00, closed ~Nov 13); market cap already counted the new shares.
# $104.8M + ~$117M net. FREEDOM2 10 mg/kg results (Nov 10) recorded; US partial clinical hold continues.
setv("PEPG", cash=222e6)
cat("PEPG", "FREEDOM2-DM1 10mg/kg cohort data", st="done", dd="2026-11-10",
    out="10 mg/kg (n=6 vs 2 placebo): splicing correction 46.5%, vHOT -3.9 s, grip +16%; no serious AEs; US partial hold continues",
    src="PepGen release Nov 10 2026")

# SION: the call reason described an imminent sweat-chloride readout; in fact the SION-719 add-on Ph2a missed (company
# stopped it), 46% of staff were cut in Sep 2026, and the AscenSION Ph2 of SION-451+SION-2222 only starts in Q1 2027.
# The Long rests on cash ($249.8M, runway into 2H29) above the market cap, which is right.
setv("SION", call_reason="Trades below its {cash} of cash (runway into 2H29 after a 46% layoff); SION-719 add-on missed its Ph2a, and the SION-451+SION-2222 Ph2 only starts in Q1 2027.")
cat("SION", "Q3 results / SION-451+SION-2222 combo strategy reassessment", st="done", dd="2026-11-10",
    out="SION-719 add-on Ph2a missed and was stopped; 46% workforce cut; focus on SION-451+SION-2222", src="Sionna Q3 2026 release")

# TVTX: the $1.3B peak was below where FILSPARI already runs: Q3 net sales $200.2M (+120% YoY, ~$800M a year) with
# ~1,930 new patient starts in the quarter, full IgAN approval and the only approved FSGS label; management targets $3B+
# by 2033. First principles: ~18K persistent US patients (IgAN + FSGS) x ~$115K net = ~$2.1B; set $2.2B, below management
# because APRIL inhibitors and atrasentan compete in IgAN. Tiopronin ($20M a quarter, declining) is a separate small
# business, so it comes out of the lead's run-rate. Pegtibatinase (classical HCU, Ph3 topline 2H27) was on a $1.2B
# default peak; HCU is ~3-4K patients US+EU.
setv("TVTX", peak_sales=2.2e9, rev_other_q=20e6,
     peak_basis="FILSPARI US: ~18K persistent IgAN+FSGS patients x ~$115K net; Q3 run-rate $800M, +120% YoY",
     call_reason="FILSPARI Q3 net sales $200.2M (+120% YoY), ~1,930 new patient starts, full IgAN approval and the only FSGS label; patents to 2037; $604M convertibles.")
prog("TVTX", "Tiopronin (Thiola/Thiola EC)", peak=3.5e7, pos=1.0, y=0, kind="marketed", royalty=True, yrs_left=5, rev=8.0e7,
     note="$20M a quarter and declining; ~45% margin = ~$35M/yr pre-tax")
prog("TVTX", "Pegtibatinase", peak=4.5e8, pos=0.55, y=2, stage="Phase 3", kind="pipeline", tail=" (classical homocystinuria)",
     note="HARMONY Ph3 (~70 pts) topline 2H27; ~3-4K HCU patients US+EU, ~1.5K treated x ~$300K")

json.dump(D, open(p, "w"), ensure_ascii=False); print("review group 1 applied: 10 names")
