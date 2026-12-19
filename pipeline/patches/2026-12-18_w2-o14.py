"""Dec 18 2026 wave-2 full review, group o14 (ALKS AVBP CLDX DTIL GLUE IPSC LYEL NMRA PRAX SGMT TTRX YARW).
Each name rebuilt from its Q3 2026 10-Q / 8-K exhibits and post-quarter 8-Ks (SEC EDGAR) before comparing with our inputs;
only real, sourced errors are changed. Odds evidence recorded in r.odds_ev / p.odds_ev (scripts/odds_framework.py turns it
into pos). Idempotent. After applying: scripts/odds_framework.py, then scripts/build_pipeline_programs.py (zero-peak rows
named after a default pipeline row suppress a duplicate or a program the company no longer runs).

Main fixes
- DTIL: cash $155.6M -> $225.4M and shares 38.2M -> 44.1M (Nov 5 $125M offering: 10.24M shares + 5.89M pre-funded; Sep 30
  cash $81.8M + restricted $26.3M that backs the $22.4M loan). PBGENE-DMD first-patient safety (YE26 catalyst) done Nov 5.
- SGMT: cash $236M -> $355.8M (company pro forma incl. Oct 1 offering); stage Phase 2/3 -> Phase 3 (AURORA dosing);
  net price $20K -> $6K/yr (oral acne), peak $1.6B -> $1.5B with a consistent basis.
- GLUE: cash $577.7M -> $670.1M ($87.5M of Novartis Ph2 milestones received after Sep 30); MRT-6160 (VAV1, Novartis:
  30% US P&L share, ex-US royalties, >$1.5B dev/reg milestones) was not valued at all; gout added as its own program.
- LYEL: cash $214M -> $289M (Nov 4 $80M PIPE was in the share count but not in cash); ASH Dec 14 pivotal data
  (n=75: ORR 92%, CR 79%, 71% of CRs ongoing at 12 mo) replace the older figures.
- NMRA: K2 loan repaid Dec 4 ($58.3M) -> debt $55M -> 0; Dec 10 $30M PIPE (4.8M sh + 83.3M pre-funded) -> 276.8M shares.
  NMRA-323511 default row is NMRA-511 (the lead) counted twice; NMRA-215 (the only funded program) was unvalued.
- PRAX: default pipeline rows counted vormatrigine three times (vormatrogine, PRAX-628, judged) and relutrigine twice
  (PRAX-562); vormatrigine POWER1 missed (Jun 2026) so judged 45%/$2B -> framework odds / $1.0B; elsunersen (EMBRAVE3
  Ph3, BTD) added.
- AVBP: ALPACCA compares firmonertinib with osimertinib/afatinib, not chemo (val_note); Allist royalty (high-single to
  low-mid-teens) added; ARR-217 (CDH17 ADC, ex-China rights) was wrongly excluded as licensed out.
- ALKS: Avadel CVR ($165.7M, 90% probable) added to debt; duplicate Brilliance row removed; IH added as a program after
  Vibrance-3; default rows ALKS 3831 (= Lybalvi, already in sales) and "ALKS 7290 Dose" (duplicate) suppressed.
- CLDX: CDX-1140 and CDX-1127 default rows suppressed (not in the 10-Q pipeline; oncology no longer developed);
  peak_basis contradicted the $1.8B peak.
- IPSC: call_reason cited a "$20B peak" (ours is $0.8B); IND submitted Dec 17; CNTY-101 deprioritized, CNTY-308 in clinic.
- YARW: Phase 2a/2b in Graves' started Jun 2026 (text said Ph1); GenSci royalty (low to low-mid teens); TED added.
- TTRX: duplicate Stage-2 topline row removed.
"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "scripts"))
from odds_framework import compute  # noqa: E402

p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
R = "2026-12-18"
E = "https://www.sec.gov/Archives/edgar/data/"
S = {
    "ALKS_dec16": E + "1520262/000119312526498464/", "ALKS_10q": E + "1520262/000119312526444507/",
    "TAK_6k": "https://www.sec.gov/Archives/edgar/data/1395064/000139506426000329/form6k_080526.htm",
    "AVBP_q3": E + "1868279/000110465926124484/", "AVBP_10q": E + "1868279/000110465926124513/",
    "CLDX_10q": E + "744218/000110465926123322/",
    "DTIL_aasld": E + "1357874/000162828026070542/", "DTIL_10q": E + "1357874/000162828026069092/",
    "DTIL_px": E + "1357874/000162828026071304/",
    "GLUE_q3": E + "1826457/000119312526448527/", "GLUE_10q": E + "1826457/000119312526448568/",
    "CANTOS": "https://www.nejm.org/doi/full/10.1056/NEJMoa1707914",
    "IPSC_q3": E + "1850119/000110465926125830/", "IPSC_ind": E + "1850119/000110465926138072/",
    "IPSC_308": E + "1850119/000110465926133096/",
    "LYEL_ash": E + "1806952/000119312526496741/", "LYEL_btd": E + "1806952/000119312526482987/",
    "LYEL_pipe": E + "1806952/000119312526446317/", "LYEL_10q": E + "1806952/000162828026070171/",
    "YESCARTA": "https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products/yescarta-axicabtagene-ciloleucel",
    "NMRA_dec10": E + "1885522/000119312526492673/", "NMRA_q3": E + "1885522/000119312526462165/",
    "EMRAC": "https://news.abbvie.com/2024-11-11-AbbVie-Provides-Update-on-Phase-2-Results-for-Emraclidine-in-Schizophrenia",
    "PRAX_crl": E + "1689548/000168954826000099/", "PRAX_10q": E + "1689548/000168954826000089/",
    "SGMT_q3": E + "1400118/000119312526457000/",
    "TTRX_q3": E + "2023016/000121390026117180/",
    "YARW_10q": E + "1566044/000156604426000019/",
}


def progs(r, drop, add):
    """Replace the judged programs named in drop (by name prefix) with add; keep the rest. Idempotent."""
    names = tuple(n.lower() for n in drop + [a["name"] for a in add])
    keep = [x for x in (r.get("programs") or []) if not str(x.get("name", "")).lower().startswith(names)]
    for a in add:
        a.setdefault("kind", "pipeline")
        if a.get("peak", 1) and a.get("stage"):
            c = compute(a["stage"], a.get("ta") or r.get("ta"), a.get("modality") or r.get("modality"), a["name"],
                        a.get("prevalence") or r.get("prevalence"), a.get("odds_ev"), a.get("odds_stage_override"))
            if c: a["pos"] = c["pos_fw"] if a.get("odds_ev") else c["pos_base"]
    r["programs"] = keep + add


def zero(name, why):
    return {"name": name, "peak": 0, "pos": 0, "kind": "pipeline", "note": why}


def shares(r, m, why):
    if isinstance(r.get("inputs"), dict):
        r["inputs"]["fd_shares_m"] = m; r["inputs"]["date"] = R; r["inputs"]["shares_note"] = why
    if r.get("price"): r["mc"] = r["price"] * m * 1e6
    if r.get("cash") and r.get("mc"): r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)


def drop_cat(r, prefix):
    r["cat_sched"] = [e for e in (r.get("cat_sched") or []) if not e.get("e", "").startswith(prefix)]


def add_cat(r, row):
    if not any(e.get("e") == row["e"] for e in r.get("cat_sched") or []):
        r.setdefault("cat_sched", []).append(row)


def done_cat(r, prefix, out, dd, src):
    for e in r.get("cat_sched") or []:
        if e.get("e", "").startswith(prefix):
            e.update({"st": "done", "out": out, "dd": dd, "src": src}); e.pop("k", None); e.pop("note", None)


# ---------------- ALKS
r = IX["ALKS"]
r["debt"] = 1667.5e6
r["debt_note"] = ("Term loans A $745.3M + B $773.1M (10-Q Sep 30 2026) + Avadel CVR $165.7M at the 10-Q's 90% "
                  "probability (~$149M, LUMRYZ IH approval)")
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 2.0, "why": "FDA approved Takeda's OX2R agonist Orzeyful (oveporexton) for NT1, Aug 5 2026",
     "src": S["TAK_6k"]},
    {"f": "rct_replicated", "why": "Placebo-controlled Ph2 wins in NT1 (Vibrance-1), NT2 (Vibrance-2) and IH (Vibrance-3)",
     "src": S["ALKS_dec16"]}]
r.pop("pos_override_why", None)
r["peak_basis"] = "NT1+NT2: ~40K US+EU pts on an orexin agonist x ~$60K net = $2.4B; 2nd to Orzeyful"
drop_cat(r, "2027 Alixorexton Brilliance Ph3")
add_cat(r, {"t": "2027", "e": "Alixorexton Phase 3 start in idiopathic hypersomnia", "s": "2027-01-01", "d": "2027-12-31",
            "lab": "2027", "p": 1, "st": "up", "src": S["ALKS_dec16"]})
progs(r, ["Alixorexton idiopathic hypersomnia", "ALKS 3831", "ALKS 7290 Dose"], [
    {"name": "Alixorexton idiopathic hypersomnia", "stage": "Phase 2", "y": 4, "peak": 700e6, "prevalence": 40000,
     "basis": "IH ~40K US (company); ~25% on an orexin agonist x ~$60K net + EU ~ $0.7B",
     "odds_ev": [{"f": "rct_ph2_positive", "lr": 2.0, "why": "Vibrance-3 (n=141): ESS and IHSS beat placebo at all doses (nominal p)",
                  "src": S["ALKS_dec16"]}]},
    zero("ALKS 3831", "= LYBALVI (olanzapine/samidorphan), approved; its sales are in rev_q"),
    zero("ALKS 7290 Dose", "duplicate registry row of ALKS 7290 (kept once)"),
])
r["call_reason"] = ("Takeda's Orzeyful (approved Aug 5) validates orexin agonism; alixorexton now has positive placebo-controlled "
                    "Ph2s in NT1, NT2 and IH (Dec 16), with Brilliance Ph3 narcolepsy topline from mid-2027.")
r["inputs_reviewed"] = R

# ---------------- AVBP
r = IX["AVBP"]
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "PACC efficacy only from single-arm Ph1b FURTHER; ALPACCA must beat osimertinib/afatinib",
     "src": S["AVBP_q3"]},
    {"f": "prior_failure_same_drug", "lr": 0.6, "why": "FURVENT (1L ex20ins) missed PFS vs chemo (HR 0.75, p=0.065) despite ORR 60% vs 33%",
     "src": S["AVBP_q3"]}]
r.pop("pos_override_why", None)
r["val_note"] = ("Firmonertinib rests on ALPACCA (1L EGFR PACC vs investigator's choice of osimertinib or afatinib, interim ORR "
                 "for accelerated approval). Beating an active TKI is a harder bar than chemo, and FURVENT (ex20ins) missed PFS. "
                 "Peak ~$400M: ~3.5K US 1L PACC pts/yr, ~50% share at ~$200K net + ex-US; Allist takes ~12% royalty.")
r["peak_basis"] = "1L PACC NSCLC ~4K US/yr x ~50% x ~$200K/yr (~1 yr) ≈ $350M + ex-US ≈ $400M"
progs(r, ["ARR-217", "MRG007"], [
    {"name": "ARR-217 (MRG007, CDH17 ADC; Lepu licensor, ArriVent ex-Greater China)", "stage": "Phase 1", "y": 5,
     "peak": 800e6, "pool_key": "crc_met", "ta": "Cancer GI",
     "basis": "3L+ mCRC ~25K US/yr x ~25% x ~$120K + EU; Ph1 ORR 44.8% at 6 mg/kg (ESMO 2026); Lepu royalty unknown"},
    zero("MRG007", "= ARR-217, valued above (ArriVent holds ex-Greater China rights; not licensed out)"),
])
r["inputs_reviewed"] = R

# ---------------- CLDX
r = IX["CLDX"]
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 8, "why": "EMBARQ-CSU1 and -CSU2 both met primary and all key secondaries (p<0.00001)",
     "src": S["CLDX_10q"]},
    {"f": "safety_signal", "lr": 0.85, "why": "On-target KIT AEs: neutropenia, hair colour change, skin hypopigmentation in a non-fatal disease",
     "src": S["CLDX_10q"]}]
r.pop("pos_override_why", None)
r["peak_basis"] = "CSU ~30K US omalizumab-refractory/switch pts x ~$50K net + EU + CIndU ≈ $1.8B; crowded"
progs(r, ["CDX-1140", "CDX-1127"], [
    zero("CDX-1140", "CD40 agonist; not in the Q3 2026 10-Q pipeline (oncology no longer developed)"),
    zero("CDX-1127", "varlilumab; not in the Q3 2026 10-Q pipeline (oncology no longer developed)"),
])
r["inputs_reviewed"] = R

# ---------------- DTIL
r = IX["DTIL"]
r["cash"] = 225.4e6
r["cash_note"] = ("Sep 30 2026 cash $81.8M + restricted $26.3M (backs the loan) + ~$117.3M net of the Nov 5 $125M offering "
                  "(10-Q; 8-K Nov 6)")
r["debt"] = 22.4e6; r["debt_note"] = "Loan payable $22.4M (10-Q Sep 30 2026)"
shares(r, 44.07, "27.94M (Oct 29) + 10.24M shares + 5.89M pre-funded (Nov 5 offering); 6.1M $7.25 warrants ~at the money")
done_cat(r, "PBGENE-DMD initial safety data", "DSMB cleared first DMD patient (no SAEs through week 8); HBV go-forward dose 0.4 mg/kg",
         "2026-11-05", S["DTIL_aasld"])
add_cat(r, {"t": "2027", "e": "PBGENE-DMD safety and efficacy updates through 2027", "k": 1, "s": "2027-01-01", "d": "2027-12-31",
            "lab": "2027", "p": 1, "st": "up", "src": S["DTIL_aasld"]})
add_cat(r, {"t": "undated", "e": "PBGENE-HBV global Phase 2 start (finite course, NA cessation; cure rates)", "st": "und",
            "src": S["DTIL_aasld"]})
r["catalyst"] = "PBGENE-DMD safety/efficacy updates (2027); PBGENE-HBV global Ph2 start"
r["odds_ev"] = [{"f": "surrogate_risk", "why": "pgRNA loss and biopsy cccDNA cuts; HBsAg only reduced, sustained HBsAg loss off NA unproven",
                 "src": S["DTIL_aasld"]}]
r.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# ---------------- GLUE
r = IX["GLUE"]
r["cash"] = 670.1e6
r["cash_note"] = "Sep 30 2026 $582.6M (incl. restricted) + $50.0M Sjogren's and $37.5M PsA Novartis milestones received after (Q3 release)"
r["odds_ev"] = [
    {"f": "mechanism_validated", "why": "IL-1/NLRP3 inflammation lowering cut MACE (CANTOS); colchicine approved for CV risk",
     "src": S["CANTOS"]},
    {"f": "surrogate_risk", "why": "GFORCE-1 shows hsCRP/IL-1b falls only; no imaging or outcome data yet", "src": S["GLUE_q3"]}]
r.pop("pos_override_why", None)
progs(r, ["MRT-6160", "MRT-8102 gout"], [
    {"name": "MRT-6160 (DDY391, VAV1 MGD; Novartis)", "stage": "Phase 2", "y": 5, "peak": 3.0e9, "ta": "Immuno",
     "basis": "Oral VAV1 degrader; Novartis Ph2s in Sjogren's and PsA (more planned); product peak ~$3B if it works",
     "partner": {"terr": 0.6, "split": 0.3, "roy_in": 0.1, "dev_share": 0.3, "milestones": 500e6, "books_sales": "Novartis",
                 "src": "10-Q Q3 2026 (Nov 5 2026)",
                 "why": "30% of US P&L (co-funds 30% from Ph3; opt-out possible), tiered ex-US royalties (~10% assumed); "
                        ">$1.5B dev/reg milestones, $87.5M earned, ~1/3 of the rest counted (multi-indication, multi-territory)"}},
    {"name": "MRT-8102 gout flare prevention", "stage": "Phase 1", "y": 5, "peak": 400e6, "pool_key": "gout_refr",
     "ta": "Immuno", "basis": "GEMINI-1 Ph2 (start Q4 2026, data 2H27); flare prophylaxis vs generic colchicine; ~$0.4B"},
])
r["inputs_reviewed"] = R

# ---------------- IPSC
r = IX["IPSC"]
r["call_reason"] = ("CNTY-813 (immune-evasive iPSC islets, no immunosuppression) IND submitted Dec 17; first human data 2H27. "
                    "No clinical data yet and Vertex leads islet replacement, so odds are at the preclinical base rate.")
r["peak_basis"] = "Severe T1D one-time islet therapy: ~1.6K US+EU pts/yr x ~$500K = $0.8B"
done_cat(r, "iPSC-islet IND submission + first clinical data", "IND submitted Dec 17 2026; first data guided 2H27",
         "2026-12-17", S["IPSC_ind"])
add_cat(r, {"t": "2H27", "e": "CNTY-813 initial safety and early efficacy data (first-in-human, T1D)", "k": 1, "s": "2027-07-01",
            "d": "2027-12-31", "lab": "2H27", "p": 3, "st": "up", "src": S["IPSC_ind"]})
r["catalyst"] = "CNTY-813 initial clinical data (2H27); CNTY-308 autoimmune basket enrolling"
r["odds_ev"] = [{"f": "regulator_agreed", "lr": 1.1, "why": "Pre-IND alignment on nonclinical package, Ph1 CMC and Ph1/2 design",
                 "src": S["IPSC_q3"]}]
r.pop("pos_override_why", None)
progs(r, ["CNTY-101", "CNTY-308"], [
    zero("CNTY-101", "deprioritized (portfolio prioritization; trial spend wound down, Q3 2026 10-Q)"),
    {"name": "CNTY-308 (iPSC CD19 CAR-iT, B-cell autoimmune basket)", "stage": "Phase 1", "y": 6, "peak": 1.0e9,
     "ta": "Immuno", "modality": "Cell therapy",
     "basis": "Off-the-shelf CD19 CAR-T across 10 autoimmune diseases (IIT, Ohio State; IND cleared Dec 2026); ~$1B"},
])
r["inputs_reviewed"] = R

# ---------------- LYEL
r = IX["LYEL"]
r["cash"] = 289.0e6
r["cash_note"] = ("Sep 30 2026 cash+securities $194.0M + ~$75M net Nov 4 PIPE (7.43M sh at $10.77) + $20M Oxford loan "
                  "draw Dec 10 (10-Q; 8-Ks)")
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 4, "why": "Pivotal PiNACLE interim n=75 of ~100: ORR 92%, CR 79%; ORR endpoint near-locked",
     "src": S["LYEL_ash"]},
    {"f": "mechanism_validated", "lr": 2.0, "why": "CD19 CAR-Ts approved in 3L+ LBCL on single-arm data (Yescarta, Breyanzi)",
     "src": S["YESCARTA"]},
    {"f": "regulator_agreed", "why": "Breakthrough Therapy designation in R/R LBCL (Dec 1 2026)", "src": S["LYEL_btd"]},
    {"f": "single_arm_only", "why": "Approval rests on a single-arm pivotal; durability still maturing", "src": S["LYEL_ash"]}]
r.pop("pos_override_why", None)
r["call_reason"] = ("Long: in the pivotal PiNACLE trial ronde-cel (CD19/CD20 CAR-T) gave a 92% ORR and 79% CR in 75 3L+ LBCL "
                    "patients (71% of CRs ongoing at 12 months, ASH Dec 14), with BTD and no grade 3+ CRS in the 2L cohort.")
r["val_note"] = ("Peak $700M: 3L+ then 2L LBCL is served by Yescarta, Breyanzi and CD20xCD3 bispecifics. Approval odds from the "
                 "framework (pivotal interim + CD19 CAR-T precedent + BTD); commercial crowding is in the peak, not the odds.")
done_cat(r, "Updated PiNACLE ronde-cel data", "ASH Dec 14: 3L+ n=75 ORR 92%, CR 79%, 12-mo PFS 64%; 2L n=40 ORR 93%, CR 73%",
         "2026-12-14", S["LYEL_ash"])
r["catalyst"] = "PiNACLE pivotal topline (3L+ LBCL) mid-2027; BLA path"
r["inputs_reviewed"] = R

# ---------------- NMRA
r = IX["NMRA"]
r["cash"] = 57.4e6
r["cash_note"] = "Sep 30 2026 $85.7M - $58.3M K2 loan payoff (Dec 4) + $30.0M Dec 10 PIPE (8-K Dec 10)"
r["debt"] = 0.0; r["debt_note"] = "K2 HealthVentures loan repaid in full Dec 4 2026 ($58.3M)"
shares(r, 276.77, "188.69M (Nov 11) + 4.8M shares + 83.28M pre-funded (Dec 10 PIPE at $0.3407)")
r["odds_ev"] = [{"f": "financing_risk", "lr": 0.7, "why": "NMRA-511 paused Dec 10 pending future funding; runway into 2Q27",
                 "src": S["NMRA_dec10"]}]
r.pop("pos_override_why", None)
fin = {"f": "financing_risk", "lr": 0.7, "why": "Paused Dec 10 2026 pending future funding", "src": S["NMRA_dec10"]}
progs(r, ["NMRA-215", "NMRA-323511", "NMRA-898", "NMRA-861"], [
    {"name": "NMRA-215 (brain-penetrant NLRP3 inhibitor, obesity)", "stage": "Phase 1", "y": 6, "peak": 1.0e9,
     "pool_key": "obesity", "ta": "Metabolic", "basis": "Add-on/maintenance to GLP-1s; first SAD data 1Q27; ~$1B",
     "odds_ev": [{"f": "financing_risk", "lr": 0.8, "why": "Only funded program; cash runs into 2Q27", "src": S["NMRA_dec10"]}]},
    zero("NMRA-323511", "= NMRA-511 (the lead, V1a antagonist) under its long code; valued once as the lead"),
    {"name": "NMRA-898 (M4 PAM, schizophrenia)", "stage": "Phase 1", "y": 7, "peak": 1.2e9, "ta": "Psych",
     "basis": "Paused; therapy-area default peak",
     "odds_ev": [{"f": "class_failure", "why": "M4 PAM emraclidine missed both Ph2 EMPOWER trials (Nov 2024)", "src": S["EMRAC"]}, fin]},
    {"name": "NMRA-861", "stage": "Phase 1", "y": 7, "peak": 1.2e9, "basis": "Paused; therapy-area default peak",
     "odds_ev": [fin]},
])
r["call_reason"] = ("Navacaprant failed; NMRA-511 (Alzheimer's agitation) and the rest of the pipeline were paused Dec 10 pending "
                    "funding. Only NMRA-215 (obesity, SAD data 1Q27) is funded, with a $30M insider PIPE and cash into 2Q27.")
r["val_note"] = "Lead odds from the framework with a financing discount; the K2 loan was repaid on Dec 4, so debt is nil."
r["inputs_reviewed"] = R

# ---------------- PRAX
r = IX["PRAX"]
r["odds_ev"] = [{"f": "regulator_agreed", "lr": 1.6,
                 "why": "Late-cycle done, review 'substantially complete', labeling talks, no AdCom; on track for Jan 29",
                 "src": S["PRAX_crl"]}]
r.pop("pos_override_why", None)
r["peak_basis"] = "ET: ~2M US seeking treatment x ~6% x ~$15K net ≈ $1.8B + EU ≈ $2.25B (ulixacaltamide only)"
r["catalyst"] = "Ulixacaltamide ET PDUFA Jan 29 2027; EMERALD unblinding 1Q27 (relutrigine resubmission); EMBRAVE3 2027"
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("Jan 29, 2027 PDUFA"): e["k"] = 1
    if e.get("e", "").startswith("EMERALD broad-DEE topline"): e.update({"t": "1Q27", "src": S["PRAX_crl"]}); e.pop("note", None)
add_cat(r, {"t": "2027", "e": "Elsunersen EMBRAVE3 Phase 3 topline (early-onset SCN2A DEE)", "s": "2027-01-01", "d": "2027-12-31",
            "lab": "2027", "p": 1, "st": "up", "src": S["PRAX_10q"]})
progs(r, ["relutrigine", "vormatrigine", "elsunersen", "vormatrogine", "PRAX-628", "PRAX-562"], [
    {"name": "relutrigine (SCN2A/SCN8A DEE; CRL Dec 15, resubmission on EMERALD)", "stage": "Phase 3",
     "odds_stage_override": "p3", "y": 3, "peak": 1.0e9, "pool_key": "dee", "prevalence": 100000,
     "basis": "Broad DEE if EMERALD wins: ~100K US x ~10% x ~$60K + EU ≈ $1B",
     "odds_ev": [{"f": "rct_ph2_positive", "lr": 1.5,
                  "why": "EMBOLD controlled cohort positive (86% OLE seizure cut) but FDA: not adequate; EMERALD is the test",
                  "src": S["PRAX_crl"]}]},
    {"name": "vormatrigine (focal epilepsy)", "stage": "Phase 2/3", "y": 4, "peak": 1.0e9, "pool_key": "epilepsy_focal",
     "basis": "Drug-resistant focal ~1M US x ~5% x ~$15K + EU ≈ $1B; generics and cenobamate compete",
     "odds_ev": [{"f": "prior_failure_same_drug", "why": "POWER1 (placebo-controlled, FOS) missed its primary endpoint Jun 2026; POWER2 redesigned",
                  "src": S["PRAX_10q"]}]},
    {"name": "elsunersen (PRAX-222, SCN2A GoF DEE ASO)", "stage": "Phase 3", "y": 3, "peak": 250e6, "prevalence": 3000,
     "modality": "Antisense oligonucleotide",
     "basis": "Early-onset SCN2A GoF DEE: a few hundred US pts x ~$400K + EU; Ionis/RogCon royalty not counted",
     "odds_ev": [{"f": "rct_ph2_positive", "why": "EMBRAVE Part A beat sham (Apr 2026)", "src": S["PRAX_10q"]},
                 {"f": "regulator_agreed", "why": "Breakthrough Therapy designation Jun 2026", "src": S["PRAX_10q"]}]},
    zero("vormatrogine", "misspelt duplicate of vormatrigine (judged above)"),
    zero("PRAX-628", "= vormatrigine (judged above)"),
    zero("PRAX-562", "= relutrigine (judged above)"),
])
r["inputs_reviewed"] = R

# ---------------- SGMT
r = IX["SGMT"]
r["cash"] = 355.8e6
r["cash_note"] = "Company pro forma Sep 30 2026: $275.8M + $80.0M net received Oct 1 from the $115M offering (Q3 release)"
r["stage"] = "Phase 3"
r["odds_ev"] = [{"f": "same_molecule_ph3_elsewhere", "why": "Ascletis' China Ph3 (n=480) met all primary endpoints; 52-wk OLE sustained",
                 "src": S["SGMT_q3"]}]
r.pop("pos_override_why", None)
r["net_price"] = 6000
r["peak_sales"] = 1.5e9
r["peak_basis"] = "US acne 50M; 0.5% (~250K, ~2.5% of 10M mod-severe) x ~$6K/yr net ≈ $1.5B"
r["call_reason"] = ("Denifanstat won a 480-patient China Ph3 (Ascletis) and the US AURORA Ph3 (~800 pts, 450 adolescents) dosed "
                    "in Oct; topline 2H27. Pro forma cash of $356M funds operations to mid-2029.")
r["inputs_reviewed"] = R

# ---------------- TTRX
r = IX["TTRX"]
drop_cat(r, "GX-03 (topical IL-36/IL-31) Stage-2 topline")
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 1.2, "why": "Ph2a vs vehicle (n=50): IGA 0/1 59% vs 30% at wk 4; small, p not reported",
     "src": S["TTRX_q3"]},
    {"f": "high_placebo", "why": "Vehicle IGA 0/1 response 30% in the Ph2a", "src": S["TTRX_q3"]},
    {"f": "financing_risk", "lr": 0.85, "why": "$10.4M cash (Sep 30) funds into 3Q27; ATM and loan tranches", "src": S["TTRX_q3"]}]
r.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# ---------------- YARW
r = IX["YARW"]
r["call_reason"] = ("YB-101 (anti-TSHR antibody, GenSci-licensed) is in a Phase 2a/2b in Graves' (started Jun 2026, Fast Track); "
                    "Ph2a data 2H27. First-in-class but no efficacy data yet; cash $269M.")
drop_cat(r, "Anti-TSHR antibody Graves' disease Ph2a PoC data")
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("Anti-TSHR antibody Ph1 data"):
        e.update({"e": "GenSci Ph1 MAD data in thyroid eye disease (China)", "s": "2027-07-01", "lab": "2H27", "t": "2H27",
                  "src": S["YARW_10q"]})
r["odds_ev"] = [{"f": "regulator_agreed", "lr": 1.1, "why": "Fast Track designation in Graves' (May 20 2026)", "src": S["YARW_10q"]}]
r.pop("pos_override_why", None)
progs(r, ["YB-101 thyroid eye disease"], [
    {"name": "YB-101 thyroid eye disease", "stage": "Phase 1", "y": 6, "peak": 800e6, "pool_key": "ted",
     "basis": "TED ~200K US; GenSci Ph1 SAD/MAD in China (MAD 2H27); ~5% x ~$100K + EU, less GenSci royalty"},
])
r["inputs_reviewed"] = R

for t in ("ALKS", "AVBP", "CLDX", "DTIL", "GLUE", "IPSC", "LYEL", "NMRA", "PRAX", "SGMT", "TTRX", "YARW"):
    IX[t]["inputs_reviewed"] = R
json.dump(D, open(p, "w"), ensure_ascii=False)

# partner economics for leads (only this group's tickers)
pp = root / "data/partners.json"; P = json.load(open(pp))
P["AVBP"] = {"program": "Firmonertinib", "books_sales": "ArriVent (ex-Greater China)", "roy_out": 0.12,
             "src": "10-Q Q3 2026 (Nov 9 2026)", "date": "2026-11-09",
             "why": "ArriVent pays Allist royalties from high single digits to low-mid teens (~12%) plus up to $110M "
                    "clinical/regulatory milestones (not charged)."}
P["YARW"] = {"program": "YB-101 (GenSci098)", "books_sales": "Yarrow (ex-Greater China)", "roy_out": 0.13,
             "src": "10-Q Q3 2026 (Nov 13 2026)", "date": "2026-11-13",
             "why": "Yarrow pays GenSci tiered royalties from the low teens to the low-mid teens (~13%) plus up to $150M "
                    "of regulatory milestones."}
json.dump(P, open(pp, "w"), ensure_ascii=False, indent=1)

# thesis text that quoted superseded LYEL figures
tp = root / "data/theses.json"; T = json.load(open(tp))
th = T.get("theses", {}).get("LYEL")
if th:
    th["th_view"] = ("Long: ronde-cel (CD19/CD20 CAR-T) gave a 92% ORR and 79% CR in 75 3L+ large B-cell lymphoma patients in the "
                     "pivotal PiNACLE trial, with 71% of complete responses still ongoing at 12 months and BTD (ASH, Dec 2026).")
    json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-o14 patch applied: 12 names reviewed")
