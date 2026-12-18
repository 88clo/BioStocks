"""Dec 18 2026 full review, group 4 of 10 (AGIO ARDX BHVN CUVL GHRS INVA NGNE PMVP SRPT VIR).
Protocol: each name was first rebuilt from primary sources (Q3 2026 8-K/10-Q/20-F, company releases, conference data), then
compared with our inputs; only errors with a source are changed. Where we agreed (ARDX, NGNE, the VIR and SRPT core inputs),
nothing was changed except stale catalyst rows. Idempotent: sets values, replaces programs and catalyst rows by name.
Sources:
  AGIO  Q3 8-K Nov 5 2026: AQVESME/PYRUKYND $55.4M (4.3x y/y), SCD PDUFA extended to Feb 1 2027 (REMS), $907M cash
        https://www.sec.gov/Archives/edgar/data/0001439222/000143922226000129/agio-110526xfyxex991earnin.htm
  BHVN  Q3 release (cash $164M at 9/30, Oberland notes $264M, Ono $80M received Oct 20, troriluzole NDA accepted, PDUFA 1Q27
        with AdCom); SK closing Dec 3 2026 ($350M received, $50M in a year, mid-teens to low-20s US royalty, $150M milestones)
        https://biospace.com/press-releases/biohaven-reports-recent-business-developments-and-third-quarter-2026-financial-results
        https://finviz.com/news/429503/biohaven-and-sk-biopharmaceuticals-close-strategic-global-licensing-agreement-for-kv7-ion-channel-platform-and-opakalim-biohavens-lead-candidate-for-epilepsy
  CUVL  FY26 (Jun 30 2026): revenue A$94.0M, NPAT A$33.9M, cash A$252.1M (10th straight profit); CUV105 vitiligo Ph3 missed
        (6-K Dec 16 2026) https://www.fool.com.au/2026/08/27/clinuvel-pharmaceuticals-posts-10th-consecutive-profit-and-maintains-dividend/
        https://www.sec.gov/Archives/edgar/data/0001290877/000149315226056944/ex99-1.htm
  GHRS  Q3 release: EOP2 meeting Q1 2027, pivotal TRD program to start after it (not started); $350.6M cash, no debt
        https://biospace.com/press-releases/gh-research-reports-third-quarter-2026-financial-results-and-provides-business-update
  INVA  Q3 2026: strategic investments $535.5M (incl. 67.4% of Armata), royalties $54.7M, IST $49.4M, cash $581.4M, 2028 notes $261M
        https://www.panabee.com/news/innoviva-earnings-q3-2026-ended-2026-09-30
  PMVP  ENA 2026 (Nov 20): all-cohort ORR 36% (61/168), ovarian 45% (n=101), PROC primary 48% (31/65, mDOR 10.4 mo),
        endometrial 45% (5/11); NDA Q1 2027 https://finviz.com/news/425821/
  SRPT  Q3 2026: net product revenue $323.8M (PMO $240.3M, ELEVIDYS $83.5M), FY26 guide $1.25-1.30B; FSHD1/DM1 siRNA data Dec 14
        https://www.panabee.com/news/sarepta-therapeutics-earnings-q3-2026
        https://www.rttnews.com/3723107/sarepta-reports-new-clinical-data-for-experimental-treatments-in-fshd-and-dm1.aspx
  VIR   Q3 release: VIR-5500 (PSMA masked TCE) proof of concept, Fast Track, pivotal trials 2027; ECLIPSE 1 met primary (Nov 8)
        https://biospace.com/press-releases/vir-biotechnology-provides-corporate-update-and-reports-third-quarter-2026-financial-results
"""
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

# AGIO: the approved thalassemia + PK-deficiency franchise ($55.4M in Q3, 4.3x y/y) was folded into the sickle-cell sNDA's peak,
# so the model gave it $0 if SCD is not approved. Lead = SCD only; the approved franchise is valued on its own.
setv("AGIO", peak_sales=1.0e9, prevalence=150000, net_price=230000,
     peak_basis="SCD US+EU ~150K; ~3% (4.5K) on mitapivat (Hb benefit, no VOC win, REMS) x ~$230K net",
     rev_other_q=55.4e6,
     val_note="Lead = mitapivat in sickle cell (PDUFA Feb 1 2027, extended over REMS). The approved thalassemia + PK-deficiency "
              "franchise ($55.4M in Q3, 4.3x y/y; 619 cumulative AQVESME starts, ~75% persistent) is valued separately as marketed.")
prog("AGIO", "AQVESME/PYRUKYND (thalassemia + PK deficiency)", peak=500e6, pos=0.7, y=0, kind="marketed",
     tail=" — Q3 $55.4M (4.3x y/y); ~$500M peak, 70% to get there", rev=221.6e6)

# BHVN: cash missed the Ono $80M (Oct 20) and SK $350M (Dec 3) receipts; the opakalim royalty and troriluzole were not valued.
setv("BHVN", cash=560e6,
     cash_note="9/30 $164M + Ono $80M (Oct 20) + SK $350M at close (Dec 3) + SK $50M due Dec 2027 (PV ~$45M) − ~$80M est. Q4 net burn",
     call_reason="Graves' (BHV-1300, Ph3 enrolling) and IgAN (BHV-1400, Ph3 start 4Q26) decide it; SK ($350M at close Dec 3) and Ono "
                 "($80M) funded the company and leave an opakalim royalty; troriluzole PDUFA 1Q27 with an AdCom after a 2025 CRL.")
prog("BHVN", "Troriluzole (SCA)", peak=300e6, pos=0.3, y=1, stage="Filed", kind="pipeline",
     tail=" — resubmitted NDA, PDUFA 1Q27 with AdCom after Nov 2025 CRL; SCA ~15K US + ~20K EU")
prog("BHVN", "Opakalim royalty from SK Biopharm", peak=100e6, pos=0.45, kind="marketed", royalty=True, yrs_left=10,
     tail=" — mid-teens to low-20s US royalty + $150M milestones; RISE 3 Ph3 pending, partial hold; timing-adjusted $/yr to us")

# CUVL: the established, profitable EPP business had no revenue entered, so "if it fails" was ~$0 and it sat at 30% launch odds.
setv("CUVL", rev_q=16.2e6, net_income=23.4e6, peak_sales=90e6, pos_comm=0.5,
     peak_basis="EPP US+EU ~10K diagnosed; ~700 on implants x ~$130K; FY26 flat at A$94M (~US$65M)",
     val_note="SCENESSE (EPP) is an established, profitable product: FY26 revenue A$94.0M (~US$65M), NPAT A$33.9M, cash A$252.1M. "
              "Peak $90M at 50%: EU growth vs softer US and new EPP rivals (dersimelagon, bitopertin). Vitiligo not valued after CUV105 missed.",
     call_reason="Profitable EPP business (FY26 A$94M revenue, A$34M profit) priced near its A$252M (~US$174M) cash after the "
                 "Dec 16 vitiligo Ph3 miss; the vitiligo option is now worth little.")

# GHRS: the pivotal program has not started (EOP2 meeting Q1 2027), so approval is ~4 years away, not the Phase-3 default.
setv("GHRS", pos=0.45, yrs_appr=4,
     val_note="45%: Ph2b MADRS -15.5 vs placebo at Day 8 is large, but psychedelic trials risk functional unblinding, the inhaler "
              "device drew a 2024-25 FDA hold, and the pivotal program starts only after the Q1 2027 EOP2 meeting (approval ~2030).")
cat("GHRS", "Ph3 start (treatment-resistant depression)", st="done", out="Slipped: pivotal start now after the Q1 2027 EOP2 meeting", dd="2026-11-12")

# INVA: ~$535M of strategic investments (67.4% of Armata, Syndeio and others) were not valued anywhere.
setv("INVA", investments=535.5e6, inv_haircut=0.75,
     investments_note="Q3 2026 strategic investments $535.5M (fair value; incl. 67.4% of Armata); counted at 75% for illiquidity")

# PMVP: peak reflected ovarian only; ENA 2026 data (36% ORR across 168 Y220C patients) make a tumor-agnostic label a real option.
setv("PMVP", peak_sales=200e6,
     peak_basis="Y220C ~1% of solid tumors: PROC label ~$80M + ~50% x ~$250M tumor-agnostic (36% ORR all, n=168)",
     val_note="Peak $200M: first label is platinum-resistant ovarian (48% ORR, n=65, mDOR 10.4 mo; ~800 pts/yr US+EU); the "
              "all-tumor 36% ORR (endometrial 45%, lung 21%, breast 17%) gives roughly even odds of a tumor-agnostic expansion.")

# SRPT: call reason quoted Q1 2026; DM1/FSHD data are out; FSHD1 program added (counted once judged-multiple names value programs).
setv("SRPT", call_reason="Q3 net product revenue $323.8M (PMO $240M, ELEVIDYS $84M after the 2025 boxed warning); FY26 guide "
                         "$1.25-1.30B and non-GAAP operating profit; FSHD1 siRNA (6MWT +14.6 m vs -9.9 m) heads to registrational work in 2027.")
cat("SRPT", "SRP-1003 (DM1) and SRP-1001 (FSHD) MAD data", st="done", dd="2026-12-14",
    out="FSHD1: ~90% DUX4-gene knockdown, 6MWT +14.6 m vs -9.9 m placebo; DM1: 54% DMPK knockdown, splicing not consistent",
    src="RTTNews Dec 14 2026")
prog("SRPT", "SRP-1001 (FSHD1 siRNA)", peak=1.0e9, pos=0.2, y=5, stage="Phase 2", kind="pipeline",
     tail=" — FSHD ~30-40K US+EU; registrational start 2027")

# VIR: the PSMA masked T-cell engager (proof of concept, Fast Track, pivotal starts 2027) was not valued; stale 4Q26 row.
prog("VIR", "VIR-5500 (PSMA masked TCE, mCRPC)", peak=1.5e9, pos=0.12, y=5, stage="Phase 1", kind="pipeline",
     tail=" — proof of concept and Fast Track; pivotal trials planned 2027")
cat("VIR", "Tobevibart", st="done", dd="2026-11-08", out="ECLIPSE 1 met its primary endpoint (44% vs 0% composite at Wk 48)")
IX["VIR"]["inputs_reviewed"] = TODAY

# NGNE: stale 2H26 row (Embolden is over-enrolled, all 25 in the primary analysis); inputs otherwise agree.
cat("NGNE", "pivotal design/more data", st="done", dd="2026-11-10", out="Embolden over-enrolled; 25 dosed in the primary analysis; topline 2H27")
IX["NGNE"]["inputs_reviewed"] = TODAY
# ARDX: reviewed, agree (IBSRELA $96.3M Q3 +23%, guide $350-370M; XPHOZAH $110-120M; $1.3B franchise peak at 60% launch odds).
IX["ARDX"]["inputs_reviewed"] = TODAY

json.dump(D, open(p, "w"), ensure_ascii=False)

tp = root / "data/theses.json"; T = json.load(open(tp)); TH = T["theses"]
TH.setdefault("CUVL", {}).update({
    "th_view": "Profitable EPP business priced near its cash after the vitiligo miss.",
    "th_cat": "Board decision on the vitiligo program (mid-Jan 2027). We would cut if EPP sales fall >15% as dersimelagon and bitopertin arrive."})
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("review group 4 applied: 10 names")
