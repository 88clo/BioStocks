"""Dec 18 2026 wave 2, group o24: full review of AQST BMRN CRDF EOLS HURA KRRO MGTX OKYO QTTB SPRY VKTX.
Each name rebuilt from its Q3 2026 10-Q / 8-K Ex.99.1 (6-Ks for OKYO) before comparing with our inputs. Idempotent.
Run scripts/odds_framework.py and scripts/build_pipeline_programs.py after applying (pos is also set here from the same
compute(), so the file is consistent on its own).

Main fixes
- AQST: CRL also required a PK study (not only packaging); cash +$10M Eton upfront (Oct); debt adds $28.9M royalty
  obligations (Anaphylm royalty rights from the 13.5% notes); Libervant (Eton, mid-teens royalty, PDUFA Mar 23 2027)
  valued; odds recorded, pos 0.59 -> 0.80 (override: the allergy Filed base of 100% is a tiny sample).
- BMRN: call reason had VOXZOGO +31% Y/Y (that was total revenue; VOXZOGO +12%); Yuviwel 20% US royalty to BioMarin
  noted; BMN 820 (FSGS, Ph3, US rights) valued; pos_comm_why written.
- CRDF: three duplicate Ph3-start rows -> one; Nerviano dispute closed (settled Sep 14); odds recorded (0.30 -> ~0.16).
- EOLS: modality Small molecule -> Antibody & protein (botulinum toxin); peak $360M was ~FY26 revenue ($330-337M guide)
  while the company guides $450-500M for 2028 -> $475M; pos_comm 0.75 with reason.
- HURA: moa text was wrong (company: innate immune agonist that makes tumour cells look like bacteria); debt +$6.15M
  Parkview draws after Sep 30 (Oct 9 - Dec 16 8-Ks); MCCUP row closed (first 3 front-line patients, Oct); odds recorded.
- KRRO: lead peak $900M rested on 30K patients; UCD is ~2K US + 2K EU5 -> $200M; HE (same molecule) and KRRO-111
  (AATD) valued as programs; Novo collaboration terminated (effective Feb 1 2027); FIH row closed (dosed Oct 2026).
- MGTX: LUMEOS Ph3 missed its primary endpoint (J&J, May 2025) - now in the odds; XLRP pool 200K x $80K was wrong for a
  one-time therapy (8K US pool, ~$750K) -> peak $450M; AQUAx2 xerostomia, AAV-GAD (30% of Reogen) and Lilly's AIPL1
  were unvalued -> judged programs (replaces the default AAV-GAD row at 100%).
- OKYO: NEPTUNE started Oct 6 2026, topline by end-2027; odds recorded with override (Ph3 rests on 12 patients).
- QTTB: wk52/off-drug row closed (EADV Sep 30); OLE 2H27 added; call text no longer says LONG on a WATCH call.
- SPRY: pos_comm was unset; peak $469M -> $300M (5% share after two years, 9% in targeted accounts); ARS-2 valued.
- VKTX: modality Small molecule -> Peptide; convertible principal $258.8M (carrying $250.7M); odds recorded.
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
import odds_framework as OF

p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
R = "2026-12-18"

def sec(cik, acc, doc):
    return f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{doc}"

def lead_pos(r):
    c = OF.compute(r.get("stage"), r.get("ta"), r.get("modality"), r.get("drug"), r.get("prevalence"), r.get("odds_ev"),
                   r.get("odds_stage_override"))
    if not c: return
    r["pos_base"] = c["pos_base"]
    if r.get("odds_ev"):
        r["pos_fw"] = c["pos_fw"]; r["pos_chain"] = c["chain"]
        if not r.get("pos_override_why"): r["pos"] = c["pos_fw"]
        assert not c["errors"], (r["ticker"], c["errors"])

def prog_pos(r, q):
    c = OF.compute(q.get("stage"), q.get("ta") or r.get("ta"), q.get("modality") or r.get("modality"), q.get("name"),
                   q.get("prevalence") or r.get("prevalence"), q.get("odds_ev"), q.get("odds_stage_override"))
    assert c and not c["errors"], (r["ticker"], q["name"], c and c["errors"])
    q["pos"] = c["pos_fw"]
    if q.get("odds_ev"): q["pos_fw"] = c["pos_fw"]; q["pos_chain"] = c["chain"]

def set_programs(r, new):
    names = {q["name"] for q in new}
    r["programs"] = [q for q in (r.get("programs") or []) if q.get("name") not in names] + new
    for q in new: prog_pos(r, q)

def row(t, e, s, d, lab, pr=3, k=0, **kw):
    x = {"t": t, "e": e, "s": s, "d": d, "lab": lab, "p": pr, "st": "up"}
    if k: x["k"] = 1
    x.update(kw); return x

def upsert(r, rows):
    cs = r.get("cat_sched") or []
    for x in rows:
        if not any(c.get("e") == x["e"] for c in cs): cs.append(x)
    if any(x.get("k") for x in rows):
        for c in cs:
            if c.get("k") and not any(c.get("e") == x["e"] and x.get("k") for x in rows): c.pop("k", None)
    r["cat_sched"] = cs

def done(r, starts, out, dd, src):
    for c in r.get("cat_sched") or []:
        if c.get("e", "").startswith(starts):
            c.update({"st": "done", "out": out, "dd": dd, "src": src}); c.pop("note", None); c.pop("k", None)

# ---------------------------------------------------------------- AQST
r = IX["AQST"]; Q3 = sec(1398733, "0001398733-26-000073", "q32026-ex991earningsrelease.htm")
Q10 = sec(1398733, "0001398733-26-000074", "aqst-20260930.htm")
r["cash"] = 100.3e6
r["cash_note"] = "$90.3M at 9/30/26 + $10M Eton upfront for Libervant (Oct 2026). RTW pays $75M on Anaphylm approval for a 1-7.5% US revenue share (not counted)"
r["debt"] = 79.7e6
r["debt_note"] = "Oaktree term loan $50.8M + royalty obligations $28.9M (Anaphylm royalty rights); KYNMOBI $62M sale-of-revenue liability is non-recourse, excluded"
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "why": "First-cycle CRL (Jan 30 2026); resubmission needed new human-factors and PK studies", "src": Q3},
    {"f": "cmc_risk", "why": "Device/packaging human-factors deficiency was a CRL item; fixed in a Class 2 resubmission", "src": Q3}]
r["pos_override_why"] = "Allergy Filed base (100%) rests on a handful of NDAs; with the all-area Filed base (91%) the same evidence gives ~79%"
r["pos"] = 0.80
r["call_reason"] = ("Anaphylm's CRL required a new human-factors validation and a PK study; both done, Class 2 resubmission "
                    "accepted, PDUFA Mar 16 2027. Second needle-free epinephrine after neffy (5% share after two years), "
                    "so the peak is modest; RTW funds $75M on approval.")
r["val_note"] = "Anaphylm peak $140M (~4% of 3.4M US epinephrine patients at ~$700 + ex-US); 80% approval odds; Libervant royalty separate."
r["peak_basis"] = "~3.4M US epinephrine-prescribed x ~4% share x ~$700/yr + small ex-US (judged vs neffy's 5%)"
set_programs(r, [
    {"name": "Libervant (diazepam buccal film; Eton US rights)", "kind": "pipeline", "stage": "Filed", "y": 1, "peak": 40e6,
     "ta": "Neuro", "prevalence": 150000,
     "partner": {"terr": 0, "roy_in": 0.15, "milestones": 0, "dev_share": 0, "books_sales": "Eton",
                 "src": Q3, "why": "Oct 2026: $10M upfront (in cash), up to $47.5M regulatory+sales milestones (split not disclosed, not credited), mid-teens royalty; Aquestive supplies"},
     "basis": "Tentative approval; final for 12+ after Valtoco exclusivity ends Jan 10 2027 (PDUFA Mar 23 2027); ~$40M product sales vs Valtoco"}])
upsert(r, [row("3/23/27", "Libervant PDUFA (age 12+, after Valtoco ODE expiry Jan 10 2027; Eton US rights)", "2027-03-23", "2027-03-23", "Mar 23 '27", 3, src=Q3),
           row("Q1 2027", "Anaphylm EU MAA filing (Health Canada NDS Q4 2026)", "2027-01-01", "2027-03-31", "1Q27", 1, src=Q3)])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- BMRN
r = IX["BMRN"]; Q3 = sec(1048477, "0001048477-26-000021", "earningsrelease-2nov26ex991.htm")
r["call_reason"] = ("Q3 revenue $1.025B (+32% with Amicus); VOXZOGO +12% Y/Y faces Ascendis' Yuviwel, though BioMarin "
                    "collects a 20% US royalty on it to May 2030. HCH PDUFA May 30 2027; FY26 guide $3.80-3.90B; "
                    "$4.2B of debt from the Amicus deal.")
r["pos_comm_why"] = "Q3 run-rate ~$4.1B vs $5B peak; needs HCH launch, Galafold/Pombiliti growth to offset Kuvan/Aldurazyme erosion"
r["val_note"] = ("The lead covers VOXZOGO (incl. HCH), the Amicus products and the enzyme portfolio at a $5B peak; launch "
                 "odds 70% on a ~$4.1B run-rate. BMN 820 (FSGS) valued separately.")
r["peak_basis"] = "Franchise: Q3 run-rate ~$4.1B + VOXZOGO HCH (PDUFA May 2027) + Galafold/Pombiliti growth"
set_programs(r, [
    {"name": "BMN 820 (DMX-200, CCR2 inhibitor) FSGS - US rights", "kind": "pipeline", "stage": "Phase 3", "y": 3, "peak": 400e6,
     "ta": "Kidney", "modality": "Small molecule", "prevalence": 40000,
     "basis": "ACTION 3 fully enrolled, pivotal data 2028; ~40K US FSGS x ~10% x ~$100K (judged); Dimerix terms unverified"}])
done(r, "Amicus integration", "Q3: Galafold $152M, Pombiliti+Opfolda $49M; synergies ~$280M GAAP by 2028", "2026-11-02", Q3)
upsert(r, [row("YE26", "BMN 351 (DMD) program update", "2026-12-01", "2026-12-31", "Dec '26", 1, src=Q3),
           row("5/30/27", "VOXZOGO hypochondroplasia sNDA PDUFA (EMA validated)", "2027-05-30", "2027-05-30", "May 30 '27", 4, src=Q3)])
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- CRDF
r = IX["CRDF"]; Q3 = sec(1213037, "0001193125-26-458500", "crdf-ex99_1.htm")
r["cat_sched"] = [c for c in r["cat_sched"] if not c.get("e", "").startswith(("Onvansertib Ph3 start", "Ph3 initiation planned"))]
done(r, "Licensor Nerviano", "Settled Sep 14 2026; license amended (new Ph3 milestones/royalty terms)", "2026-09-14", Q3)
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 2.0, "why": "CRDF-004 randomized: ORR 72% vs 42% (30mg+FOLFIRI/bev); PFS not reached vs ~11 mo", "src": Q3},
    {"f": "financing_risk", "lr": 0.8, "why": "$33.8M cash to Q3 2027; Ph3 start depends on new money; Nasdaq bid-price notice Nov 25", "src": Q3}]
r["call_reason"] = ("CRDF-004 is randomized but small: ORR 72% vs 42% and PFS not reached vs ~11 months on control. The Ph3 "
                    "(Q1 2027) needs financing that $33.8M of cash cannot cover, and the stock is below $1.")
r["val_note"] = "Peak $450M in 1L RAS-mutant mCRC; odds from the framework (randomized Ph2 x financing risk)."
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- EOLS
r = IX["EOLS"]; Q3 = sec(1570562, "0001628280-26-070150", "q32026eolsex991.htm")
r["modality"] = "Antibody & protein"
r["moa"] = "Botulinum toxin type A neuromodulator (Jeuveau) plus licensed hyaluronic-acid fillers (Evolysse, Estyme) and Profhilo"
r["peak_sales"] = 475e6
r["peak_basis"] = "Company 2028 outlook $450-500M (toxin +11%, HA gels +40%); FY26 guide $330-337M"
r["pos_comm"] = 0.75
r["pos_comm_why"] = "FY26 ~$335M is 70% of the $475M peak; needs 15-19% CAGR to 2028 (13-14% now); 2028 target was cut once"
r["call_reason"] = ("Q3 revenue $78.0M (+13%), fourth positive adjusted-EBITDA quarter; FY26 $330-337M and 2028 $450-500M "
                    "reaffirmed; Evolysse Sculpt approval guided by year-end.")
r["val_note"] = "Peak $475M (2028 outlook midpoint); launch odds 75%."
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- HURA
r = IX["HURA"]; Q3 = sec(1498382, "0001193125-26-459311", "hura-ex99_1.htm")
Q10 = sec(1498382, "0001193125-26-459326", "hura-20260930.htm")
r["moa"] = ("Intratumoral innate immune agonist (Immune Fx) that makes tumour cells look like bacteria to the immune system; "
            "given with pembrolizumab")
r["debt"] = 15.35e6
r["debt_note"] = "Parkview (largest holder) revolver: $9.2M at 9/30 + $6.15M drawn Oct 9-Dec 16 2026 (8-Ks); $50M facility to 2031"
r["cash_note"] = "$1.9M at 9/30; operations funded by monthly Parkview draws (company: runway into 2028 incl. the facility)"
r["odds_ev"] = [
    {"f": "single_arm_only", "lr": 0.6, "why": "Only efficacy: 3 open-label front-line MCC patients with PRs (Oct 2026)", "src": Q3},
    {"f": "class_failure", "lr": 0.6, "why": "Intratumoral innate agonist + checkpoint: tilsotolimod ILLUMINATE-301 Ph3 failed", "src": "https://pubmed.ncbi.nlm.nih.gov/40048691/"},
    {"f": "financing_risk", "lr": 0.8, "why": "$1.9M cash; lives on draws from an affiliate's credit line", "src": Q3}]
done(r, "IFx-2.0 Ph1b/2a MCCUP", "Oct 2026: first 3 front-line deep-seated MCC patients all partial responses, ongoing >6 months", "2026-10-15", Q3)
upsert(r, [row("2H27", "IFx-2.0 Ph3 (adjunct to Keytruda, 1L MCC) topline", "2027-07-01", "2027-12-31", "2H27", 4, src=Q10),
           row("1H27", "TBS-2025 (VISTA) prelim data in r/r NPM1m AML", "2027-01-01", "2027-06-30", "1H27", 2, src=Q3)])
txt = ("IFx-2.0's only front-line data are 3 partial responses; the Ph3 add-on to Keytruda (which alone gives ~56% "
       "responses) reads out 2H27, and the company runs on draws from its largest holder's credit line (cash {cash}).")
r["call_reason"] = txt
r["inputs_reviewed"] = R
TH["theses"]["HURA"]["th_view"] = txt
TH["theses"]["HURA"]["th_cat"] = "Front-line IFx-2.0 + Keytruda data 1H27, Ph3 topline 2H27. We would cover if responses clearly exceed Keytruda's 56%."

# ---------------------------------------------------------------- KRRO
r = IX["KRRO"]; Q3 = sec(1703647, "0001193125-26-448532", "krro-ex99_1.htm")
K8 = sec(1703647, "0001193125-26-448532", "krro-20261103.htm")
r["prevalence"] = 2000
r["peak_sales"] = 200e6
r["peak_basis"] = "UCD ~2K US + ~2K EU5 x ~30% x ~$150K (chronic add-on to scavengers); HE valued separately"
r["moa"] = "GalNAc-conjugated RNA-editing oligonucleotide (OPERA/ADAR) to lower ammonia; developed for UCD and hepatic encephalopathy"
r["odds_ev"] = [
    {"f": "class_failure", "lr": 0.7, "why": "Korro's first OPERA editor KRRO-110 fell short in humans (Nov 2025); others' ADAR editing works", "src": Q3}]
set_programs(r, [
    {"name": "KRRO-121 hepatic encephalopathy", "kind": "pipeline", "stage": "Phase 1", "y": 6, "peak": 800e6, "ta": "Liver",
     "prevalence": 300000, "basis": "Same molecule (HV dosing since Oct 2026), no HE trial yet; judged ~$800M (rifaximin-scale market)"},
    {"name": "KRRO-111 (AATD, SERPINA1 RNA editing)", "kind": "pipeline", "stage": "Preclinical", "y": 7, "peak": 1.0e9,
     "ta": "Lung", "prevalence": 100000, "basis": ">95% editing in mice; regulatory filing 1H27; AATD ~100K US x ~10% x ~$100K, Wave/Beam ahead"}])
done(r, "KRRO-121 (RNA editing) IND", "First ANCHOR SAD cohort (2 mg/kg) dosed in healthy volunteers", "2026-10-05", Q3)
upsert(r, [row("1H27", "KRRO-111 (AATD) regulatory submission", "2027-01-01", "2027-06-30", "1H27", 2, src=Q3)])
r["call_reason"] = ("KRRO-121 is in healthy-volunteer dosing, with UCD patients 1H27 and interim data 2H27; the first editor "
                    "KRRO-110 fell short and Novo ended its collaboration (effective Feb 1 2027). Cash $124.8M runs into 2H28.")
r["val_note"] = "UCD peak $200M (ultra-rare); the larger HE use and KRRO-111 (AATD) are separate early programs."
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- MGTX
r = IX["MGTX"]; Q3 = sec(1735438, "0001104659-26-125910", "mgtx-ex99d1.htm")
Q10 = sec(1735438, "0001104659-26-125914", "mgtx-20260930x10q.htm")
r["drug"] = "Bota-vec (botaretigene sparoparvovec) - AAV-RPGR gene therapy, wholly owned (re-acquired from J&J 2026)"
r["moa"] = "AAV gene therapy delivering functional RPGR to photoreceptors (one-time subretinal)"
r["prevalence"] = 8000
r["net_price"] = 750000
r["peak_sales"] = 450e6
r["peak_basis"] = "One-time: >20K XLRP-RPGR US+EU; ~600 treated/yr x ~$750K at peak (missed primary limits uptake)"
r["cash_note"] = "$184.7M cash + $2.1M restricted at 9/30; Hologen owes $95M more upfront (not counted until received)"
r["debt_note"] = "Oberland royalty notes $125M principal (carrying $121.9M)"
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "why": "LUMEOS Ph3 (n=95) missed its primary visual-navigation endpoint (J&J, May 2025)",
     "src": "https://www.fiercebiotech.com/biotech/jj-gene-therapy-fails-improve-visual-navigation-late-stage-rare-eye-disease-trial"}]
set_programs(r, [
    {"name": "AAV2-hAQP1 radiation-induced xerostomia (pivotal Phase 2 AQUAx2)", "kind": "pipeline", "stage": "Pivotal Phase 2",
     "y": 2, "peak": 600e6, "ta": "Other", "prevalence": 100000,
     "odds_ev": [{"f": "single_arm_only", "why": "Supportive data are the open-label Ph1 AQUAx (n=24); AQUAx2 is the first RCT", "src": Q3}],
     "basis": "Randomized AQUAx2 12-mo readout mid-2027, BTD; one-time, ~6K/yr x ~$100K (judged)"},
    {"name": "AAV-GAD Low Dose (Parkinson's; Reogen JV, MeiraGTx 30%)", "kind": "pipeline", "stage": "Phase 2", "y": 5,
     "peak": 1.5e9, "ta": "Neuro", "prevalence": 1000000,
     "odds_ev": [{"f": "rct_replicated", "lr": 2.0, "why": "Two sham-surgery-controlled studies positive (Ph2 n=45, Ph1/2 n=14); RMAT", "src": Q3}],
     "partner": {"terr": 1, "split": 0.3, "dev_share": 0, "books_sales": "Reogen (Hologen 70%)", "src": Q10,
                 "why": "MeiraGTx holds 30% of Reogen after Hologen's remaining $95M; Hologen funds up to $230M of development"},
     "basis": "Ph3 start Q1 2027; ~1M US PD x small share of surgical candidates, one-time ~$150K (judged)"},
    {"name": "AAV-AIPL1 LCA4 (Lilly)", "kind": "pipeline", "stage": "Phase 1/2", "y": 3, "peak": 60e6, "ta": "Eye", "prevalence": 500,
     "partner": {"terr": 0, "roy_in": 0.1, "milestones": 135e6, "dev_share": 0, "books_sales": "Lilly", "src": Q3,
                 "why": "$75M upfront received; $135M near-term development/regulatory consideration; tiered royalties (~10% assumed)"},
     "basis": "Ultra-rare LCA4; value is mostly Lilly milestones"}])
upsert(r, [row("mid-2027", "AQUAx2 pivotal 12-month data (AAV2-hAQP1, xerostomia)", "2027-04-01", "2027-09-30", "mid-27", 4, src=Q3),
           row("1Q27", "AAV-GAD Ph3 start (Reogen)", "2027-01-01", "2027-03-31", "1Q27", 2, src=Q3)])
r["call_reason"] = ("Bota-vec filings (EMA Dec 2026, FDA Q1 2027) rest on a Ph3 that missed its primary endpoint; the "
                    "randomized AQUAx2 xerostomia readout (mid-2027) and Lilly/Hologen deals carry real value; cash into 2H28.")
r["val_note"] = "Bota-vec $450M one-time peak at framework odds; xerostomia, AAV-GAD (30%) and AIPL1 valued as programs."
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- OKYO
r = IX["OKYO"]; K7 = sec(1849296, "0001493152-26-032407", "ex99-1.htm"); K12 = sec(1849296, "0001493152-26-056952", "ex99-1.htm")
r["odds_ev"] = [
    {"f": "regulator_agreed", "lr": 1.2, "why": "FDA Type D: single 111-patient Ph3 could support approval (Jul 2026)", "src": K7},
    {"f": "high_placebo", "why": "Ocular pain VAS endpoint; placebo response is large in pain trials", "src": K12}]
r["pos_override_why"] = "The Ph3 rests on a 12-patient Ph2 (6 v 6); the Ph3 base rate assumes an adequately sized Ph2"
r["pos"] = 0.30
done(r, "OK-101 (urcosimod) NEPTUNE pivotal initiation", "First patients enrolled Oct 6 2026; BTD not announced", "2026-10-06", K12)
r["cat_sched"] = [c for c in r["cat_sched"] if not c.get("e", "").startswith("NEPTUNE Ph3 enrollment ongoing")]
upsert(r, [row("YE27", "NEPTUNE Ph3 topline (urcosimod, NCP; full enrollment mid-2027)", "2027-10-01", "2027-12-31", "4Q27", 4, k=1, src=K12)])
r["catalyst"] = "NEPTUNE Ph3 topline by end-2027 (full enrollment mid-2027)"
r["cash_note"] = "$20.6M at 3/31/26 (FY-end); no later balance sheet filed - unverified, likely lower"
r["call_reason"] = ("Urcosimod has no approved NCP competitor, but the Ph3 (111 patients, topline end-2027) rests on a "
                    "12-patient Ph2; $20.6M of March cash makes a raise likely.")
r["val_note"] = "30% odds (override): framework base is for a normal Ph2 package; peak $225M."
r["peak_basis"] = "~250K US NCP (judged) x ~6% x ~$15K/yr topical"
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- QTTB
r = IX["QTTB"]; Q3 = sec(1661998, "0001193125-26-446183", "qttb-ex99_1.htm")
r["odds_ev"] = [{"f": "single_arm_only", "why": "Part B open-label, n=33: SALT-20 30% ITT / 40% mITT at wk36", "src": Q3}]
done(r, "Bempikibart SIGNAL-AA wk52", "EADV Sep 2026: 16-wk off-drug responses maintained/deepened", "2026-09-30", Q3)
upsert(r, [row("2H27", "SIGNAL-AA Part B open-label extension data", "2027-07-01", "2027-12-31", "2H27", 2, src=Q3)])
txt = ("Bempikibart's open-label Part B (n=33) gave SALT-20 in 30-40% with durability off drug; JAKs set the bar, so "
       "the FDA discussion (Q4) and a registration program from 1H27 decide it. Cash {cash} funds Ph3 topline.")
r["call_reason"] = txt
r["val_note"] = "Peak $700M (~3% of severe AA at $40K, behind oral JAKs); odds from the framework."
r["inputs_reviewed"] = R
TH["theses"]["QTTB"]["th_view"] = txt

# ---------------------------------------------------------------- SPRY
r = IX["SPRY"]; Q3 = sec(1671858, "0001193125-26-449748", "spry-ex99_1.htm")
r["peak_sales"] = 300e6
r["peak_basis"] = "US ~3.4M epinephrine pts x ~11% (5% now, 9% in targeted accounts) x ~$710 + ALK ex-US royalties"
r["pos_comm"] = 0.6
r["pos_comm_why"] = "Q3 run-rate ~$134M vs $300M peak; share 4%->5% in a year; access, not demand, is the constraint"
r["debt_note"] = "Term loans $121.8M + financing liability $75.2M (royalty financing) at 9/30/26"
set_programs(r, [
    {"name": "ARS-2 (needle-free epinephrine) CSU breakthrough flares", "kind": "pipeline", "stage": "Phase 2", "y": 4,
     "peak": 150e6, "ta": "Immuno skin", "prevalence": 1700000,
     "basis": "Ph2b interim Q1 2027; ~1.7M US CSU x ~5% x ~$1.5K/yr on-demand (judged)"}])
done(r, "neffy commercial reset", "Q3: account-based targeting; SG&A -42% vs 1H26 quarterly average", "2026-11-05", Q3)
r["call_reason"] = ("neffy sold $33.4M in Q3 (+7% Y/Y) at 5% share; the reset cut SG&A 42% toward breakeven by YE2027, "
                    "but $197M of debt-like obligations and slow access cap the upside. ARS-2 (CSU) interim Q1 2027.")
r["val_note"] = "Peak $300M (was $469M, ~19% share); launch odds 60%."
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- VKTX
r = IX["VKTX"]; Q3 = sec(1607678, "0001193125-26-436145", "vktx-ex99_1.htm")
Q10 = sec(1607678, "0001193125-26-436432", "vktx-20260930.htm")
r["modality"] = "Peptide"
r["debt"] = 258.8e6
r["debt_note"] = "2.00% convertible notes due 2032, $258.8M principal, conversion ~$50.75 (Sep 2026)"
r["peak_basis"] = "~300K US+EU pts (~1.5% of ~20M treated) x ~$4K net (2030s incretin prices); SC + oral"
r["odds_ev"] = [
    {"f": "rct_replicated", "why": "Placebo-controlled Ph2s positive for SC (VENTURE, -14.7% at 13 wk) and oral (up to -12.2%)", "src": Q3},
    {"f": "mechanism_validated", "lr": 2.0, "why": "GLP-1/GIP dual agonism approved (tirzepatide); weight-loss endpoint is objective", "src": Q3}]
upsert(r, [row("1Q27", "VK3019 (amylin/calcitonin) 28-day MAD start", "2027-01-01", "2027-03-31", "1Q27", 1, src=Q3)])
r["call_reason"] = ("VK2735 will very likely work (tirzepatide-class, Ph2 SC and oral both positive), but as a 4th-5th "
                    "incretin with VANQUISH data in 2027 its peak is ~$1.2B against a ~$5B market cap.")
r["val_note"] = "A late incretin: peak $1.2B (~300K patients at ~$4K); approval odds high, commercial share is the question."
r["inputs_reviewed"] = R

for t in "AQST CRDF HURA KRRO MGTX OKYO QTTB VKTX".split(): lead_pos(IX[t])
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-o24:", {t: IX[t].get("pos") for t in "AQST CRDF HURA KRRO MGTX OKYO QTTB VKTX".split()})
