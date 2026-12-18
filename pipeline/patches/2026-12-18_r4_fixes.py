"""Dec 18 2026: fixes from the round-4 blind audit (data/audit.json round 4; reviewer files audit4_B*.json). Each change was
checked against the cited source; judgement calls are marked as ours. Idempotent.
Call-changing findings:
- HROW: only VEVYE was valued, at a $1.4B cap. Q3 2026 8-K: revenue $99.3M = VEVYE $39.7M + IHEEZO $25.3M + TRIESENCE $10.7M
  + other branded ~$7.8M + non-branded ~$15.8M; FY26 guide $350-365M reaffirmed; adj. EBITDA guide cut to >$40M. The
  VEVYE peak $300M -> $400M (ours: Q3 run-rate $159M growing ~35% q/q). The non-VEVYE business (~$238M/yr) is now a separate operating-profit stream (our judgement: ~$65M/yr for 10 yrs at 90%,
  ~27% margin after its own selling cost; IHEEZO's QUELL Ph4 missed non-inferiority), and taken out of VEVYE's run-rate.
- SION: $40K net price was wrong for a CFTR modulator (Trikafta/Alyftrek ~$250K US net, ~$150K EU): $200K blended; ~5.6K
  patients -> $1.1B peak. SION-2222 is galicaftor, a TMD1 (type-I) corrector, not an NBD2 stabilizer. Odds kept at 8%.
- VOR: odds 37% -> 60% (ours). Same molecule, same indication: RemeGen's randomized placebo-controlled China Ph3 (n=114)
  gave MG-ADL -5.74 vs -0.91 and QMG -8.66 vs -2.27 at week 24, and telitacicept is approved in China for gMG; Vor's global
  UPSTREAM MG Ph3 is fully enrolled (topline 1H27). Held below the 70%+ of a straight replication for higher placebo
  response in global trials and a crowded FcRn/complement field.
- OBX: cash $214.9M -> $324.4M (Sep 30 2026, Q3 8-K Ex.99.1, after the Aug 2026 $350M PIPE); no borrowings.
- SLDB: peak $2.52B -> $1.4B (ours). One-time DMD gene therapy, third to market behind Elevidys (peaked ~$1.5B run-rate as
  first mover with a broad label) and RGX-202; ~700 treated a year at ~$2.0M. Odds kept at 35%.
Material findings: ALEC (Genentech AL050 economics), IAM (programs, area tag), LQDA (Q3 sales, PH-ILD text), ARVN (ARV-393
odds, vepdegestrant milestones), ARWR (sNDA submitted), SRZN (BI SZN-413 + arbitration), CLDX (AD failure), OKUR (text),
ODTX (price drove the orphan category), TECX (programs), CABA (text, withdrawn catalysts), XBIT/ACIU/AXSM (text)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"
def prog(t, name, **kw):
    r = I[t]; P = [x for x in (r.get("programs") or []) if x.get("name") != name]; P.append(dict(name=name, **kw)); r["programs"] = P
def cat_done(t, frag, out, dd=TODAY, src=None):
    for e in I[t].get("cat_sched") or []:
        if frag.lower() in str(e.get("e", "")).lower() and e.get("st") != "done":
            e["st"] = "done"; e["out"] = out; e["dd"] = dd
            if src: e["src"] = src
# --- HROW
r = I["HROW"]
prog("HROW", "IHEEZO + TRIESENCE + other branded + non-branded (base business operating profit)", kind="marketed", royalty=True,
     peak=65e6, pos=0.9, yrs_left=10, rev=238e6,
     note="Q3 2026: non-VEVYE revenue $59.6M (IHEEZO $25.3M, TRIESENCE $10.7M, other branded ~$7.8M, non-branded ~$15.8M); ~27% operating margin; QUELL missed")
r["rev_other_q"] = 59.6e6
cat_done("HROW", "QUELL", "IHEEZO QUELL Ph4 missed its non-inferiority primary (55.2% vs 59.7%); secondaries favoured IHEEZO", "2026-11-09",
         "https://www.sec.gov/Archives/edgar/data/0001360214/000162828026072195/hrow-20261109xpressrelease.htm")
r["peak_sales"] = 4.0e8
r["peak_basis"] = "VEVYE: Q3 2026 $39.7M (+35% q/q, ~$159M run-rate); ~270K of ~3M branded dry-eye patients x ~$1.5K net = $400M"
r["call_reason"] = "Revenue runs at ~$400M a year (FY26 guide $350-365M; VEVYE $39.7M of Q3's $99.3M), but adj. EBITDA guidance was cut to >$40M against $293M of notes; IHEEZO's QUELL Ph4 missed."
# --- SION
r = I["SION"]
r["net_price"] = 200000; r["peak_sales"] = 1.12e9
r["peak_basis"] = "~5.6K F508del patients switching (~6% of ~90K US+EU) x ~$200K blended net (CFTR modulator parity) = $1.1B"
r["drug"] = "SION-451 + SION-2222 (NBD1 stabilizer + galicaftor, a TMD1 corrector)"
r["moa"] = "CFTR NBD1 stabilizer (SION-451) combined with galicaftor (SION-2222, ex-AbbVie ABBV-2222), a TMD1/type-I corrector"
r["val_note"] = "8% odds; CF is well served by Trikafta and Alyftrek and an earlier add-on failed. Priced at modulator parity (~$200K blended net)."
# --- VOR
r = I["VOR"]
r["pos"] = 0.60
r["val_note"] = "Odds 60%: RemeGen's randomized placebo-controlled China Ph3 (n=114) met (MG-ADL -5.74 vs -0.91; QMG -8.66 vs -2.27 at wk 24) and telitacicept is approved in China for gMG; global UPSTREAM MG is fully enrolled (topline 1H27). Held below a straight replication for higher placebo response in global trials."
r["call_reason"] = "Telitacicept's global gMG Ph3 (UPSTREAM MG, fully enrolled) reads out 1H27 after the same drug won a placebo-controlled Ph3 in China and was approved there; {cash} of cash funds into early 2029."
# --- OBX
r = I["OBX"]
r["cash"] = 324354000.0; r["cash_note"] = "Sep 30 2026 cash, equivalents and marketable securities (Q3 8-K Ex.99.1), after the Aug 2026 $350M PIPE"
r["debt"] = 0.0; r["debt_note"] = "No borrowings in the Q3 release (liabilities are operating)"
r["call_reason"] = "Amsoki-cel (OBX-115) showed 67% ORR at the RP2D (n=15), IL-2-free with no ICANS; the registration cohort finishes enrolling 1Q27 with topline by YE27."
# --- SLDB
r = I["SLDB"]
r["peak_sales"] = 1.4e9
r["peak_basis"] = "One-time DMD gene therapy, 3rd to market: ~700 treated/yr x ~$2.0M = $1.4B (Elevidys peaked ~$1.5B as first mover)"
cat_done("SLDB", "IMPACT Ph3 enrollment", "IMPACT Ph3 dosing since Q2 2026, enrollment ongoing; 53 patients dosed across SGT-003 trials (Nov 3)", "2026-11-12",
         "https://biospace.com/press-releases/solid-biosciences-reports-third-quarter-2026-financial-results-and-provides-business-updates")
# --- ALEC
prog("ALEC", "AL050 licensed to Genentech (milestones + tiered royalties; risk-weighted)", kind="marketed", royalty=True, peak=40e6, pos=0.2, yrs_left=8,
     note="$100M upfront received (in cash); up to $1.17B milestones plus tiered royalties; early-stage, so risk-weighted (~$40-60M PV)")
# --- IAM
r = I["IAM"]; r["ta"] = "Cancer solid"
prog("IAM", "IAM217 (KIF18A inhibitor; IND cleared)", kind="pipeline", stage="Phase 1", peak=1.0e9, pos=0.05, y=7, note="IND cleared 2026")
prog("IAM", "Platform partnerships (AbbVie, Bayer, Takeda: milestones; risk-weighted)", kind="marketed", royalty=True, peak=15e6, pos=0.5, yrs_left=6,
     note="AbbVie $47M upfront (Sep 2026, in cash); Bayer and Takeda milestones received; future milestones risk-weighted")
# --- LQDA
r = I["LQDA"]; r["rev_q"] = 222.7e6; r["indication"] = "Pulmonary arterial hypertension (PAH)"
r["rev_note"] = "Q3 2026 YUTREPIA net sales $222.7M (8-K Ex.99.1)"
# --- ARVN
for x in I["ARVN"].get("programs") or []:
    if x.get("name", "").startswith("ARV-393"): x["pos"] = 0.15; x["note"] = (x.get("note") or "") + "; odds 15% (ours): Phase 1 heme with 53% ORR / 33% CR in n=15"
prog("ARVN", "Vepdegestrant milestones (Arvinas share of up to $320M from Rigel; risk-weighted)", kind="marketed", royalty=True, peak=40e6, pos=0.3, yrs_left=4,
     note="Rigel pays mid-teens to mid-20s% tiered royalties + up to $320M milestones, shared with Pfizer (split undisclosed, 50% assumed)")
# --- ARWR
cat_done("ARWR", "sHTG sNDA submission", "sNDA submitted (FY2026 release, Nov 12); STAR 6-month review, launch prep for 2Q27", "2026-11-12",
         "https://biospace.com/press-releases/arrowhead-pharmaceuticals-reports-2026-fiscal-year-end-results")
I["ARWR"]["call_reason"] = I["ARWR"]["call_reason"].replace("a 6-month review of the sNDA planned by YE2026", "a 6-month review of the sNDA submitted in November")
# --- SRZN
prog("SRZN", "SZN-413 licensed to Boehringer Ingelheim (milestones + royalties; risk-weighted)", kind="marketed", royalty=True, peak=10e6, pos=0.2, yrs_left=8,
     note="BI started ICC arbitration in Oct 2026 seeking a 50% cut to royalties/milestones and repayment of a $5.0M milestone")
# --- CLDX
r = I["CLDX"]
cat_done("CLDX", "Prurigo nodularis data", "PN program discontinued Jul 2026", "2026-07-21")
r.setdefault("cat_sched", []).append({"t": "Nov 19 2026", "e": "Barzolvolimab Ph2 in atopic dermatitis", "s": "2026-11-19", "d": "2026-11-19", "lab": "Nov 19",
    "p": 3, "st": "done", "out": "Missed primary and key secondaries; AD development discontinued", "dd": "2026-11-19",
    "src": "https://biospace.com/press-releases/celldex-reports-results-from-phase-2-study-of-barzolvolimab-in-atopic-dermatitis"}) if not any("atopic dermatitis" in str(e.get("e", "")) for e in r.get("cat_sched") or []) else None
r["call_reason"] = "Both Ph3 CSU trials hit all endpoints, including in omalizumab-refractory patients, ahead of a 2027 BLA; a $250.6M raise at $28 (Dec 10) funds the launch. Barzolvolimab failed in PN (Jul) and atopic dermatitis (Nov 19), so CSU is the whole story."
# --- OKUR
I["OKUR"]["call_reason"] = "OnKure reset to preclinical after deprioritizing OKI-219; OKI-345's IND is 1H27, a year-plus behind zovegalisib (Ph3) and approved PI3K drugs. The value is {cash} of cash against a {cap} cap."
I["OKUR"]["peak_basis"] = "OKI-345 (pan-mutant PI3Ka) in HR+/HER2- breast, crowded: ~4,600 x $130K = $0.6B"
# --- ODTX: $120K net for an oral UC drug pushed it into the orphan cost category
r = I["ODTX"]; r["net_price"] = 40000
r["peak_basis"] = "UC ~900K US+EU; ~8% (~75K) on an oral advanced therapy x ~$40K net = $3B"
# --- TECX
prog("TECX", "TX2100 (HHT; Fast Track, Ph2 TIDAL early 2027)", kind="pipeline", stage="Phase 1", peak=6e8, pos=0.08, y=6,
     note="HHT ~70K US+EU; severe bleeders ~12K x ~$50K")
prog("TECX", "TX45 in PH-ILD (ALPINE Ph2)", kind="pipeline", stage="Phase 2", peak=6e8, pos=0.1, y=5, note="PH-ILD ~30K US+EU treated; Tyvaso is the bar")
# --- CABA
r = I["CABA"]
r["call_reason"] = "A Grade 5 ICANS death paused all RESET trials and guidance was withdrawn (Dec 14); the case is now {cash} of cash against a {cap} cap, not the 83% drug-free myositis responses."
for e in r.get("cat_sched") or []:
    if e.get("st") == "up" and any(k in str(e.get("e", "")) for k in ("RESET-Myositis", "registrational data", "BLA submission", "SLE CAR-T")):
        e["st"] = "done"; e["out"] = "withdrawn: dosing paused after the Dec 14 Grade 5 ICANS event"; e["dd"] = "2026-12-14"
# --- text
I["XBIT"]["val_note"] = "5% odds on the lead (axial SpA Ph2); vilamakitug met its OS criterion in a randomized Ph2 in refractory colorectal cancer (TASKIN), valued as a separate program."
I["ACIU"]["call_reason"] = I["ACIU"]["call_reason"].replace("cash runway only into Q4 2027", "cash runway into Q1 2028")
r = I["AXSM"]; r["drug"] = "Auvelity (dextromethorphan/bupropion) + Symbravo, Sunosi"
r["val_note"] = "The lead covers Auvelity, Symbravo and Sunosi. Added the two late-stage programs. Launch odds 45%: run-rate ~$1.0B against $4B; Auvelity's Alzheimer's agitation label was approved Apr 30 2026."
r["call_reason"] = "Quarterly revenue is $260M with Auvelity's Alzheimer's agitation label approved Apr 30; the solriamfetol Ph3 (1Q27) and the AXS-12 PDUFA add legs."
for t in ("HROW", "SION", "VOR", "OBX", "SLDB", "ALEC", "IAM", "LQDA", "ARVN", "ARWR", "SRZN", "CLDX", "OKUR", "ODTX", "TECX", "CABA", "XBIT", "ACIU", "AXSM"):
    I[t]["inputs_reviewed"] = TODAY
json.dump(D, open(p, "w"), ensure_ascii=False); print("round-4 audit fixes applied: 19 names")
