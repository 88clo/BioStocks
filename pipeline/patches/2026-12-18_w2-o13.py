"""Dec 18 2026 wave 2, group o13: full review of 12 Watch/Avoid names
(AGEN AURA CING DRUG GHRS IPHA LXRX NKTR PLYX SCTX TSHA XNCR).
Each name was rebuilt from its Q3 2026 release / 10-Q / 6-Ks first, then compared with our inputs; only sourced errors are
changed. Odds: evidence recorded as likelihood ratios (data/odds-framework.json); run scripts/odds_framework.py after this.
Programs without recorded evidence get the framework base rate for their stage/area/modality (computed here, not judged).
Idempotent: sets values; replaces programs and catalyst entries by name.
Sources:
  AGEN Q3 release https://www.sec.gov/Archives/edgar/data/1098972/000119312526448637/agen-ex99_1.htm
       10-Q Q3     https://www.sec.gov/Archives/edgar/data/1098972/000119312526449984/agen-20260930.htm
  AURA Q3 release https://www.sec.gov/Archives/edgar/data/1501796/000119312526452620/aura-ex99_1.htm
  CING Q3 release https://www.sec.gov/Archives/edgar/data/1862150/000149315226051841/ex99-1.htm
  DRUG hold 6-K   https://www.sec.gov/Archives/edgar/data/1827401/000206075526000063/ex991-20261102drug.htm
       AES 6-K     https://www.sec.gov/Archives/edgar/data/1827401/000106299326006421/exhibit99-1.htm
  GHRS Q3 6-K     https://www.sec.gov/Archives/edgar/data/1855129/000114036126043544/ef20080548_ex99-3.htm (+ ex99-4 deck)
  IPHA Q3 6-K     https://www.sec.gov/Archives/edgar/data/1598599/000162828026070497/a261105exhibit991.htm
       Sobi deal   https://www.sec.gov/Archives/edgar/data/1598599/000162828026054966/exhibit991.htm
       20-F FY25   https://www.sec.gov/Archives/edgar/data/1598599/000159859926000005/inpha-20251231.htm
       EUR/USD 1.0711 (ECB ref. Dec 17 2026) https://www.poundsterlinglive.com/data/currencies/eur-pairs/EURUSD-exchange-rate/history/2026
  LXRX Q3 release https://www.sec.gov/Archives/edgar/data/1062822/000106282226000124/pressreleaseearningsq311-0.htm
       10-Q Q3     https://www.sec.gov/Archives/edgar/data/1062822/000106282226000128/lxrx-20260930.htm
  NKTR Q3 release https://www.sec.gov/Archives/edgar/data/906709/000121390026118964/ea031199801ex99-1.htm
       10-Q Q3     https://www.sec.gov/Archives/edgar/data/906709/000119312526458868/nktr-20260930.htm
  PLYX 10-Q Q3    https://www.sec.gov/Archives/edgar/data/2075320/000121390026118950/ea0311261-10q_polaryx.htm
  SCTX Q3 release https://www.sec.gov/Archives/edgar/data/1853921/000119312526458486/sctx-ex99_1.htm
  TSHA Q3 release https://www.sec.gov/Archives/edgar/data/1806310/000119312526456974/d497108dex991.htm
  XNCR Q3 release https://www.sec.gov/Archives/edgar/data/1326732/000132673226000062/xncr-20261104xexx991.htm
       10-Q Q3     https://www.sec.gov/Archives/edgar/data/1326732/000132673226000063/xncr-20260930.htm"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
import odds_framework as OF
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
tp = root / "data/theses.json"; TH = json.load(open(tp))
pp = root / "data/partners.json"; PA = json.load(open(pp))
TODAY = "2026-12-18"; EUR = 1.0711

S = {t: u for t, u in [
    ("AGEN", "https://www.sec.gov/Archives/edgar/data/1098972/000119312526448637/agen-ex99_1.htm"),
    ("AGEN10Q", "https://www.sec.gov/Archives/edgar/data/1098972/000119312526449984/agen-20260930.htm"),
    ("AURA", "https://www.sec.gov/Archives/edgar/data/1501796/000119312526452620/aura-ex99_1.htm"),
    ("CING", "https://www.sec.gov/Archives/edgar/data/1862150/000149315226051841/ex99-1.htm"),
    ("DRUGH", "https://www.sec.gov/Archives/edgar/data/1827401/000206075526000063/ex991-20261102drug.htm"),
    ("DRUGA", "https://www.sec.gov/Archives/edgar/data/1827401/000106299326006421/exhibit99-1.htm"),
    ("GHRS", "https://www.sec.gov/Archives/edgar/data/1855129/000114036126043544/ef20080548_ex99-3.htm"),
    ("GHRSD", "https://www.sec.gov/Archives/edgar/data/1855129/000114036126043544/ef20080548_ex99-4.htm"),
    ("IPHA", "https://www.sec.gov/Archives/edgar/data/1598599/000162828026070497/a261105exhibit991.htm"),
    ("IPHAS", "https://www.sec.gov/Archives/edgar/data/1598599/000162828026054966/exhibit991.htm"),
    ("IPHA20F", "https://www.sec.gov/Archives/edgar/data/1598599/000159859926000005/inpha-20251231.htm"),
    ("LXRX", "https://www.sec.gov/Archives/edgar/data/1062822/000106282226000124/pressreleaseearningsq311-0.htm"),
    ("LXRX10Q", "https://www.sec.gov/Archives/edgar/data/1062822/000106282226000128/lxrx-20260930.htm"),
    ("NKTR", "https://www.sec.gov/Archives/edgar/data/906709/000121390026118964/ea031199801ex99-1.htm"),
    ("NKTR10Q", "https://www.sec.gov/Archives/edgar/data/906709/000119312526458868/nktr-20260930.htm"),
    ("PLYX", "https://www.sec.gov/Archives/edgar/data/2075320/000121390026118950/ea0311261-10q_polaryx.htm"),
    ("SCTX", "https://www.sec.gov/Archives/edgar/data/1853921/000119312526458486/sctx-ex99_1.htm"),
    ("TSHA", "https://www.sec.gov/Archives/edgar/data/1806310/000119312526456974/d497108dex991.htm"),
    ("XNCR", "https://www.sec.gov/Archives/edgar/data/1326732/000132673226000062/xncr-20261104xexx991.htm"),
    ("XNCR10Q", "https://www.sec.gov/Archives/edgar/data/1326732/000132673226000063/xncr-20260930.htm")]}

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def ev(t, items, **kw):
    IX[t]["odds_ev"] = items; IX[t].pop("pos_override_why", None); IX[t].update(kw)

def prog(t, name, **kw):
    r = IX[t]; P = [q for q in (r.get("programs") or []) if not str(q.get("name", "")).startswith(name)]
    q = dict(name=name + kw.pop("tail", ""), **kw)
    if q.get("kind") == "pipeline" and q.get("stage"):   # framework odds now (scripts/odds_framework.py recomputes the same)
        c = OF.compute(q["stage"], q.get("ta") or r.get("ta"), q.get("modality") or r.get("modality"), q["name"],
                       q.get("prevalence") or r.get("prevalence"), q.get("odds_ev") or [], q.get("odds_stage_override"))
        if c:
            q["pos"] = c["pos_fw"] if q.get("odds_ev") else c["pos_base"]
            if not q.get("odds_ev"): q["pos_note"] = "base rate (no recorded evidence): " + c["chain"]
    P.append(q); r["programs"] = P

def drop_prog(t, prefix):
    IX[t]["programs"] = [q for q in (IX[t].get("programs") or []) if not str(q.get("name", "")).startswith(prefix)]

def cat(tk, match, **kw):
    for e in IX[tk].get("cat_sched") or []:
        if match in str(e.get("e", "")): e.update(kw)

def drop_cat(t, match):
    IX[t]["cat_sched"] = [e for e in (IX[t].get("cat_sched") or []) if match not in str(e.get("e", ""))]

def add_cat(t, e):
    S_ = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S_): S_.append(e)

def thesis(t, **kw):
    TH["theses"].setdefault(t, {}).update(kw)

# ---------------------------------------------------------------- AGEN
# Debt was the $238.9M royalty-sale liability alone; the real notes ($30.2M principal) were missing. The liability has two
# parts (10-Q Note H; split from 9M non-cash interest at the stated effective rates: HCR $26.0M at 24.3% -> ~$143M,
# Ligand $15.5M at 21.0% -> ~$98M). HCR bought 100% of the GSK QS-21 royalties: it is repaid only from those royalties,
# which we do not value, so counting it as debt double-penalizes. Ligand's claim (2.625% synthetic royalty on BOT/BAL +
# shares of partner milestones/royalties) falls on the asset we value, so it stays as debt. 30.2 + ~98 = ~$128M.
# Odds: class_failure softened to 0.7 (metastatic MSS CRC failures are a different setting from neoadjuvant EFS);
# financing_risk added (upfront funds only into Q3 2027; the 850-patient ROBBIN needs the milestone warrants).
setv("AGEN", debt=128e6,
     debt_note="Q3 10-Q: notes $30.2M principal + Ligand royalty-sale liability ~$98M (BOT/BAL 2.625% synthetic royalty). The ~$141M HCR liability is excluded: repaid only from GSK QS-21 royalties sold to HCR, which we do not value.",
     cash_note="$86.9M at 9/30 excl. $7.6M Zydus escrow and ~$11.8M access-program receivables; Series A ($4.02) and B ($5.03) warrants worth up to ~$255M if exercised at ROBBIN milestones (dilutive).",
     call_reason="ROBBIN Ph3 (neoadjuvant MSS colon, ~850 pts, EFS) starts Q1 2027; two independent Ph2s showed ~30% pCR with no recurrences yet, but upfront cash lasts only into Q3 2027.",
     val_note="Odds from the framework: Ph3 base, single-arm evidence only, CTLA-4/PD-1 failures in metastatic MSS CRC (different setting) and warrant-dependent funding.")
ev("AGEN", [
    {"f": "single_arm_only", "why": "All BOT+BAL efficacy is single-arm (NEST ~32% pCR, UNICORN 29% pCR; Ph1b n=123)", "src": S["AGEN"]},
    {"f": "class_failure", "lr": 0.7, "why": "CTLA-4+PD-1 combos mostly failed RCTs in metastatic MSS CRC; neoadjuvant EFS setting differs", "src": "https://www.cancernetwork.com/view/agenus-discontinues-phase-3-battman-trial-metastatic-mss-colorectal-cancer"},
    {"f": "financing_risk", "why": "$85M upfront funds operations only into Q3 2027; ROBBIN needs ~$255M milestone warrants", "src": S["AGEN"]}])
cat("AGEN", "BOT/BAL neoadjuvant MSS-colon data updates", st="done", dd="2026-11-05",
    out="NEST (Clin Cancer Res) and UNICORN (Nat Med, Nov 2) published: ~30% pCR, no recurrences at 19-32 mo", src=S["AGEN"])
add_cat("AGEN", {"t": "2Q27", "e": "ROBBIN 60 patients enrolled (Series A warrant milestone, up to ~$85M)", "s": "2027-04-01", "d": "2027-06-30", "lab": "2Q27", "p": 2, "st": "up", "src": S["AGEN"]})

# ---------------------------------------------------------------- AURA
# Inputs match Q3 (cash $297.2M, no debt, CoMpass n=108 under SPA, topline 2H27). The NMIBC program was dropped in the
# Q3 2026 restructuring to a focused ocular-oncology strategy (Q3 release mentions only choroidal mets and ocular surface),
# so the "NMIBC data 2027" catalyst and NMIBC optionality in the peak basis are removed. Peak $0.3B kept (pool: ~2.5K US
# + ~3K EU5 a year, ~40% share x ~$120K = ~$0.26-0.3B).
setv("AURA", peak_basis="bel-sar, early choroidal melanoma: ~2,500 treated a year US+EU5 x ~$120K = $0.3B")
drop_cat("AURA", "NMIBC (bladder) data")
cat("AURA", "choroidal mets/ocular surface update", e="Choroidal metastases / ocular-surface programs: disease burden, trial design and timelines (Q1 2027)", src=S["AURA"])
ev("AURA", [
    {"f": "regulator_agreed", "why": "CoMpass Ph3 run under an FDA Special Protocol Assessment", "src": S["AURA"]},
    {"f": "single_arm_only", "why": "Prior efficacy (80% tumor control, 90% vision preserved) is from an open-label Ph2", "src": S["AURA"]},
    {"f": "novel_modality", "lr": 0.85, "why": "First virus-like drug conjugate; new CDMO set up in Q3 2026 must show comparability", "src": S["AURA"]}])

# ---------------------------------------------------------------- CING
# Debt: $3.37M current notes payable on the 9/30 balance sheet (SEC XBRL NotesPayableCurrent) were missing.
# Odds: Filed (post-CRL) base with the CMC risk of a tablet-in-tablet process that already drew a CRL, and thin cash.
# Text: "Long:" contradicted a Watch call.
setv("CING", debt=3.37e6, debt_note="Q3 2026 10-Q balance sheet: $3.4M current notes payable (SEC XBRL NotesPayableCurrent).",
     call_reason="CTx-1301 met its Ph3 endpoints and the Jun 2026 CRL cited CMC only; resubmission Dec 2026-Jan 2027, cash into mid-2027.")
ev("CING", [
    {"f": "cmc_risk", "lr": 0.6, "why": "Jun 2026 CRL on tablet-in-tablet CMC; fixes not yet reviewed (Class 1/2 resubmission)", "src": S["CING"]},
    {"f": "financing_risk", "why": "$23.2M cash funds operations only into mid-2027, through a launch", "src": S["CING"]}])
thesis("CING", th_view="CTx-1301 met its Ph3 endpoints and its CRL was manufacturing only, against a {cap} cap.")

# ---------------------------------------------------------------- DRUG
# Modality was "Antibody & protein": BMB-101 is an oral small molecule (5-HT2C agonist). Stage was "Phase 2/3": the only
# efficacy trial is the open-label Ph2 BREAKTHROUGH (n=24); the next (randomized Ph2 in DEE) is on partial hold.
setv("DRUG", modality="Small molecule", stage="Phase 2",
     stage_full="Phase 2 BREAKTHROUGH (open-label, n=24) complete; OLE ongoing. FDA partial clinical hold (Nov 2 2026) on the planned US randomized Ph2 in DEE (mouse toxicity, juvenile tox/PK); full hold letter not yet disclosed.",
     peak_basis="BMB-101 in refractory DEE + absence: ~6K treated x $75K = $0.45B (Fintepla-like niche)",
     call_reason="BMB-101 met both open-label Ph2 endpoints (absence -73% on blinded EEG, DEE motor -63%) with durable OLE data, but the US DEE Ph2 is on partial hold.")
ev("DRUG", [
    {"f": "single_arm_only", "why": "BREAKTHROUGH was open-label (n=24); no controlled data yet", "src": S["DRUGA"]},
    {"f": "mechanism_validated", "why": "Serotonergic seizure control validated: fenfluramine approved in Dravet/LGS", "src": S["DRUGA"]},
    {"f": "safety_signal", "lr": 0.85, "why": "FDA partial hold: mouse toxicity and missing juvenile tox before pediatric dosing", "src": S["DRUGH"]}])
add_cat("DRUG", {"t": "Dec 2026", "e": "BREAKTHROUGH OLE data at AES 2026", "s": "2026-12-04", "d": "2026-12-08", "lab": "Dec '26", "p": 3, "st": "done", "dd": "2026-12-07",
                 "out": "DEE motor seizures -72% at OLE month 8 (n=5); absence diary -86-99%; well tolerated", "src": S["DRUGA"]})

# ---------------------------------------------------------------- GHRS
# Inputs match (cash $350.6M, no debt). Ph3 has not started (EoP2 Q1 2027) - kept at Ph3 base as for AGEN, since a
# positive Ph2b is in hand and the pivotal is funded. The PPD program (pivotal start 2H27; ~500K US PPD a year,
# Zurzuvae at a ~$340M run-rate) was not valued. Duplicate "Ph3 start" catalyst removed.
ev("GHRS", [
    {"f": "rct_ph2_positive", "lr": 1.5, "why": "Ph2b MADRS -15.5 vs placebo at Day 8 (p<0.001); psychedelic unblinding may inflate it", "src": S["GHRS"]},
    {"f": "cmc_risk", "lr": 0.85, "why": "Pivotal uses a new aerosol device and one fixed dose; the old device drew a 2024-25 FDA hold", "src": S["GHRSD"]}],
    val_note="Odds from the framework: Ph3 base (pivotal starts after the Q1 2027 EoP2), a strong but unblinding-prone Ph2b, and a new delivery device.")
setv("GHRS", stage_full="Ph2b complete (JAMA Psychiatry 2026); positive initial FDA feedback, EoP2 Q1 2027, TRD pivotal shortly after; PPD pivotal 2H 2027.")
IX["GHRS"]["cat_sched"] = [e for e in IX["GHRS"]["cat_sched"] if not str(e.get("e", "")).startswith("GH001 (inhaled 5-MeO-DMT) Ph3 start (treatment-resistant depression) — slipped")]
add_cat("GHRS", {"t": "2H27", "e": "GH001 postpartum depression pivotal program start", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": S["GHRS"]})
prog("GHRS", "GH001 in postpartum depression", kind="pipeline", stage="Phase 2", y=4, peak=3.0e8, ta="Psych",
     basis="~15K courses/yr x ~$20K (Zurzuvae ~$340M run-rate, 14-day oral course)",
     odds_ev=[{"f": "single_arm_only", "why": "Ph2a GH001-PPD-203 was single-arm, open-label (MADRS -35 at Day 8)", "src": S["GHRSD"]}])

# ---------------------------------------------------------------- IPHA
# Cash was $10.9M: Q3 cash and financial assets were EUR96.8M (incl. the $75M Sobi upfront and a EUR30M placement), i.e.
# ~$104M; financial liabilities EUR16.2M plus the AstraZeneca monalizumab co-funding liability (EUR38.2M at YE2025, the
# latest disclosed; repaid to AZ) -> ~$58M debt. Lacutamab is licensed to Sobi (tiered double-digit royalties; $40M
# near-term Sezary milestones): partner terms were missing. PACIFIC-9 moved to 1H 2027 (AZ, Oct 27). Monalizumab
# (low-double-digit to mid-teen royalties, 30% Ph3 co-funding) was not valued.
setv("IPHA", cash=round(96.8e6 * EUR), debt=round((16.2e6 + 38.2e6) * EUR),
     cash_note="EUR96.8M at 9/30/26 (incl. $75M Sobi upfront, EUR30M Aug placement) at EUR/USD 1.0711; runway to end Q1 2028.",
     debt_note="EUR16.2M financial liabilities (Q3) + EUR38.2M AstraZeneca monalizumab co-funding liability (YE2025, latest disclosed), at 1.0711.",
     stage_full="Ph2 TELLOMAK data in hand (BTD in Sezary); Sobi-partnered Ph3 TELLOMAK-3 first patient Q1 2027; FDA accelerated-approval filing in Sezary 2H 2027 once TELLOMAK-3 is underway.",
     call_reason="Lacutamab is licensed to Sobi ($75M upfront, double-digit royalties) with an accelerated-approval filing in Sezary planned 2H 2027; AstraZeneca's PACIFIC-9 (monalizumab) reads out 1H 2027.",
     val_note="Peak $150M: lacutamab in Sezary/CTCL (ORR 43%, mDOR ~26 mo) is an orphan product similar to mogamulizumab; Innate receives royalties, not sales.",
     odds_stage_override="p3")
ev("IPHA", [
    {"f": "pivotal_positive", "lr": 3, "why": "TELLOMAK Sezary ORR 43%, mDOR ~26 mo: the dataset for the 2H27 accelerated-approval filing", "src": S["IPHA"]},
    {"f": "single_arm_only", "why": "TELLOMAK is single-arm; ORR similar to mogamulizumab's 37%", "src": S["IPHA"]},
    {"f": "regulator_agreed", "why": "FDA Breakthrough designation; AA filing planned on Ph2 data with confirmatory Ph3 underway", "src": S["IPHAS"]}])
PA["IPHA"] = {"program": "Lacutamab (Sobi)", "books_sales": "Sobi", "terr": 0, "roy_in": 0.15, "dev_share": 1, "milestones": 40000000,
              "src": "Innate/Sobi release Aug 10 2026 (6-K); Q3 2026 release", "date": "2026-11-05",
              "why": "Sobi holds global commercial rights; tiered double-digit royalties (~15% midpoint); Innate runs TELLOMAK-3; $40M near-term Sezary development milestones credited, the $465M option/regulatory/commercial pool not (split undisclosed)."}
cat("IPHA", "PACIFIC-9 (AstraZeneca-partnered Ph3", s="2027-01-01", d="2027-06-30", lab="1H27", t="1H27",
    note="AstraZeneca moved the event-driven readout to 1H 2027 (Oct 27 2026)", src=S["IPHA"])
add_cat("IPHA", {"t": "2H27", "e": "FDA accelerated-approval filing for lacutamab in Sezary syndrome", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": S["IPHA"]})
prog("IPHA", "Monalizumab (AstraZeneca, PACIFIC-9 stage III NSCLC)", kind="pipeline", stage="Phase 3", y=2, peak=1.5e9, ta="Cancer lung",
     basis="Add-on to durvalumab consolidation in unresectable stage III NSCLC; product peak ~$1.5B judged",
     partner={"terr": 0, "roy_in": 0.13, "dev_share": 0.3, "milestones": 0, "books_sales": "AstraZeneca", "src": S["IPHA20F"],
              "why": "AZ books sales; low-double-digit to mid-teen royalties (~13%) ex-Europe (Europe 50% profit share option); Innate co-funds 30% of Ph3"},
     odds_ev=[{"f": "prior_failure_same_drug", "lr": 0.6, "why": "INTERLINK-1 (mona + cetuximab, head & neck) stopped for futility in 2022", "src": S["IPHA20F"]}])
thesis("IPHA", th_view="Lacutamab roughly matches mogamulizumab in Sezary syndrome (ORR 43% vs 37%) and is now Sobi's to sell; Innate holds ~{cash} of cash and royalties.",
       th_cat="AstraZeneca's PACIFIC-9 readout (monalizumab, 1H 2027) and the lacutamab accelerated-approval filing (2H 2027).")

# ---------------------------------------------------------------- LXRX
# The lead mixed INPEFA HF (sold $1.2M in Q3), HCM (SONATA Ph3 topline Q1 2027) and T1D (ZYNQUISTA resubmission Q1 2027
# after CRLs in 2019 and Dec 2024) into one $600M peak at one launch odds. Split into the marketed HF product and two
# programs with their own odds. LX9851 (Novo; tiered single-digit to low-double-digit royalties; $455M regulatory/launch
# milestones left) and pilavapadin (Ph3-ready DPNP, unfunded) were not valued. LX9851 is an ACSL5 inhibitor, not ACC.
setv("LXRX", peak_sales=2.0e7, pos_comm=0.5,
     peak_basis="INPEFA (HF) only: $1.2M Q3 sales, +20% y/y, little promotion; ~$20M peak. HCM/T1D valued as programs",
     pos_comm_why="INPEFA HF sold $1.2M in Q3 2026 (vs $1.0M a year ago); a $20M peak needs steady growth without a sales force",
     indication="Heart failure (INPEFA, commercial); HCM (SONATA Ph3) and T1D (ZYNQUISTA) as programs; LX9851 (Novo, obesity); pilavapadin (DPNP)",
     efficacy="INPEFA (sotagliflozin, dual SGLT1/2) commercial in HF (SOLOIST-WHF, SCORED). SONATA-HCM Ph3 enrolled 542 (oHCM+nHCM), topline Q1 2027. ZYNQUISTA (T1D) NDA resubmission Q1 2027 on STENO1 DKA safety data after CRLs (2019, Dec 2024). LX9851 (oral ACSL5 inhibitor, obesity) in Ph1 at Novo. Pilavapadin (AAK1, DPNP) Ph3-ready, unpartnered.",
     call_reason="SONATA-HCM Ph3 topline and the ZYNQUISTA resubmission both land in Q1 2027; INPEFA sales are minimal ($1.2M in Q3) and LX9851 sits with Novo.",
     val_note="INPEFA alone is worth little; value rests on SONATA-HCM, ZYNQUISTA and LX9851 royalties, each valued as a program.")
cat("LXRX", "Zynquista NDA resubmission", s="2027-01-01", d="2027-03-31", lab="1Q27", t="1Q27", note="guided Q1 2027 (Q3 release)", src=S["LXRX"])
prog("LXRX", "Sotagliflozin in HCM (SONATA-HCM)", kind="pipeline", stage="Phase 3", y=2, peak=1.5e8, ta="Cardio", pool_key="hcm",
     basis="~600K diagnosed HCM US+EU5 x ~5% x ~$5K net (INPEFA pricing) = ~$150M")
prog("LXRX", "ZYNQUISTA (sotagliflozin) in type 1 diabetes", kind="pipeline", stage="Filed", odds_stage_override="filed", y=1, peak=1.5e8, ta="Metabolic", pool_key="t1d",
     basis="~3.4M T1D US+EU5 x ~1% x ~$5K net = ~$150M",
     odds_ev=[{"f": "prior_failure_same_drug", "lr": 0.4, "why": "CRLs in Mar 2019 and Dec 2024 (DKA risk); FDA hearing notice still open", "src": S["LXRX10Q"]},
              {"f": "regulator_agreed", "why": "FDA agreed STENO1 exposure/safety data can support resubmission", "src": S["LXRX"]}])
prog("LXRX", "LX9851 (Novo Nordisk, oral ACSL5 inhibitor, obesity)", kind="pipeline", stage="Phase 1", y=7, peak=2.0e9, ta="Metabolic", pool_key="obesity",
     basis="Oral non-incretin obesity drug; product peak ~$2B judged if it works",
     partner={"terr": 0, "roy_in": 0.08, "dev_share": 0, "milestones": 455000000, "books_sales": "Novo Nordisk", "src": S["LXRX10Q"],
              "why": "Novo holds worldwide rights; single-digit to low-double-digit royalties (~8%); $455M regulatory/launch milestones left ($475M sales milestones not credited)"})
prog("LXRX", "Pilavapadin (AAK1, diabetic neuropathic pain)", kind="pipeline", stage="Phase 2", y=6, peak=8.0e8, ta="Pain",
     basis="Oral non-opioid DPNP; ~$0.8B judged; Ph3 (two 12-wk trials) not funded, partner sought",
     odds_ev=[{"f": "financing_risk", "lr": 0.7, "why": "FDA cleared Ph3 but Lexicon is not funding it; seeking a partner", "src": S["LXRX"]}])

# ---------------------------------------------------------------- NKTR
# Debt $54.8M and rev_q $9.4M were both the HCR royalty sale: all 2026 revenue ($30.4M for 9M) is non-cash royalty
# revenue that goes to HCR, and the liability is repaid only from those royalties. Counting the liability without the
# asset (or the revenue as Nektar's) is wrong: both set to 0. Odds: Ph3 autoimmune base with a positive randomized Ph2b
# (Lancet) and a modest effect size. Duplicate AA-start catalyst removed (company: December 2026).
setv("NKTR", debt=0.0, rev_q=0.0,
     debt_note="Only liability is the HCR royalty sale ($54.8M at 9/30), repaid solely from the royalties HCR bought; excluded with the matching non-cash royalty revenue.",
     catalyst="ZENITH AA Ph3 start (December 2026); first ZENITH AD Ph3 topline mid-2028, BLA 2029",
     val_note="Peak $1.5B: AD and alopecia areata are crowded (dupilumab, lebrikizumab, OX40s, JAKs); odds from the framework with a positive but moderate Ph2b.")
ev("NKTR", [
    {"f": "rct_ph2_positive", "why": "REZOLVE-AD Ph2b (n=393) met primary and all key secondaries (Lancet 2026); REZOLVE-AA positive", "src": "https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(26)01143-8/fulltext"},
    {"f": "small_effect", "lr": 0.85, "why": "Ph2b effect sizes moderate vs dupilumab-class biologics", "src": S["NKTR"]}])
drop_cat("NKTR", "Ph3 ZENITH alopecia areata trial start (early 2027)")
cat("NKTR", "Ph3 ZENITH alopecia areata trial start (December 2026)", note="on track for December (Q3 release Nov 12)", src=S["NKTR"])

# ---------------------------------------------------------------- PLYX
# "EU/UK approvals expected Q1 2027" has no basis: PLX-200 has no approval filing anywhere (10-Q). Duplicate SOTERIA
# catalyst removed. Cash $8.4M with going-concern language (10-Q) -> financing risk.
drop_cat("PLYX", "EU/UK approvals expected Q1 2027")
drop_cat("PLYX", "PLX-200 SOTERIA basket trial initiation (Batten)")
setv("PLYX", catalyst="SOTERIA Ph2 basket trial first patient dosed (guided Q4 2026)")
ev("PLYX", [
    {"f": "single_arm_only", "why": "SOTERIA is open-label vs natural history; no patient dosed yet", "src": S["PLYX"]},
    {"f": "financing_risk", "lr": 0.7, "why": "$8.4M cash, $7.6M working capital, going-concern doubt (Q3 10-Q)", "src": S["PLYX"]}])

# ---------------------------------------------------------------- SCTX
# Text was stale ("preclinical, behind Verve"): STX-1150 entered the clinic mid-2026 and is an epigenetic silencer, not a
# DNA editor. The "2027 IND / first-in-human" catalyst is already done.
setv("SCTX", peak_basis="Durable one-time PCSK9 silencing: ~50K treated/yr x ~$100K = $5B (judged; Lilly's VERVE-102 ahead)",
     call_reason="STX-1150 (one-time PCSK9 epigenetic silencer) is in Ph1 with first LDL-C data 1H 2027; NHP LDL-C -50% for two years; cash into 1H 2029.")
drop_cat("SCTX", "2027 STX-1150 IND / first-in-human")
ev("SCTX", [
    {"f": "mechanism_validated", "why": "PCSK9 lowering is proven (evolocumab/inclisiran outcomes; LoF genetics)", "src": S["SCTX"]},
    {"f": "novel_modality", "lr": 0.6, "why": "First-in-human LNP-delivered epigenetic silencer; durability and off-target unknown", "src": S["SCTX"]}])

# ---------------------------------------------------------------- TSHA
# Debt is the $50M Hercules term loan principal (carried at fair value $47.3M). Duplicate interim catalyst removed; CMC
# Type B feedback (Q1 2027) added.
setv("TSHA", debt=50e6, debt_note="$50M term loan principal (carried at fair value on the balance sheet)",
     val_note="Odds from the framework: Ph3 base for a rare-disease gene therapy, single-arm pivotal vs natural history, FDA-aligned design and PPQ.")
drop_cat("TSHA", "TSHA-102 REVEAL Part B pivotal interim (Rett)")
add_cat("TSHA", {"t": "1Q27", "e": "FDA feedback from CMC Type B meeting (TSHA-102 PPQ data)", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 3, "st": "up", "src": S["TSHA"]})
ev("TSHA", [
    {"f": "single_arm_only", "why": "REVEAL pivotal (n=17) is single-arm vs natural history", "src": S["TSHA"]},
    {"f": "regulator_agreed", "why": "FDA-aligned pivotal design and PPQ strategy; Breakthrough designation", "src": S["TSHA"]}])

# ---------------------------------------------------------------- XNCR
# The "$150M/yr royalties, pos 1" program was wrong: US Ultomiris royalties ended with the $105M Alexion settlement, and
# ex-US Ultomiris royalties go to OMERS (up to $35M/yr to 2028, Xencor funds shortfalls; liability $95.1M kept as debt).
# Retained: Monjuvi royalties (reverted after the OMERS cap, $4.0M in Q3). Partnered late-stage XmAb assets were not
# valued: obexelimab (Zenas, BLA accepted, PDUFA May 27 2027), xaluritamig (Amgen, two Ph3s), ASP2138 (Astellas, 1L
# gastric Ph3). The second $52.5M settlement payment (Q3 2027) is contractual cash.
setv("XNCR", cash=555.7e6 + 52.5e6,
     cash_note="$555.7M at 9/30 + $52.5M final Alexion settlement installment due Q3 2027.",
     debt_note="$95.1M liability for the 2023 OMERS Ultomiris/Monjuvi royalty sales; after the Alexion settlement Xencor funds shortfalls to OMERS.",
     call_reason="XmAb819 showed 45.5% confirmed ORR in 11 RCC patients with 72% grade 3+ related side effects; registration work starts only by end-2027. Partnered royalties (obexelimab, xaluritamig, ASP2138) and XmAb942 add value.",
     val_note="Royalty base is Monjuvi only after the Ultomiris settlement; partnered XmAb assets and XmAb942 are valued as programs.")
ev("XNCR", [
    {"f": "safety_signal", "lr": 0.85, "why": "72% grade 3+ related AEs at expansion doses (mostly AST), 5.9% discontinuation", "src": S["XNCR"]}])
drop_prog("XNCR", "royalties (Ultomiris, Monjuvi")
prog("XNCR", "Monjuvi royalties (Incyte)", kind="marketed", royalty=True, peak=1.6e7, rev=1.6e7, pos=0.9, y=0, yrs_left=8,
     note="Reverted to Xencor after the OMERS $29.3M cap (Q2 2026); $4.0M in Q3 2026")
prog("XNCR", "XmAb942 anti-TL1A (ulcerative colitis)", kind="pipeline", stage="Phase 2", y=5, peak=2.0e9, ta="Immuno GI", modality="Antibody & protein", pool_key="uc", prevalence=1000000,
     basis="Extended half-life anti-TL1A in UC; crowded class (Merck, Roche, Sanofi/Teva)",
     odds_ev=[{"f": "mechanism_validated", "why": "TL1A blockade positive in UC Ph2s (tulisokibart, duvakitug); class in Ph3", "src": S["XNCR"]}])
prog("XNCR", "Obexelimab royalties (Zenas/BMS, IgG4-RD)", kind="pipeline", stage="Filed", y=1, peak=1.05e9, ta="Immuno systemic", modality="Antibody & protein",
     basis="Zenas' IgG4-RD peak in our data ($1.05B); BLA accepted, PDUFA May 27 2027",
     partner={"terr": 0, "roy_in": 0.1, "dev_share": 0, "milestones": 0, "books_sales": "Zenas / BMS", "src": S["XNCR"],
              "why": "Mid-single to mid-teen royalties by geography (~10%); $447.5M milestones mostly sales-based (not credited)"})
prog("XNCR", "Xaluritamig royalties (Amgen, mCRPC)", kind="pipeline", stage="Phase 3", y=2, peak=2.0e9, ta="Cancer GU",
     basis="STEAP1xCD3 in mCRPC; two Amgen Ph3s (XALute enrolled); product peak ~$2B judged",
     partner={"terr": 0, "roy_in": 0.075, "dev_share": 0, "milestones": 112500000, "books_sales": "Amgen", "src": S["XNCR"],
              "why": "Mid- to high-single-digit royalties (~7.5%); up to $225M milestones (half credited)"})
prog("XNCR", "ASP2138 royalties (Astellas, 1L CLDN18.2 gastric)", kind="pipeline", stage="Phase 3", y=5, peak=1.5e9, ta="Cancer GI",
     basis="CLDN18.2xCD3 + chemo + pembrolizumab, 1L gastric Ph3 (Aug 2026); product peak ~$1.5B judged",
     partner={"terr": 0, "roy_in": 0.1, "dev_share": 0, "milestones": 103750000, "books_sales": "Astellas", "src": S["XNCR"],
              "why": "High-single to low-double-digit royalties (~10%); up to $207.5M milestones (half credited)"},
     odds_ev=[{"f": "mechanism_validated", "why": "CLDN18.2 validated in 1L gastric (zolbetuximab approved)", "src": S["XNCR"]}])
cat("XNCR", "XmAb412 (TL1AxIL23p19) Ph1 init", st="done", dd="2026-11-04", out="first-in-human study ongoing; healthy-volunteer data 1H27", src=S["XNCR"])
cat("XNCR", "$105M Alexion settlement", out="first $52.5M received Aug 2026; final $52.5M due Q3 2027")
add_cat("XNCR", {"t": "2H27", "e": "XENITH-UC (XmAb942) Ph2b primary endpoint", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": S["XNCR"]})
add_cat("XNCR", {"t": "May 27 '27", "e": "Obexelimab (Zenas, royalty) FDA decision in IgG4-RD", "s": "2027-05-27", "d": "2027-05-27", "lab": "May 27 '27", "p": 3, "st": "up", "src": S["XNCR"]})
thesis("XNCR", th_view="XmAb819 showed 45.5% confirmed ORR in only 11 RCC patients with 72% grade 3+ related side effects, behind Merck's 52.6%, and registration work starts only by end-2027.")

for t in "AGEN AURA CING DRUG GHRS IPHA LXRX NKTR PLYX SCTX TSHA XNCR".split():
    IX[t]["inputs_reviewed"] = TODAY

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
json.dump(PA, open(pp, "w"), ensure_ascii=False, indent=1)
print("w2-o13: 12 names reviewed")
