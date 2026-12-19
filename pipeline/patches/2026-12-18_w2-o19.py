"""Dec 18 2026 wave 2 full review, group o19 (ANIK BEAM COGT ELDN HALO KARD MDGL NUVB PTCT SLGL UTHR).
Each name rebuilt from its Q3 2026 8-K exhibit / 10-Q (and the Dec 2026 8-Ks) before comparing with our inputs; only real,
sourced errors are changed; evidence for the odds framework recorded as odds_ev. Idempotent.
After applying, re-run scripts/odds_framework.py and scripts/build_pipeline_programs.py (judged programs replace default rows).

Biggest fixes
- PTCT: debt $2.84B -> $536M. The $2.31B 'liability for sale of future royalties' is Royalty Pharma's purchase of 100% of the
  Evrysdi royalty (10-Q Q3 2026); it is repaid only from those royalties, which we do not count as PTC's, so subtracting it
  charged PTC $2.3B for nothing. Lead rebuilt as Sephience (PKU) with the base business, votoplam (Novartis 40% US P&L share),
  ST-920 (Fabry BLA) and vatiquinone (FA, CRL) as separate programs; dead PTC596 default row suppressed.
- ANIK: lead was Hyalofast at $200M, but FDA found the Hyalofast PMA not approvable (Oct 2026); the US path is Cingal
  (three Ph3s, BE study enrolled, NDA before YE2027). Lead -> Cingal US; Hyalofast kept as a low-odds program.
- UTHR: 'ch14.18-UTC' (dinutuximab = Unituxin, marketed since 2015, $52M/q in sales already in the existing business) was
  valued as a Phase 3 pipeline asset at ~$1.2B; suppressed. Ralinepag judged (PDUFA Jun 2027, API supplier OAI).
- BEAM: risto-cel (sickle-cell BLA as early as YE2026) was not valued at all; added as a judged program.
- HALO: 'Testosterone enanthate' (Xyosted, already marketed) valued as a Phase 3 program; suppressed. rev_q $481M -> $493M.
- ELDN: efficacy text said tacrolimus had a higher efficacy-failure rate; BESTOW missed its eGFR superiority endpoint and the
  composite was 22% tegoprubart vs 17% tacrolimus.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
R = "2026-12-18"

SEC = {
    "ANIK": "https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/",
    "BEAM": "https://www.sec.gov/Archives/edgar/data/1745999/000119312526444454/",
    "COGT": "https://www.sec.gov/Archives/edgar/data/1622229/000119312526449926/",
    "ELDN": "https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/",
    "ELDN_1218": "https://www.sec.gov/Archives/edgar/data/1404281/000119312526501862/",
    "HALO": "https://www.sec.gov/Archives/edgar/data/1159036/000115903626000143/",
    "KARD": "https://www.sec.gov/Archives/edgar/data/2123613/000119312526456885/",
    "MDGL": "https://www.sec.gov/Archives/edgar/data/1157601/000162828026069093/",
    "NUVB": "https://www.sec.gov/Archives/edgar/data/1811063/000119312526447321/",
    "PTCT": "https://www.sec.gov/Archives/edgar/data/1070081/000110465926120200/",
    "PTCT_Q": "https://www.sec.gov/Archives/edgar/data/1070081/000110465926120223/tmb-20260930x10q.htm",
    "SLGL": "https://www.sec.gov/Archives/edgar/data/1684693/000117891326005420/",
    "UTHR": "https://www.sec.gov/Archives/edgar/data/1082554/000108255426000036/",
    "UTHR_Q": "https://www.sec.gov/Archives/edgar/data/1082554/000108255426000035/uthr-20260930.htm",
}
PM = "https://pubmed.ncbi.nlm.nih.gov/"


def set_prog(r, prog):
    """Insert or replace a judged program by name (idempotent)."""
    progs = [x for x in (r.get("programs") or []) if x.get("name") != prog["name"]]
    progs.append(prog)
    r["programs"] = progs


def suppress(r, name, why):
    set_prog(r, {"name": name, "peak": 0, "pos": 0, "kind": "pipeline", "note": why})


def drop_rows(r, pred):
    r["cat_sched"] = [e for e in (r.get("cat_sched") or []) if not pred(e)]


def add_row(r, row):
    cs = [e for e in (r.get("cat_sched") or []) if e.get("e") != row["e"]]
    cs.append(row); r["cat_sched"] = cs


# ---------------------------------------------------------------- ANIK
r = IX["ANIK"]
r["stage"] = "Phase 3 complete (Cingal: 3 Ph3s; bioequivalence study enrolled Sep 2026; NDA before YE2027)"
r["stage_full"] = ("Cingal: three Ph3s (13-01 beat saline at wk 26; 19-01 beat triamcinolone hexacetonide at wk 26, p=0.0406); "
                   "bioequivalence study fully enrolled Sep 2026, NDA before YE2027 after CMC work to file HA as a drug. "
                   "Hyalofast PMA found not approvable by FDA (Oct 2026). Cash $45.0M, no debt.")
r["drug"] = ("Cingal (single injection of cross-linked HA + triamcinolone hexacetonide) — US NDA path; marketed ex-US. "
             "Hyalofast cartilage scaffold: PMA not approvable (Oct 2026)")
r["moa"] = "Cross-linked hyaluronic acid viscosupplement plus a corticosteroid in one intra-articular injection"
r["indication"] = "Knee osteoarthritis pain (Cingal, US NDA)"
r["pool_key_fixed"] = "knee_oa"
r["net_price"] = 1500
r["peak_sales"] = 150e6
r["peak_basis"] = "Cingal US ~100K injections/yr x ~$1.5K net (judged; HA/steroid niche)"
r["yrs_appr"] = 2
r["efficacy"] = ("Cingal 13-01 Ph3: beat Monovisc at wk 1 and 3 and saline at wk 12 and 26 (p=0.0027); 19-01 Ph3: beat "
                 "triamcinolone hexacetonide at wk 26 (WOMAC pain, p=0.0406), satisfying FDA's combination rule. Hyalofast PMA "
                 "not approvable (Oct 2026), mainly on its clinical data.")
r["odds_ev"] = [
    {"f": "pivotal_positive", "why": "13-01 beat saline (wk26 p=0.0027) and 19-01 beat the steroid alone (wk26 p=0.0406)",
     "src": "https://ir.anika.com/2022-11-01-Anikas-Cingal-R-Successfully-Achieves-Primary-Endpoint-in-Third-Phase-III-Study?asPDF=1"},
    {"f": "cmc_risk", "why": "NDA waits on a bioequivalence study and CMC work to file HA as a drug (Q3 2026 release)",
     "src": SEC["ANIK"]},
]
set_prog(r, {"name": "Hyalofast (HA cartilage scaffold, US PMA)", "kind": "pipeline", "stage": "Phase 3", "y": 5,
             "peak": 100e6, "pos": 0.1, "modality": "Device & other",
             "note": "PMA not approvable Oct 2026 (clinical data); new evidence needed; ~20K procedures x $5K (judged)",
             "odds_ev": [{"f": "prior_failure_same_drug", "lr": 0.4,
                          "why": "FDA: PMA not approvable, primarily on the clinical data submitted (Oct 2026)",
                          "src": SEC["ANIK"]}]})
drop_rows(r, lambda e: e.get("e") in ("Cingal (HA", "steroid) US regulatory path (knee OA)"))
add_row(r, {"t": "Oct '26", "e": "Hyalofast PMA FDA decision", "s": "2026-10-01", "d": "2026-10-31", "lab": "Oct '26", "p": 3,
            "st": "done", "out": "Not approvable (clinical data); Anika assessing options", "dd": "2026-11-06",
            "src": "Q3 2026 release Nov 6 2026"})
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("Cingal bioequivalence study completion"):
        e["e"] = "Cingal NDA submission (before YE2027, after bioequivalence study + CMC)"
r["catalyst"] = "Cingal NDA submission before YE2027 (bioequivalence study enrolled Sep 2026)"
r["call_reason"] = ("Cingal has three Ph3s (beat saline and the steroid alone) and an NDA due before YE2027; Hyalofast's PMA was "
                    "found not approvable in Oct 2026. The core HA business grows 6-10% with 15-17% adj. EBITDA margins.")
r["val_note"] = ("Lead is now Cingal US (peak ~$150M, NDA by YE2027); Hyalofast kept at low odds after the PMA rejection; "
                 "core HA business ~$18M/yr of profit.")
r["inputs_reviewed"] = R
TH["theses"].setdefault("ANIK", {})
TH["theses"]["ANIK"]["th_view"] = ("Cingal has three positive Ph3s for knee OA pain (beat saline and triamcinolone), while the "
                                   "core HA business grows 6-10%.")
TH["theses"]["ANIK"]["th_cat"] = ("Cingal NDA before YE2027 after the bioequivalence study. We would cut if FDA asks for another "
                                  "efficacy trial; Hyalofast needs new evidence after the Oct 2026 PMA rejection.")

# ---------------------------------------------------------------- BEAM
r = IX["BEAM"]
r["peak_basis"] = "~1.7K treated/yr x ~$1.5M net; one-time edit for severe AATD (judged)"
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "Ph1/2 dose escalation (n=29) and the pivotal cohort are open-label, single-arm",
     "src": SEC["BEAM"]},
    {"f": "surrogate_risk", "lr": 0.9, "why": "accelerated path on serum AAT; augmentation therapy is approved on AAT levels",
     "src": SEC["BEAM"]},
]
set_prog(r, {"name": "Risto-cel (BEAM-101, sickle cell disease)", "kind": "pipeline", "stage": "Phase 3", "y": 2,
             "peak": 400e6, "pos": 0.6, "modality": "Gene therapy & editing", "ta": "Blood",
             "note": "BLA as early as YE2026 (Q3 2026 release); ~150 pts/yr US+EU x ~$2.5M one-time (judged; Casgevy uptake slow)",
             "odds_ev": [{"f": "mechanism_validated", "why": "HbF induction by editing validated: exa-cel (Casgevy) approved for SCD Dec 2023",
                          "src": "https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease"}]})
for e in r.get("cat_sched") or []:
    if e.get("e") == "BEAM-302 (AATD) data" and e.get("st") != "done":
        e.update({"st": "done", "out": "Updated Ph1/2 data at ERS (Sep 2026): durable AAT rise, Z-AAT down; up to 18 mo",
                  "dd": "2026-09-30", "src": "Q3 2026 release Nov 3 2026"}); e.pop("note", None)
r["call_reason"] = ("Two base-editing assets with human data: BEAM-302 lifted total AAT to 12.4 µM at 60 mg (above the 11 µM "
                    "protective level), pivotal cohort dosing completes 1H27; risto-cel's sickle-cell BLA is due as early as YE2026.")
r["inputs_reviewed"] = R
TH["theses"].setdefault("BEAM", {})
TH["theses"]["BEAM"]["th_view"] = ("Two base-editing assets with human data. BEAM-302 lifted total AAT to 12.4 µM at 60 mg in 29 "
                                   "AATD patients, above the 11 µM protective level, and risto-cel is on track for a sickle-cell "
                                   "BLA as early as YE2026.")

# ---------------------------------------------------------------- COGT
r = IX["COGT"]
r["peak_basis"] = "SM (NonAdv+Adv) + GIST: ~15K pts US+EU x ~$150K blended net (judged)"
r["odds_ev"] = [
    {"f": "mechanism_validated", "why": "KIT D816V inhibition validated in SM: avapritinib approved (PIONEER, EXPLORER)",
     "src": PM + "41690487/"},
    {"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "PEAK Ph3 (GIST + sunitinib) positive; GIST label granted Nov 2026",
     "src": SEC["COGT"]},
]
r["catalyst"] = "NonAdvSM PDUFA Dec 30 2026; AdvSM PDUFA Jun 29 2027 (GIST approved Nov 2026)"
for e in r.get("cat_sched") or []:
    if e.get("k") == 1 and e.get("e", "").startswith("Sequential PDUFAs"):
        e["e"] = "NonAdvSM PDUFA Dec 30 2026 (SUMMIT p=0.0002); AdvSM PDUFA Jun 29 2027"
r["call_reason"] = ("GIST label granted Nov 2026; NonAdvSM PDUFA Dec 30 (SUMMIT -24.3 vs -15.4 TSS, p=0.0002) and AdvSM "
                    "Jun 29 2027; cash $791M funds operations into late 2028.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- ELDN
r = IX["ELDN"]
r["efficacy"] = ("Ph2 BESTOW (kidney transplant, vs tacrolimus): missed 12-month eGFR superiority (69 vs 66 mL/min); efficacy "
                 "failure (BPAR, graft loss, death) 22% vs 17%. Extension: eGFR 71 vs 58 at month 24 (significant at 18-24 mo), no "
                 "BPAR after month 6 vs 7 on tacrolimus. Ph3 LEGACY (~600 pts, 52-wk non-inferiority on that composite) to start "
                 "Q4 2026. Islet transplant: 16/16 insulin independent (investigator studies).")
r["odds_ev"] = [
    {"f": "small_effect", "why": "BESTOW missed 12-mo eGFR superiority (69 vs 66); efficacy failure 22% vs 17% on tacrolimus",
     "src": "https://www.clinicaltrialsarena.com/news/eledon-pharmaceuticals-tegoprubart-kidney-transplant-rejection-phase-ii/"},
    {"f": "mechanism_validated", "lr": 1.3, "why": "costimulation blockade approved in kidney transplant (belatacept)",
     "src": PM + "39882641/"},
    {"f": "financing_risk", "lr": 0.8, "why": "$69.7M cash, runway into Q2 2027, against a ~600-patient Ph3",
     "src": SEC["ELDN"]},
]
add_row(r, {"t": "Dec '26", "e": "Breakthrough T1D funding for the islet transplant registrational plan", "s": "2026-12-17",
            "d": "2026-12-17", "lab": "Dec 17", "p": 1, "st": "done",
            "out": "Up to $20M ($2M upfront); Eledon pays up to $80M only on approval and sales thresholds; ATM terminated",
            "dd": "2026-12-18", "src": SEC["ELDN_1218"]})
r["call_reason"] = ("BESTOW missed 12-month eGFR superiority (69 vs 66) with a 22% vs 17% efficacy-failure composite, but eGFR "
                    "separated by month 24 (71 vs 58) with no BPAR after month 6. The ~600-patient Ph3 starts with $69.7M of cash "
                    "(runway Q2 2027), so financing comes first; islet transplant (16/16 insulin independent) is optionality.")
r["val_note"] = ("Odds from the framework: Ph2 base, small effect in BESTOW, costimulation blockade validated (belatacept), "
                 "financing risk; peak $600M.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- HALO
r = IX["HALO"]
r["rev_q"] = 493.0e6
suppress(r, "Testosterone enanthate", "Xyosted (SC testosterone enanthate) is already marketed (in the device royalties program); "
         "not a pipeline asset")
r["pos_comm_why"] = ("FY26 guide $1.86-1.925B revenue, royalties $1.235-1.255B (+42-45%); $2.6B needs ~7%/yr growth to "
                     "2032 while Keytruda Qlex/MDASE litigation and rHuPH20 expiries play out")
for e in r.get("cat_sched") or []:
    if e.get("e") == "Partner SC launches; new ENHANZE deals" and e.get("st") != "done":
        e.update({"st": "done", "out": "argenx, J&J, Incyte expanded; Dutch court enjoined Keytruda Qlex on an MDASE patent (Oct)",
                  "dd": "2026-11-05", "src": "Q3 2026 release Nov 5 2026"}); e.pop("note", None)
add_row(r, {"t": "Feb '27", "e": "FY2026 results and 2027 guidance", "k": 1, "s": "2027-02-01", "d": "2027-02-28",
            "lab": "Feb '27", "p": 2, "st": "up"})
r["catalyst"] = "FY2026 results + 2027 guidance (Feb 2027); Merck Keytruda Qlex MDASE patent litigation"
r["call_reason"] = ("Q3 revenue $493M (+39%), royalties $341M (+44%); FY26 guide raised to $1.86-1.925B. Royalty compounder "
                    "with patents into the 2030s; the Merck MDASE litigation is the swing factor.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- KARD
r = IX["KARD"]
r["odds_ev"] = [
    {"f": "single_arm_only", "why": "Ph2a open-label, baseline-controlled (n=41): LVEF +8.8 MYH7, +5.9 TTN; no placebo",
     "src": PM + "41217321/"},
    {"f": "class_failure", "lr": 0.7, "why": "myosin activator omecamtiv: GALACTIC-HF only HR 0.92 in HFrEF; not approved",
     "src": PM + "33185990/"},
    {"f": "biomarker_selected", "lr": 1.3, "why": "genotype-enriched (MYH7/TTN cohort), where the Ph2a effect was largest",
     "src": PM + "41217321/"},
]
drop_rows(r, lambda e: e.get("e") == "Danicamtiv Ph2 DCM functional data")  # superseded: KINSHIP Ph2b topline 2Q27
set_prog(r, {"name": "Tonlamarsen (AGT antisense, acute severe hypertension)", "kind": "pipeline", "stage": "Phase 2", "y": 5,
             "peak": 700e6, "pos": 0.2, "modality": "RNA (siRNA/antisense)",
             "note": "Ph2 KARDINAL-ASH (not Ph2/3), topline 2H27; Ionis milestones up to $375M + royalties (10-Q)",
             "odds_ev": [{"f": "mechanism_validated", "lr": 1.3, "why": "hepatic AGT knockdown lowers BP (zilebesiran KARDIA-1 RCT)",
                          "src": PM + "38363577/"}]})
r["call_reason"] = ("KINSHIP-DCM Ph2b topline 2Q27 is the first placebo-controlled DCM readout; Ph2a was open-label (LVEF +8.8 "
                    "MYH7). Ataciguat and tonlamarsen read out 2H27; $591M cash.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- MDGL
r = IX["MDGL"]
r["peak_basis"] = "~110K pts on drug US+EU x $47K net; >530K diagnosed F2-F3 addressable in US"
r["pos_comm_why"] = ("Q3 $431M (+50% y/y), 55,850 patients, first profit; ~$1.7B run-rate is a third of $5.2B in year 3; "
                     "GLP-1s (Wegovy MASH) and FGF21s cap share")
for x in r.get("programs") or []:
    if x.get("name", "").startswith("Rezdiffra in compensated cirrhosis"):
        x["stage"] = "Phase 3"
        x["odds_ev"] = [
            {"f": "same_molecule_ph3_elsewhere", "why": "MAESTRO-NASH Ph3 positive in F2-F3; approved US and EU",
             "src": SEC["MDGL"]},
            {"f": "class_failure", "lr": 0.6, "why": "MASH cirrhosis Ph3s have failed (selonsertib STELLAR-4)",
             "src": PM + "32147362/"},
        ]
        x["note"] = "MAESTRO-NASH OUTCOMES (F4c) data late 2027; MAESTRO-CSPH start 1H27"
drop_rows(r, lambda e: e.get("e") == "Rezdiffra F4c MASH-cirrhosis (OUTCOMES) + ex-US launch")  # OUTCOMES is YE27 (row kept)
r["call_reason"] = ("Rezdiffra Q3 sales $431.3M (+50% y/y), 55,850+ patients and a first profitable quarter (9-month $1.1B); "
                    "F4c outcomes data late 2027. GLP-1 competition in MASH is the swing risk on peak.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- NUVB
r = IX["NUVB"]
r["pos_comm"] = 0.5
r["pos_comm_why"] = ("Q3 $27.5M (+18% q/q, ~160 starts/q, 65% first line) = ~$110M/yr vs $800M peak; long DOR builds the "
                     "base but repotrectinib competes")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- PTCT
r = IX["PTCT"]
r["drug"] = ("Sephience (sepiapterin, PKU) — launched Jul 2025; plus votoplam (HD, Novartis), ST-920 (Fabry gene therapy, BLA) "
             "and vatiquinone (FA, CRL)")
r["moa"] = "Sephience: oral sepiapterin (BH4 precursor) that raises PAH activity and lowers blood Phe"
r["indication"] = "Phenylketonuria (Sephience); Huntington's (votoplam), Fabry (ST-920), Friedreich ataxia (vatiquinone)"
r["ta"] = "Metabolic"
r["peak_sales"] = 1.5e9
r["peak_basis"] = "Sephience PKU ~5K pts worldwide x ~$300K blended net; Q3 $182M on >2K pts"
r["pos_comm"] = 0.85
r["pos_comm_why"] = "Q3 Sephience $182M (+20% q/q, >2K pts) = ~$730M/yr, half of the $1.5B peak one year after launch"
r["rev_other_q"] = 94.0e6
r["debt"] = 536.3e6
r["debt_note"] = ("Total debt $536.3M (converts, 10-Q Sep 30 2026). The $2.31B liability for sale of future royalties is "
                  "excluded: Royalty Pharma owns 100% of the Evrysdi royalty that repays it, which we do not count either")
set_prog(r, {"name": "Base business (Translarna, Emflaza, Kebilidi)", "kind": "marketed", "royalty": True, "peak": 120e6,
             "pos": 1.0, "yrs_left": 5,
             "note": "~$94M/q of sales (Q3 incl. a Russian order); Translarna EU authorisation not renewed, Emflaza generic: "
                     "~$120M/yr contribution on average over 5 yrs (judged)"})
set_prog(r, {"name": "Votoplam (Huntington's, Novartis)", "kind": "pipeline", "stage": "Phase 3", "y": 4, "peak": 1.8e9,
             "pos": 0.4, "ta": "Neurodegeneration",
             "note": "Ph3 INVEST-HD enrolling (~770); FDA Type C on accelerated path Q1 2027; HD ~41K US / 40K EU5 (pool table)",
             "partner": {"terr": 0.6, "split": 0.4, "roy_in": 0.15, "milestones": 600e6, "dev_share": 0, "books_sales": "Novartis",
                         "src": SEC["PTCT_Q"],
                         "why": "Novartis: 40% of US P&L to PTC, tiered double-digit ex-US royalties (~15%), up to $1.9B "
                                "milestones (~$600M counted)"},
             "odds_ev": [
                 {"f": "rct_ph2_positive", "lr": 1.3, "why": "PIVOT-HD: placebo-controlled HTT lowering; clinical slowing vs natural history only",
                  "src": SEC["PTCT_Q"]},
                 {"f": "class_failure", "lr": 0.6, "why": "HTT lowering failed in Ph3: tominersen GENERATION HD1 stopped",
                  "src": PM + "38055260/"}]})
set_prog(r, {"name": "ST-920 (isaralgagene civaparvovec, Fabry)", "kind": "pipeline", "stage": "Phase 3", "y": 1, "peak": 350e6,
             "pos": 0.6, "modality": "Gene therapy & editing", "ta": "Metabolic",
             "note": "Rolling BLA (completion guided Q4 2026, not yet accepted) on Ph1/2 STAAR; accelerated approval 2027; $100M owed to Sangamo on approvals; "
                     "~120 pts/yr x ~$3M one-time (judged)",
             "odds_ev": [
                 {"f": "single_arm_only", "why": "BLA rests on the open-label Ph1/2 STAAR study", "src": SEC["PTCT_Q"]},
                 {"f": "surrogate_risk", "why": "seeking accelerated approval on a surrogate, full approval later", "src": SEC["PTCT_Q"]}]})
set_prog(r, {"name": "Vatiquinone (Friedreich ataxia)", "kind": "pipeline", "stage": "Phase 3", "y": 3, "peak": 250e6,
             "pos": 0.2, "ta": "Neurodegeneration",
             "note": "CRL Aug 2025; PROVE-FA (~120 pts, open-label vs natural history) began Q3 2026; Skyclarys is approved",
             "odds_ev": [
                 {"f": "prior_failure_same_drug", "why": "CRL Aug 2025: substantial evidence of efficacy not shown", "src": SEC["PTCT_Q"]},
                 {"f": "single_arm_only", "why": "PROVE-FA is open-label against a natural-history control", "src": SEC["PTCT"]}]})
suppress(r, "PTC596", "unesbulin: not on PTC's pipeline in the Q3 2026 release (PTC844, PTC612, PTC303 listed); stale registry row")
for e in r.get("cat_sched") or []:
    if e.get("e") == "Sephience (PKU) revenue ramp + votoplam HD data" and e.get("st") != "done":
        e.update({"st": "done", "out": "Sephience Q3 $181.9M (+20% q/q); votoplam FDA Type C moved to Q1 2027",
                  "dd": "2026-10-29", "src": "Q3 2026 release Oct 29 2026"}); e.pop("note", None)
add_row(r, {"t": "1Q27", "e": "Votoplam FDA Type C meeting (accelerated approval path)", "s": "2027-01-01", "d": "2027-03-31",
            "lab": "1Q27", "p": 3, "st": "up", "src": "Q3 2026 release Oct 29 2026"})
r["catalyst"] = "ST-920 Fabry BLA completion (Q4 2026); votoplam FDA Type C (Q1 2027); Sephience ramp"
r["call_reason"] = ("Q3 revenue $357.8M (Sephience $181.9M, +20% q/q) and FY26 guidance of $1.29-1.32B are a real base; "
                    "votoplam (40% of US P&L with Novartis) and ST-920 (Fabry BLA) are the options.")
r["val_note"] = ("Lead = Sephience; base products, votoplam, ST-920 and vatiquinone valued separately. Debt excludes the $2.3B "
                 "Royalty Pharma liability tied to the sold Evrysdi royalty.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- SLGL
r = IX["SLGL"]
r["peak_basis"] = "~11K US Gorlin pts; ~3K on chronic gel x ~$55K net + small ex-US (judged)"
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 4, "why": "single Ph3 met primary (-53% new facial BCCs, p=0.0135); key secondary missed",
     "src": SEC["SLGL"]},
]
r["call_reason"] = ("The Gorlin Ph3 met its primary (-53% new facial BCCs, p=0.0135) but missed the key secondary (p=0.15); "
                    "at {cap} the cap is well ahead of a ~$180M orphan peak. NDA Q2 2027.")
r["val_note"] = ("Peak: ~11K US Gorlin patients, ~3K treated with a chronic gel at ~$55K net = ~$165M US + small ex-US -> "
                 "~$180M. Odds: one positive Ph3 with a missed key secondary.")
r["inputs_reviewed"] = R

# ---------------------------------------------------------------- UTHR
r = IX["UTHR"]
r["odds_ev"] = [
    {"f": "rct_replicated", "why": "TETON-1 and TETON-2 both met FVC at wk 52 (pooled +111.8 mL); NEJM 2026", "src": SEC["UTHR_Q"]},
]
suppress(r, "ch14.18-UTC", "dinutuximab = Unituxin, marketed since 2015 ($52M in Q3 2026 sales, already in the existing business)")
set_prog(r, {"name": "APD811 (ralinepag, PAH)", "kind": "pipeline", "stage": "Filed", "y": 1, "peak": 600e6, "pos": 0.8,
             "ta": "Lung",
             "note": "NDA filed Jun 2026, action Jun 2027 after positive ADVANCE OUTCOMES; Uptravi generic as soon as 2027; "
                     "cannibalises Orenitram; ~$600M peak (judged)",
             "odds_ev": [
                 {"f": "mechanism_validated", "lr": 1.5, "why": "IP-receptor agonists approved in PAH (selexipag, treprostinil)",
                  "src": SEC["UTHR_Q"]},
                 {"f": "cmc_risk", "lr": 0.7, "why": "sole API supplier ScinoPharm classified OAI by FDA; CRL risk (10-Q)",
                  "src": SEC["UTHR_Q"]}]})
for e in r.get("cat_sched") or []:
    if e.get("e") == "Tyvaso IPF sNDA (TETON) + ralinepag PAH" and e.get("st") != "done":
        e.update({"st": "done", "out": "IPF sNDA filed Jun 2026, accepted Sep 2026 (goal Apr 26 2027); ralinepag NDA filed Jun 2026",
                  "dd": "2026-09-30", "src": "10-Q Q3 2026"}); e.pop("chk", None)
    if e.get("k") == 1 and "FDA action on Tyvaso IPF" in e.get("e", ""):
        e.update({"s": "2027-04-26", "d": "2027-04-26", "lab": "Apr 26 '27", "e": "FDA action on Tyvaso IPF sNDA (goal Apr 26 2027)"})
add_row(r, {"t": "Jun '27", "e": "Ralinepag PAH NDA action (API supplier OAI)", "s": "2027-06-01", "d": "2027-06-30",
            "lab": "Jun '27", "p": 3, "st": "up", "src": "10-Q Q3 2026"})
r["catalyst"] = "FDA action on Tyvaso IPF sNDA (goal Apr 26 2027); ralinepag NDA (Jun 2027)"
r["call_reason"] = ("Tyvaso IPF has two positive Ph3s (TETON-1/2, +111.8 mL FVC pooled) and an Apr 26 2027 goal date; ralinepag's "
                    "Jun 2027 action carries an API-supplier risk. Q3 revenue $832.5M (+4%) with competitive pressure on Tyvaso.")
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(TH, open(pt, "w"), indent=1, ensure_ascii=False)
print("o19 patch applied")
