"""Dec 18 2026 wave 2, full review (o17): AMPH AXSM CMPX EDIT GUTS JAZZ MAZE NTHI PROK SLBT UNCY.
Own view built first from SEC filings (Q3 2026 8-K Ex.99.1, 10-Qs, later 8-Ks/6-Ks), then compared with our inputs; only real,
sourced errors are changed. Odds: evidence recorded in r.odds_ev / p.odds_ev and pos set from scripts/odds_framework.py.
Idempotent: every edit is an assignment or a keyed add/remove.
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
import odds_framework as OF

p = root / "data/data.json"; D = json.load(open(p))
R = {r["ticker"]: r for r in D}
TP = root / "data/theses.json"; TH = json.load(open(TP))

S = {
 "AMPH": "https://www.sec.gov/Archives/edgar/data/1297184/000129718426000051/amph-ex99d1.htm",
 "AXSM": "https://www.sec.gov/Archives/edgar/data/1579428/000119312526442628/axsm-ex99_1.htm",
 "AXSM10Q": "https://www.sec.gov/Archives/edgar/data/1579428/000119312526443752/axsm-20260930.htm",
 "AXS12": "https://www.sec.gov/Archives/edgar/data/1579428/000119312526304039/axsm-ex99_1.htm",
 "CMPX": "https://www.sec.gov/Archives/edgar/data/1738021/000117184326007256/exh_991.htm",
 "CMPX301": "https://www.sec.gov/Archives/edgar/data/1738021/000117184326007621/f8k_111926.htm",
 "EDIT": "https://www.sec.gov/Archives/edgar/data/1650664/000165066426000100/editasmedicinepressrelease.htm",
 "EDIT10Q": "https://www.sec.gov/Archives/edgar/data/1650664/000165066426000103/edit-20260930.htm",
 "EDITCTN": "https://www.sec.gov/Archives/edgar/data/1650664/000165066426000093/editasmedicinepressrelease.htm",
 "GUTS": "https://www.sec.gov/Archives/edgar/data/1572616/000119312526458308/guts-ex99_1.htm",
 "GUTS10Q": "https://www.sec.gov/Archives/edgar/data/1572616/000119312526458318/guts-20260930.htm",
 "GUTSTOP": "https://www.sec.gov/Archives/edgar/data/1572616/000119312526423377/guts-ex99_1.htm",
 "JAZZ": "https://www.sec.gov/Archives/edgar/data/1232524/000123252426000056/a3q26earningsrelease.htm",
 "MAZE": "https://www.sec.gov/Archives/edgar/data/1842295/000119312526453590/maze-ex99_1.htm",
 "INAX": "https://pubmed.ncbi.nlm.nih.gov/36920755/",
 "NTHI10Q": "https://www.sec.gov/Archives/edgar/data/1979414/000182912626012001/neonctechnologies_10q.htm",
 "NTHI1214": "https://www.sec.gov/Archives/edgar/data/1979414/000182912626013618/neonctechnologies_ex99-1.htm",
 "NTHI1116": "https://www.sec.gov/Archives/edgar/data/1979414/000182912626012601/neonctechnologies_ex99-1.htm",
 "NTHI1110": "https://www.sec.gov/Archives/edgar/data/1979414/000182912626012414/neonctechnologies_ex99-1.htm",
 "NTHI1119": "https://www.sec.gov/Archives/edgar/data/1979414/000182912626012800/neonctechnologies_ex99-1.htm",
 "PROK": "https://www.sec.gov/Archives/edgar/data/1850270/000119312526458470/prok-ex99_1.htm",
 "PROK424": "https://www.sec.gov/Archives/edgar/data/1850270/000119312526493789/d175525d424b5.htm",
 "SLBT": "https://www.sec.gov/Archives/edgar/data/2070534/000110465926118805/slbt-ex99d3.htm",
 "SLBTEGM": "https://www.sec.gov/Archives/edgar/data/2070534/000110465926137618/tm2631925d1_6k.htm",
 "UNCY": "https://www.sec.gov/Archives/edgar/data/1766140/000121390026120261/ea031236501ex99-1.htm",
 "UNCYRS": "https://www.sec.gov/Archives/edgar/data/1766140/000121390026104314/ea030696701ex99-1.htm",
}

def cats(t, drop=(), done=None, add=()):
    """drop: event texts to remove; done: {event text: {out, dd, src}}; add: entries keyed by 'e'."""
    C = [c for c in (R[t].get("cat_sched") or []) if c.get("e") not in drop]
    for c in C:
        if done and c.get("e") in done:
            c.update(done[c["e"]]); c["st"] = "done"
            for k in ("note", "chk"): c.pop(k, None)
    have = {c.get("e") for c in C}
    C += [x for x in add if x["e"] not in have]
    R[t]["cat_sched"] = C

def progs(t, add=(), drop=(), edit=None):
    P = [x for x in (R[t].get("programs") or []) if x.get("name") not in drop]
    for x in P:
        if edit and x.get("name") in edit:
            new = edit[x["name"]]
            for k in [k for k in list(x) if k in new.get("_pop", ())]: x.pop(k, None)
            x.update({k: v for k, v in new.items() if k != "_pop"})
    names = {x.get("name") for x in P}
    P += [x for x in add if x["name"] not in names]
    R[t]["programs"] = P

def thesis(t, view):
    if t in TH["theses"]: TH["theses"][t]["th_view"] = view

# ---------------- AMPH: valued as a franchise at run-rate; peak_sales $58.5M was one quarter of BAQSIMI, not a peak
r = R["AMPH"]
r["peak_sales"] = 830e6
r["peak_basis"] = "Whole company at today's run-rate (Q3 $207.6M x4); launches offset generic price erosion"
r["pos_comm"] = 1.0
r["pos_comm_why"] = "Valued as a franchise at today's sales (peak = run-rate): no launch bet; 9M revenue +5% y/y"
r["catalyst"] = "FY26 results and 2027 guidance (Feb-Mar 2027); IMS warning-letter remediation"
cats("AMPH", done={"BAQSIMI trajectory + injectable-generic launches": {"out": "Q3: revenue $207.6M (+8%), BAQSIMI $58.8M (+10%, price -$2.2M)", "dd": "2026-11-05", "src": S["AMPH"]}},
     add=[{"t": "Feb-Mar '27", "e": "FY26 results and 2027 guidance (BAQSIMI net price, IMS warning letter)", "k": 1, "s": "2027-02-15", "d": "2027-03-15", "lab": "1Q27", "p": 3, "st": "up"}])
for c in r["cat_sched"]:
    if c["e"] == "BAQSIMI trajectory + injectable-generic launches": c.pop("k", None)

# ---------------- AXSM: Q3 revenue included an $8.5M one-off Sunosi milestone; programs got odds evidence, Pfizer royalty, solriamfetol
r = R["AXSM"]
r["rev_q"] = 251.2e6
r["rev_note"] = "Q3 2026 $259.7M less $8.5M one-off SUNOSI milestone (Auvelity $207.6M, SUNOSI product+royalty $39.7M, Symbravo $3.9M)"
r["pos_comm_why"] = "Run-rate ~$1.0B vs $4B peak; Auvelity +53% y/y, NBRx +21% q/q with AD agitation; 4x still needed"
roy = {"roy_out": 0.08, "src": S["AXSM10Q"], "why": "Pfizer licence: mid-single to low-double-digit royalties + up to $323M milestones"}
progs("AXSM", edit={
  "AXS-12 reboxetine (narcolepsy)": {"stage": "Filed", "y": 1, "partner": roy, "prevalence": 170000,
     "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "Reboxetine approved ex-US for MDD (large safety base); 3 positive Ph2/Ph3 cataplexy trials", "src": S["AXSM10Q"]}],
     "note": "NDA accepted, PDUFA May 1 2027, no AdCom planned"},
  "AXS-14 esreboxetine (fibromyalgia)": {"stage": "Phase 3", "y": 3, "partner": roy,
     "odds_ev": [{"f": "rct_replicated", "lr": 2.0, "why": "Pfizer positive Ph3 + Ph2 in fibromyalgia; FDA refused to file Jun 2025 -> new FORWARD Ph3", "src": S["AXSM10Q"]}],
     "note": "FORWARD Ph3 enrollment completes 3Q27"}},
  add=[
  {"name": "Solriamfetol ADHD (adult FOCUS Ph3 positive Mar 2025; FOCUS-2/3 peds 2H27)", "kind": "pipeline", "stage": "Phase 3", "ta": "Psychiatry",
   "peak": 5.0e8, "pos": 0.76, "y": 2, "pool_key": "adhd",
   "note": "ADHD ~15M US; ~1% of adults/peds on a branded non-stimulant at ~$6K net -> ~$500M",
   "odds_ev": [{"f": "pivotal_positive", "lr": 3, "why": "FOCUS adult ADHD Ph3 positive (Mar 2025); paediatric Ph3s still running", "src": S["AXSM10Q"]}]},
  {"name": "Solriamfetol BED / shift-work / MDD-EDS (ENGAGE BED 1Q27; SUSTAIN 2H27; CLARITY)", "kind": "pipeline", "stage": "Phase 3", "ta": "Psychiatry",
   "peak": 3.0e8, "pos": 0.6, "y": 2,
   "note": "label expansions of approved SUNOSI; ~$300M across indications",
   "odds_ev": [{"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "Solriamfetol approved (SUNOSI) with Ph3 safety base; no efficacy data yet in these indications", "src": S["AXSM"]}]}])

# ---------------- CMPX: FDA wants a survival study; crossover-adjusted OS HR 0.85 (p=0.53); text said "Long" on a Watch
r = R["CMPX"]
r["odds_ev"] = [
  {"f": "rct_ph2_positive", "lr": 1.7, "why": "COMPANION-002 randomized: ORR 18.0% vs 5.3% (p=0.023), PFS HR 0.44", "src": S["CMPX"]},
  {"f": "surrogate_risk", "lr": 0.6, "why": "FDA recommended a survival study before BLA; ITT OS n.s., adjusted HR 0.85 (p=0.53)", "src": S["CMPX"]},
  {"f": "small_effect", "lr": 0.8, "why": "mPFS 4.7 vs 2.6 mo, mDOR 4.9 mo: modest absolute benefit in 2L BTC", "src": S["CMPX"]}]
r["peak_basis"] = "~13K US+EU5 2L BTC/yr x 30% x ~$75K course (PFS ~5 mo) = ~$300M"
cats("CMPX", drop={"Tovecimig FDA pre-BLA outcome (biliary tract cancer)"})

# ---------------- EDIT: lowers Lp(a)/ApoB too in NHPs (moa said it does not); CTN cleared Oct 8; not yet dosed -> Ph1 base
r = R["EDIT"]
r["moa"] = "In vivo gene editing that upregulates hepatic LDLR; NHPs: >=90% LDL-C and ~90% Lp(a)/ApoB reductions"
r["odds_stage_override"] = "p1"
r["odds_ev"] = [
  {"f": "mechanism_validated", "lr": 1.5, "why": "LDLR upregulation is how statins/PCSK9i lower LDL-C, an accepted approval surrogate", "src": S["EDIT"]},
  {"f": "novel_modality", "lr": 0.6, "why": "First-in-human permanent in vivo edit for a common disease; long safety follow-up needed", "src": S["EDIT"]}]
r["debt_note"] = "Liability for sale of future revenues (Casgevy licence royalty sale), $7.5M current + $49.3M non-current"
r["call_reason"] = ("EDIT-401 (one-time in vivo LDLR upregulation) is cleared in Australia; first dosing guided by YE26, safety "
                    "data 1Q27 and Part 1 LDL-C data 2H27, with cash into 2H28; no human data yet.")
cats("EDIT", done={"EDIT-401 (in vivo CRISPR) CTN filing / FIH HeFH data": {"out": "HREC approval + TGA CTN completed for Strive Ph1/2 (HeFH)", "dd": "2026-10-08", "src": S["EDITCTN"]}},
     add=[{"t": "2H27", "e": "Strive Part 1 topline safety + LDL-C data (EDIT-401)", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up"}])

# ---------------- GUTS: debt included $29.9M of operating leases; Revita is an ablation device (Rejuva gene therapy discontinued)
r = R["GUTS"]
r["debt"] = 29.647e6
r["debt_note"] = "2023 term notes $0.4M current + $29.2M long-term at Sep 30 2026 (operating leases excluded)"
r["moa"] = "Endoscopic hydrothermal ablation of the duodenal mucosa (Revita DMR); Rejuva gene therapy discontinued Oct 2026"
r["peak_basis"] = "~20K procedures/yr at ~$15K = $300M; launch at 30-50 bariatric centres, CPT 1122T from 2027"
r["odds_ev"] = [
  {"f": "pivotal_positive", "lr": 3, "why": "REMAIN-1 (n=308, sham) met 6-mo co-primary p=0.0023; 12-mo co-primary due 1Q27", "src": S["GUTSTOP"]},
  {"f": "small_effect", "lr": 0.7, "why": "Regain 5.1% vs 8.2% of body weight (80% vs 67% of GLP-1 loss kept)", "src": S["GUTSTOP"]},
  {"f": "financing_risk", "lr": 0.8, "why": "Runway into Q2 2027, going-concern note, Nasdaq market-value notices", "src": S["GUTS10Q"]}]
cats("GUTS", done={"Revita REMAIN-1 pivotal topline (post-GLP-1 maintenance)": {"out": "6-mo co-primary met (p=0.0023): 80% vs 67% of GLP-1 weight loss kept", "dd": "2026-10-16", "src": S["GUTSTOP"]}})

# ---------------- JAZZ: Zepzelca 2L removal approved Sep 30; zanidatamab 1L GEA approved (program was valued as not yet approved, $2B)
r = R["JAZZ"]
r["pos_comm"] = 0.9
r["pos_comm_why"] = "Peak ~= today's run-rate (2026 guide raised to $4.775-4.85B): little launch bet left"
progs("JAZZ", edit={"zanidatamab first-line gastroesophageal (HERIZON-GEA-01)": {
  "peak": 1.2e9, "pos": 0.8, "y": 0, "stage": "Approved", "pool_key": "gea_her2", "_pop": ("why",),
  "pos_override_why": "Launch odds: approved Aug 25 2026, NCCN preferred; $20.6M in its first partial quarter",
  "note": "~14K US+EU5 1L HER2+ GEA/yr x ~50% x ~$150K blended (mPFS ~12 mo) + 2L BTC = ~$1.2B"}})
cats("JAZZ", done={"Zepzelca sBLA to remove 2L indication, refocus on 1L maintenance": {"out": "FDA approved label supplement removing the 2L indication", "dd": "2026-09-30", "src": S["JAZZ"]}})
r["val_note"] = ("Our value counts today's ~$5B/yr of sales (Xywav, Epidiolex, Rylaze, Zepzelca, Modeyso) at the standard multiple, "
                 "with ~$5.6B of debt netted from cash; generic oxybate erodes the sleep franchise. Zanidatamab 1L GEA ($1.2B peak) is added on top.")

# ---------------- MAZE: odds from evidence (genetically selected population, APOL1 inhibition validated by inaxaplin, open-label interim)
r = R["MAZE"]
r["odds_ev"] = [
  {"f": "biomarker_selected", "lr": 1.6, "why": "Genetically defined population (two APOL1 risk variants)", "src": S["MAZE"]},
  {"f": "mechanism_validated", "lr": 1.8, "why": "Inaxaplin (APOL1 inhibitor) cut proteinuria 47.6% in Ph2a (NEJM 2023)", "src": S["INAX"]},
  {"f": "single_arm_only", "lr": 0.8, "why": "HORIZON open-label; interim on 12 evaluable patients, full data early 2027", "src": S["MAZE"]}]

# ---------------- NTHI: $14M of fixed cash claims (litigation settlement, RSU tax withholding) missing from debt; pool-based peak; NEO212
r = R["NTHI"]
r["debt"] = 14.37e6
r["debt_note"] = "Sep 30 2026: litigation settlement payable $4.45M + accrued RSU tax withholding $9.61M + lease $0.31M"
r["peak_sales"] = 8.0e7
r["peak_basis"] = "~4.5K US+EU5 recurrent IDH1-mut HGG/yr x 30% x ~$60K (6-9 mo on drug) = ~$80M"
r["odds_ev"] = [{"f": "single_arm_only", "lr": 0.7, "why": "Single-arm Ph2a: 6-mo PFS 48.9% vs 20% historical benchmark; no control arm", "src": S["NTHI1110"]}]
r["val_note"] = ("NEO100: single-arm Ph2a (6-mo PFS 48.9% vs a 20% benchmark) in recurrent IDH1-mutant HGG; peak ~$80M from the pool. "
                 "Only ~$6M cash against ~$22M of current liabilities: dilution or going-concern risk dominates. NEO212 is early.")
progs("NTHI", add=[{"name": "NEO212 (oral TMZ-perillyl alcohol conjugate; recurrent GBM Ph2)", "kind": "pipeline", "stage": "Phase 2",
  "peak": 1.0e8, "pos": 0.08, "y": 5, "pool_key": "gbm",
  "note": "~27K US+EU5 GBM/yr x ~5% x ~$80K; company says FDA (Nov 23 EOP1) open to accelerated approval on one randomized study",
  "odds_ev": [{"f": "single_arm_only", "lr": 0.8, "why": "Ph1 dose escalation only: 1 PR in recurrent GBM; no controlled data", "src": S["NTHI1119"]}]}])
cats("NTHI", drop={"NEO212 End-of-Phase-1 FDA meeting outcome (IDH1-mut glioma)"},
     done={"NEO212 End-of-Phase-1 FDA meeting outcome (IDH1-mut glioma) — company reports FDA agreement on single randomized study w/ accelerated-approval interim (recurrent GBM)":
           {"out": "Company: potential accelerated-approval path for oral NEO212 in rGBM, pending FDA minutes", "dd": "2026-11-24", "src": S["NTHI1214"]}})
for c in r["cat_sched"]:
    if c["e"] == "NEO100 Type B end-of-phase FDA meeting (accelerated approval path, Ph3)":
        c.update({"t": "early Jan '27", "s": "2027-01-04", "d": "2027-01-15", "lab": "Jan '27", "st": "up",
                  "note": "company: meeting scheduled early January 2027 (Nov 16 release)"})
r["catalyst"] = "NEO100 Type B end-of-phase FDA meeting early Jan 2027 (accelerated approval path); NEO212 FDA minutes"

# ---------------- PROK: cash missed $60.5M of marketable securities; shares missed the Dec 11 offering (88.96M)
r = R["PROK"]
r["cash"] = 245.5e6
r["cash_note"] = "Sep 30 2026 cash + marketable securities $141.9M + $103.6M net from the Dec 11 offering (88.96M sh at $1.18)"
r.setdefault("inputs", {})["fd_shares_m"] = 391.333
r["inputs"]["events"] = "Dec 11 2026: $105M offering, 88.96M Class A sh at $1.18; post-deal 297.94M A + 93.40M B shares (424B5)"
r["mc"] = round(r["price"] * 391.333e6, 2)
r["odds_ev"] = [
  {"f": "regulator_agreed", "lr": 1.3, "why": "eGFR slope agreed as the accelerated-approval surrogate (company)", "src": S["PROK"]},
  {"f": "single_arm_only", "lr": 0.6, "why": "Ph2 benefit is vs each patient's own pre-treatment slope; PROACT 1 is the first sham control", "src": S["PROK"]},
  {"f": "surrogate_risk", "lr": 0.7, "why": "eGFR slope after biopsy + injections; outcomes confirmation only in 2H29", "src": S["PROK"]},
  {"f": "cmc_risk", "lr": 0.8, "why": "Autologous cell product from a kidney biopsy; commercial plant still to be built", "src": S["PROK424"]}]
cats("PROK", drop={"Rilparencel PROACT-1 Ph3 pivotal eGFR-slope topline (diabetic CKD)"})
r["call_reason"] = ("Rilparencel slowed eGFR decline vs patients' own prior slope in Ph2 (no control); the sham-controlled PROACT 1 "
                    "eGFR-slope readout (~320 patients, Q2 2027) is the first real test. The Dec raise funds it.")
thesis("PROK", r["call_reason"])

# ---------------- SLBT: odds evidence; duplicate catalyst; pending 1-for-20 consolidation noted
r = R["SLBT"]
r["odds_ev"] = [{"f": "financing_risk", "lr": 0.8, "why": "~$8M cash (Jun 30) against two cell-therapy INDs still to file", "src": S["SLBT"]}]
cats("SLBT", drop={"glioblastoma orphan drug designation request submitted Jul 2026 (FDA acknowledged receipt Mar 30 2026; no decision reported)"})
r.setdefault("inputs", {})["events"] = "Dec 15 2026 EGM approved a 1-for-20 share consolidation, effective on Nasdaq market effectiveness (not yet applied)"

# ---------------- UNCY: odds evidence; duplicate PDUFA entry
r = R["UNCY"]
r["odds_ev"] = [{"f": "cmc_risk", "lr": 0.5, "why": "Two CRLs (2025, Jun 2026) on the drug-product vendor; new vendor (NAI Mar 2024) + bridging", "src": S["UNCYRS"]}]
cats("UNCY", drop={"PDUFA: OLC NDA (phosphate binder)"})

# ---------------- odds framework for these names (same code the build runs), then text that quotes the odds
T = ["AMPH", "AXSM", "CMPX", "EDIT", "GUTS", "JAZZ", "MAZE", "NTHI", "PROK", "SLBT", "UNCY"]
OF.apply(D, only=set(T))
pc = lambda t: round(R[t]["pos"] * 100)

r = R["CMPX"]
r["call_reason"] = ("Tovecimig beat paclitaxel in 2L biliary cancer (ORR 18% vs 5%, PFS HR 0.44) but FDA wants a survival study before a "
                    "BLA (adjusted OS HR 0.85, n.s.); the company trades below its {cash} of cash and got a Nasdaq bid-price notice.")
r["val_note"] = (f"Peak $300M, {pc('CMPX')}% odds (framework: randomized Ph2/3 positive on ORR/PFS, FDA asks for OS, modest effect): "
                 "2L biliary tract cancer; cash funds operations into 2028.")
thesis("CMPX", r["call_reason"])
R["EDIT"]["val_note"] = (f"Odds {pc('EDIT')}% from the Ph1 metabolic base (not yet dosed): LDL-C is an accepted surrogate, but a permanent "
                         "in vivo edit for a common disease is a new modality. Peak $800M one-time treatment.")
R["MAZE"]["val_note"] = (f"Odds {pc('MAZE')}%: Ph2 base, genetically selected population, APOL1 inhibition validated by inaxaplin, "
                         "open-label interim only. Peak $1.5B as a second entrant behind Vertex.")
R["UNCY"]["val_note"] = (f"Odds {pc('UNCY')}%: resubmitted NDA after two manufacturing-only CRLs (new vendor). Peak $150M: binders are "
                         "generic (sevelamer, lanthanum); a lower pill burden earns a niche at a branded price.")
R["GUTS"]["val_note"] = (f"Odds {pc('GUTS')}%: pivotal 6-mo co-primary met (p=0.0023), 12-mo co-primary 1Q27, modest effect, runway into "
                         "Q2 2027. Peak $300M: ~20K procedures a year at ~$15K; reimbursement and GI capacity limit uptake.")
R["PROK"]["val_note"] = (f"Odds {pc('PROK')}%: Ph3 with an FDA-agreed surrogate, but Ph2 had no control arm. Peak $1.2B: autologous kidney "
                         "cell therapy for advanced diabetic CKD; biopsies and specialist centres limit uptake.")

for t in T:
    R[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(TP, "w"), ensure_ascii=False, indent=1)
print("w2-o17 applied:", ", ".join(f"{t} pos {R[t].get('pos')}" for t in T))
