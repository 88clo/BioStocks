"""Dec 18 2026 wave 2, group o23 full review (APMD BLTE CPIX ENTX HUMA KROS MGNX ODTX PYXS SPRO VERA). Each name rebuilt
from its Q3 2026 earnings 8-K/6-K, the 10-Q XBRL balance sheet and any later 8-K, then compared with our inputs; only real,
sourced errors are changed. Evidence for the odds framework (odds_ev) recorded for every unapproved lead and judged program;
approved leads (HUMA, VERA) carry pos_comm with pos_comm_why. Idempotent: every write is an assignment or a keyed upsert.
After applying, run scripts/odds_framework.py so pos := pos_fw for the names with recorded evidence.

Material fixes:
- BLTE: FDA extended the tinlarebant review by three months on Nov 20 (major amendment): PDUFA is May 12 2027, not Feb 12.
- KROS: elritercept (Takeda, three Ph3s: RENEW, ELRiSE MDS, ELRiSE MF) was not valued at all; added as a partnered program
  (tiered low-double-digit to high-teen royalties, ~14.5%; $40M dev + half of $280M commercial milestones). Cash +$20M:
  the ELRiSE MF milestone was a receivable at Sep 30 (AR $20.0M) and was received in November.
- MGNX: the Sagard ZYNYZ royalty liability (~$174M) was counted as debt while the ZYNYZ royalty that services it was not
  valued; added the royalty stream (Q3 $8.6M). MGC026 pool moved to HNSCC and peak re-based ($133M implied ~700 patients).
- SPRO: stage text 'Preclinical / Ph2-ready' sent SP001 to the preclinical base rate although Innovent completed Phase 1
  (HV + Sjogren's Ph1b); GSK owes the $50.8M first-commercial-sale milestone (Dec 18 8-K), now a one-off stream (it repays
  the HCRx note that stays in debt).
- VERA: cash $384M -> $459M and debt $75M -> $150M (late-October $75M draw, Q3 release pro forma); launch odds were unset.
- CPIX: Ph3 plan dropped for a rolling NDA on FIGHT DMD (pre-NDA meeting); peak_basis said $0.8B and named sold brands.
- ENTX: Ph3 is ~900 women (2:1), not ~750 (ASBMR design, Q3 release); EB612 has no 2027 data (Ph1 SAD starts 2027).
- APMD: SynAIRgy published (AJRCCM 2026): AHI -4.0/h vs placebo (44% vs 18%), 21.2% vs 3.1% AE discontinuation.
- PYXS: monotherapy updated Oct 14 cutoff (cORR 39%, mDOR 9.2 mo, mPFS 6.7 mo); 1L combo continues in HPV+ only.
- HUMA: val_note said 35% launch odds vs pos_comm 15%; duplicate sBLA rows merged (no filing announced as of Dec 18).
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; TH = json.load(open(pt))
R = "2026-12-18"


def cat_upsert(r, key, row):
    """Replace the first cat_sched row whose 'e' starts with key (or with the new row's own text), else append."""
    cs = r.get("cat_sched") or []
    for i, e in enumerate(cs):
        if str(e.get("e", "")).startswith(key) or e.get("e") == row["e"]:
            cs[i] = row; break
    else:
        cs.append(row)
    r["cat_sched"] = cs


def cat_drop(r, key):
    r["cat_sched"] = [e for e in (r.get("cat_sched") or []) if not str(e.get("e", "")).startswith(key)]


def prog_upsert(r, row):
    ps = [x for x in (r.get("programs") or []) if x.get("name") != row["name"]]
    ps.append(row); r["programs"] = ps


SYN = "https://doi.org/10.1093/ajrccm/aamag215"

# ---------------- APMD ----------------
r = IX["APMD"]
r["odds_ev"] = [
    {"f": "small_effect", "lr": 0.8, "why": "SynAIRgy: AHI -4.0/h vs placebo (44% vs 18% fall); fatigue PRO not significant", "src": SYN},
    {"f": "safety_signal", "lr": 0.85, "why": "21.2% vs 3.1% stopped for AEs (dry mouth, nausea, insomnia, urinary hesitation)", "src": SYN},
]
r["peak_basis"] = "~120K US+EU patients (CPAP-intolerant, 21% AE dropout) x ~$4K net = $500M"
r["call_reason"] = ("AD109 would be the first pill for obstructive sleep apnea: two positive Ph3s and a Feb 28 2027 PDUFA, but a "
                    "modest effect (SynAIRgy AHI -4.0 events/h vs placebo, 44% vs 18%) and 21% stopping for side effects.")
r["val_note"] = ("Peak $500M: ~120K patients at ~$4K net, because the effect is modest (-4 AHI events/h vs placebo) and 21% "
                 "stopped for side effects. Approval odds come from the framework (filed, two positive Ph3s, discounted for "
                 "effect size and tolerability). Cash of $352M is guided into Q2 2028.")
r["eff_short"] = ("Ph3 SynAIRgy (n=646, AJRCCM 2026): AHI -4.0 events/h vs placebo at W26 (44.1% vs 17.6%, p<0.0001); 21% "
                  "stopped for AEs. Ph3 LunAIRo (n=660) also positive.")
r["inputs_reviewed"] = R
t = TH["theses"].get("APMD")
if t:
    t["th_view"] = r["call_reason"]

# ---------------- BLTE ----------------
r = IX["BLTE"]
B1120 = "https://www.sec.gov/Archives/edgar/data/1889109/000110465926130425/tm2630348d1_ex99-1.htm"
B1112 = "https://www.sec.gov/Archives/edgar/data/1889109/000110465926125573/tm2629321d1_ex99-1.htm"
r["catalyst"] = "FDA PDUFA action May 12 2027 (Stargardt NDA; extended 3 months on Nov 20 2026)"
cat_upsert(r, "FDA PDUFA action", {"t": "May 12 2027", "e": "FDA PDUFA action May 12 2027 (Stargardt NDA; review extended 3 months Nov 20)",
                                   "k": 1, "s": "2027-05-12", "d": "2027-05-12", "lab": "May 12 '27", "p": 5, "st": "up", "src": B1120})
cat_upsert(r, "Dry AMD program", {"t": "Undated", "e": "PHOENIX geographic-atrophy Ph3 interim analysis (n=530 enrolled; timing not given)",
                                  "st": "und", "src": B1112})
r["odds_ev"] = [{"f": "surrogate_risk", "lr": 0.9, "why": "Approval rests on lesion growth on autofluorescence (36% slower); no visual benefit shown",
                 "src": B1112}]
r["peak_basis"] = "Stargardt ~65K US+EU5 (pool), first therapy; ~12K treated x ~$120K net = $1.4B"
r["call_reason"] = ("First-ever Stargardt candidate (36% slower lesion growth, p=0.0033): FDA extended the review by three months "
                    "on Nov 20, so the PDUFA is May 12 2027 (no AdCom); proposed labeling expected by Apr 12 if no major deficiencies.")
r["val_note"] = ("Split: Stargardt is filed (DRAGON 36% slower lesion growth, p=0.0033; PDUFA May 12 2027 after a 3-month "
                 "extension) at framework odds, discounted for an anatomical endpoint with no visual benefit yet. Geographic "
                 "atrophy (PHOENIX Ph3, n=530) is a separate program: same molecule won in Stargardt, but oral visual-cycle "
                 "drugs failed in GA (emixustat, fenretinide).")
for x in r.get("programs") or []:
    if str(x.get("name", "")).startswith("Tinlarebant in geographic atrophy"):
        x["name"] = "Tinlarebant in geographic atrophy (PHOENIX Ph3, n=530, interim analysis planned)"
        x["stage"] = "Phase 3"
        x["prevalence"] = 3000000  # GA is not a rare disease (the lead's Stargardt prevalence must not apply)
        x["odds_ev"] = [
            {"f": "same_molecule_ph3_elsewhere", "lr": 1.4, "why": "Tinlarebant met its Stargardt Ph3 (DRAGON, lesion growth -36%); GA is a different, older population", "src": B1112},
            {"f": "class_failure", "why": "Emixustat (visual cycle, Ph2b/3 n=508) and fenretinide (RBP4, n=246) did not slow GA growth",
             "src": "https://pubmed.ncbi.nlm.nih.gov/29716784/ ; https://pubmed.ncbi.nlm.nih.gov/23023528/"},
        ]
        x["basis"] = "GA ~3M US+EU5; oral option vs monthly/bimonthly injections; ~5% share x ~$15K = ~$2.5B"
r["inputs_reviewed"] = R

# ---------------- CPIX ----------------
r = IX["CPIX"]
C3 = "https://www.sec.gov/Archives/edgar/data/1087294/000108729426000076/a2026q3-ex991er.htm"
r["stage"] = "Phase 2 (complete; rolling NDA planned on FIGHT DMD)"
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "lr": 1.4, "why": "FIGHT DMD (n=41): LVEF +5.4 pts vs placebo pooled with matched natural history, p=0.002", "src": C3},
    {"f": "regulator_agreed", "why": "Pre-NDA meeting held; FDA granted rolling review for an NDA without further trials", "src": C3},
    {"f": "surrogate_risk", "why": "LVEF is a surrogate; no outcome data in DMD cardiomyopathy", "src": C3},
]
r["peak_basis"] = "DMD ~32K US+EU5; ~half of cardiomyopathy age; ~30% share -> ~4.8K x ~$75K = $360M"
r["catalyst"] = "Rolling NDA submission for ifetroban in DMD cardiomyopathy (pre-NDA held; FDA granted rolling review; no date guided)"
cat_upsert(r, "Rolling NDA submission", {"t": "Undated", "e": "Rolling NDA submission for ifetroban in DMD cardiomyopathy (pre-NDA held; FDA granted rolling review; no date guided)",
                                         "k": 1, "st": "und", "src": C3})
r["call_reason"] = ("Commercial brands sold to Apotex ($100M, Jul 1), so ifetroban is the whole story: after a pre-NDA meeting "
                    "Cumberland will file a rolling NDA on the Ph2 FIGHT DMD trial (LVEF +5.4 pts, p=0.002, vs placebo plus "
                    "natural history) without a Ph3; the risk is FDA asking for one.")
r["val_note"] = ("Peak $360M: ~4.8K US+EU patients with DMD cardiomyopathy at ~$75K blended. Odds are a Ph2 base lifted by the "
                 "positive LVEF result and FDA's rolling review, and cut for the surrogate endpoint and natural-history "
                 "comparator. Cash $80.6M, no debt.")
r["inputs_reviewed"] = R

# ---------------- ENTX ----------------
r = IX["ENTX"]
E3 = "https://www.sec.gov/Archives/edgar/data/1638097/000117891326005056/exhibit_99-1.htm"
r["odds_ev"] = [
    {"f": "mechanism_validated", "lr": 1.5, "why": "Same peptide as approved teriparatide (Forteo); oral delivery is the open question", "src": E3},
    {"f": "rct_ph2_positive", "why": "Placebo-controlled Ph2 (n=161, 6 months) showed dose-related BMD gains", "src": E3},
    {"f": "regulator_agreed", "why": "FDA accepted one Ph3 on 12-month total-hip BMD plus a Forteo bridge (505(b)(2))", "src": E3},
]
r["stage_full"] = "Phase 2 complete (n=161); FDA-accepted single Ph3 (~900 women, 2:1, total-hip BMD at 12 months), first site late 2026; topline 2H 2028; funded into 2030"
r["call_reason"] = ("FDA accepted a single Ph3 on 12-month total-hip BMD (~900 women, 2:1 vs placebo, topline 2H 2028) for the "
                    "first oral anabolic; $266M of cash funds it through the NDA.")
r["val_note"] = ("Peak $800M: ~67K patients at ~$12K net, a share of the anabolic market (Forteo peaked ~$1.6B) that an oral "
                 "could widen. Odds: Ph2 base lifted by the approved molecule, a positive Ph2 and FDA agreement on the Ph3 "
                 "design; the risk is oral bioavailability giving a smaller hip-BMD gain than injection.")
cat_drop(r, "EB613 (oral PTH) Ph3 initiation")
cat_upsert(r, "EB612 hypoparathyroidism", {"t": "2027", "e": "EB612 hypoparathyroidism Ph1 SAD start (with OPKO)", "s": "2027-01-01",
                                           "d": "2027-12-31", "lab": "2027", "p": 1, "st": "up", "src": E3})
r["inputs_reviewed"] = R

# ---------------- HUMA ----------------
r = IX["HUMA"]
H3 = "https://www.sec.gov/Archives/edgar/data/1818382/000119312526454402/huma-ex99_1.htm"
cat_drop(r, "ATEV dialysis-access sBLA filing")
cat_upsert(r, "Dialysis-access sBLA filing", {"t": "", "e": "Dialysis-access sBLA filing (guided Nov 2026; no filing announced as of Dec 18)",
                                              "k": 1, "s": "2026-11-01", "d": "2026-12-31", "lab": "Nov-Dec '26", "p": 4, "st": "late", "src": H3})
r["pos_comm_why"] = ("Symvess trauma sales $1.0M in Q3 (Q4 guided >=$2M); a $500M peak needs the dialysis sBLA (not yet filed) "
                     "and payer uptake of a ~$20K graft")
r["call_reason"] = ("ATEV beat fistula on catheter-free days (220 vs 129) in women on dialysis; a dialysis sBLA (guided for "
                    "November, not yet announced) would open a far larger market than trauma, where Symvess sold $1.0M in Q3.")
r["val_note"] = ("Launch odds 15%: Symvess trauma sales run at ~$4-8M a year; our $500M peak needs the dialysis-access label "
                 "and reimbursement for a premium graft. Cash $64.9M against ~$15M quarterly burn.")
r["inputs_reviewed"] = R
t = TH["theses"].get("HUMA")
if t:
    t["th_view"] = r["call_reason"]
    t["th_cat"] = "Dialysis-access sBLA filing (guided Nov 2026). We would cut if Q4 Symvess sales miss the >=$2M guide or the filing slips."

# ---------------- KROS ----------------
r = IX["KROS"]
K3 = "https://www.sec.gov/Archives/edgar/data/1664710/000166471026000065/exhibit991q32026.htm"
KP = "https://www.sec.gov/Archives/edgar/data/1664710/000166471026000067/keros-corporatepresentat.htm"
K16 = "https://www.sec.gov/Archives/edgar/data/1664710/000166471026000072/exhibit991111626pr.htm"
r["cash"] = 279.5e6
r["cash_note"] = "$259.5M at Sep 30 + $20M Takeda ELRiSE MF milestone (receivable at Sep 30, received Nov; Nov 16 release)"
r["odds_ev"] = [{"f": "class_failure", "why": "Myostatin blockers missed function endpoints in DMD (domagrozumab Ph2, n=120; others)",
                 "src": "https://pubmed.ncbi.nlm.nih.gov/32522498/"}]
prog_upsert(r, {
    "name": "Elritercept (Takeda; MDS and myelofibrosis anemia, three Ph3s)", "kind": "pipeline", "stage": "Phase 3", "y": 3,
    "peak": 1.5e9, "pos": 0.7, "ta": "Blood (MDS anemia)", "prevalence": 65000, "pool_key": "mds_lr",
    "odds_ev": [{"f": "mechanism_validated", "why": "Luspatercept, an ActRII ligand trap, is approved for LR-MDS anemia (MEDALIST Ph3)",
                 "src": "https://pubmed.ncbi.nlm.nih.gov/31914241/"}],
    "partner": {"terr": 0, "roy_in": 0.145, "milestones": 180e6, "dev_share": 0, "books_sales": "Takeda", "src": KP,
                "why": "Takeda global ex-China; tiered low-double-digit to high-teen royalties (~14.5%); $40M dev left of $90M + half of $280M commercial; $740M sales milestones not counted"},
    "basis": "LR-MDS 65K US+EU5 plus MF; second ActRII trap after Reblozyl (~$2B); ~$1.5B product peak",
})
r["call_reason"] = ("Rinvatercept is in an open-label DMD Ph2 (first patient Sep 28, initial data 1H 2027) where myostatin "
                    "blockers have missed on function; elritercept royalties (Takeda, three Ph3s) and $280M of cash carry the value.")
r["val_note"] = ("Lead: rinvatercept DMD peak $420M (~1.4K patients x $300K) at Ph2 odds cut for class failures. Elritercept "
                 "is valued as Takeda's program: ~$1.5B product peak, ~14.5% royalty, $180M of milestones counted.")
cat_upsert(r, "Rinvatercept (KER-065) Ph2 DMD initiation", {"t": "Sep 28 2026", "e": "Rinvatercept (KER-065) Ph2 DMD initiation", "s": "2026-09-28",
                                                            "d": "2026-09-28", "lab": "Sep 28", "p": 2, "st": "done", "out": "first patient dosed Sep 28",
                                                            "dd": "2026-09-28", "src": K3})
cat_drop(r, "KER-065 muscle/bone biomarker data")
cat_upsert(r, "Elritercept ELRiSE MF", {"t": "Nov 2026", "e": "Elritercept ELRiSE MF Ph3 first patient (Takeda): $20M milestone", "s": "2026-11-16",
                                        "d": "2026-11-16", "lab": "Nov '26", "p": 3, "st": "done", "out": "$20M received; $5M buyback added",
                                        "dd": "2026-11-16", "src": K16})
r["inputs_reviewed"] = R

# ---------------- MGNX ----------------
r = IX["MGNX"]
M3 = "https://www.sec.gov/Archives/edgar/data/1125345/000112534526000074/exhibit99-1earningspressre.htm"
MQ = "https://www.sec.gov/Archives/edgar/data/1125345/000112534526000073/mgnx-20260930.htm"
ME = "https://www.sec.gov/Archives/edgar/data/1125345/000112534526000066/a991pressreleasedatedoctob.htm"
r["pool_key_fixed"] = "hnscc"
r["peak_sales"] = 300e6
r["peak_basis"] = "2L+ HNSCC ~50K/yr US+EU5; ~8% share (4th ADC) x ~$75K/course = ~$300M"
r["debt_note"] = "Sagard ZYNYZ royalty liability (~$174M, amortised cost; repaid from ZYNYZ royalties up to 1.7x $130M), 10-Q Note 5"
r["odds_ev"] = [{"f": "small_effect", "lr": 0.8, "why": "27% BOR (4 of 22 confirmed) in 2L+ SCCHN vs ~35-40% for petosemtamab and MICVO", "src": ME}]
prog_upsert(r, {"name": "ZYNYZ royalties (Incyte; paid to Sagard until 1.7x $130M)", "kind": "marketed", "royalty": True,
                "peak": 35e6, "pos": 0.9, "yrs_left": 9,
                "note": "Q3 royalty revenue $8.6M (+157% y/y); funds the Sagard liability carried in debt; residual returns after the cap"})
cat_upsert(r, "MGC028 (ADAM9 ADC) data", {"t": "1H27", "e": "MGC028 (ADAM9 ADC) randomized dose optimization (start YE26); interim efficacy 1H27",
                                         "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": M3})
cat_upsert(r, "MGC030 dosing start", {"t": "Nov 2026", "e": "MGC030 dosing start", "s": "2026-11-12", "d": "2026-11-12", "lab": "Nov '26", "p": 3,
                                      "st": "done", "out": "first patient dosed in Ph1", "dd": "2026-11-12", "src": M3})
cat_upsert(r, "enrollment completes YE2026", {"t": "YE26", "e": "MGC026 SCCHN 40-patient Simon 2-stage cohort: enrollment completes YE2026",
                                              "s": "2026-10-01", "d": "2026-12-31", "lab": "YE26", "p": 2, "st": "up", "src": M3})
cat_upsert(r, "Lorigerlimab (PD-1xCTLA-4 bispecific) data", {"t": "ESMO 2026", "e": "Lorigerlimab (PD-1xCTLA-4 bispecific) data",
                                                              "s": "2026-10-23", "d": "2026-10-23", "lab": "Oct '26", "p": 4, "st": "done",
                                                              "out": "interim Ph2 activity at 6 mg/kg in clear-cell gyn cancer; 3 mg/kg cohort (n=20) data 1H27",
                                                              "dd": "2026-10-23", "src": M3})
cat_upsert(r, "Lorigerlimab 3 mg/kg", {"t": "1H27", "e": "Lorigerlimab 3 mg/kg clear-cell gyn cohort (n=20) update", "s": "2027-01-01",
                                       "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": M3})
r["call_reason"] = ("MGC026 showed 27% best response (4 of 22 confirmed) in 2L+ SCCHN with no ILD; ifinatamab deruxtecan and "
                    "other ADCs are ahead and MacroGenics is reviewing its plans for the molecule. ZYNYZ royalties service a "
                    "~$174M Sagard liability.")
r["val_note"] = ("MGC026 peak $300M if it reaches 2L+ SCCHN as a late ADC, at Ph1 odds cut for a modest response rate. ZYNYZ "
                 "royalties (~$35M a year) are valued and the Sagard liability is in debt. Cash $287.7M, runway through 2028.")
r["inputs_reviewed"] = R

# ---------------- ODTX ----------------
r = IX["ODTX"]
OU = "https://www.sec.gov/Archives/edgar/data/1882782/000119312526425684/odtx-ex99_1.htm"
O3 = "https://www.sec.gov/Archives/edgar/data/1882782/000119312526446174/odtx-ex99_1.htm"
r["odds_ev"] = [{"f": "single_arm_only", "why": "Ph2a open-label, no placebo: 27% remission at 20 mg BID (n=41), 61% response", "src": OU}]
cat_upsert(r, "OD-002 Ph1/2a", {"t": "1H27", "e": "OD-002 Ph1/2a start (SLC15A4, lupus); healthy-volunteer data 2H27", "s": "2027-01-01",
                                "d": "2027-06-30", "lab": "1H27", "p": 1, "st": "up", "src": O3})
r["val_note"] = ("Peak $3B: UC ~2M US+EU5, ~75K on an oral advanced therapy at ~$40K net. Odds: Ph2 base cut for open-label "
                 "data only; the randomized Ph2b (2H27) is the test.")
r["inputs_reviewed"] = R

# ---------------- PYXS ----------------
r = IX["PYXS"]
P3 = "https://www.sec.gov/Archives/edgar/data/1782223/000119312526448604/pyxs-ex99_1.htm"
PD = "https://www.sec.gov/Archives/edgar/data/1782223/000119312526496732/pyxs-ex99_1.htm"
r["odds_stage_override"] = "p23"
r["odds_ev"] = [
    {"f": "regulator_agreed", "why": "Ph3 Headliner SM design (n~500, ORR + OS) aligned with FDA and EMA; EOP2 dose feedback 1Q27", "src": P3},
    {"f": "financing_risk", "why": "Cash into 1H28; a 500-patient Ph3 needs the $172.6M milestone warrants or new money", "src": P3},
]
r["stage_full"] = "Ph1 monotherapy 2L+ HNSCC (5.4 mg/kg, n=33, Oct 14 cutoff: cORR 39%, mDOR 9.2 mo, mPFS 6.7 mo); EOP2 dose feedback 1Q27; ~500-pt Ph3 Headliner SM to start mid-2027"
r["eff_short"] = ("Ph1 2L+ HNSCC mono (n=33, Oct 14 2026): cORR 39%, mDOR 9.2 mo, mPFS 6.7 mo. 1L + pembrolizumab (n=22): cORR 70% "
                  "HPV+ (n=10), 50% HPV-unrelated (n=12).")
r["call_reason"] = ("MICVO: 39% confirmed response alone in 2L+ head and neck cancer (9.2-month duration) vs ~10-15% for standard "
                    "care; Ph3 aligned with FDA/EMA, start mid-2027; 1L pembrolizumab combination continues in HPV+ only.")
r["val_note"] = ("Odds: EOP2 reached (Ph3 next), lifted for agreed Ph3 design, cut for funding of a 500-patient trial. 39% "
                 "cORR / 6.7-mo PFS mono in 2L+ HNSCC (n=33) vs ~10-15% for standard 2L care; petosemtamab is years ahead.")
cat_upsert(r, "MICVO (PYX-201) HNSCC dose-expansion", {"t": "Oct 2026", "e": "MICVO (PYX-201) HNSCC dose-expansion / registrational path",
                                                       "s": "2026-10-23", "d": "2026-10-23", "lab": "Oct '26", "p": 2, "st": "done",
                                                       "out": "Ph3 Headliner SM design aligned with FDA/EMA; mono cORR 39% (n=33)", "dd": "2026-11-05", "src": P3})
cat_upsert(r, "Updated MICVO monotherapy OS", {"t": "1H27", "e": "Updated MICVO monotherapy OS data", "s": "2027-01-01", "d": "2027-06-30",
                                               "lab": "1H27", "p": 2, "st": "up", "src": PD})
cat_upsert(r, "1L HPV+ MICVO + pembrolizumab durability", {"t": "2H27", "e": "1L HPV+ MICVO + pembrolizumab durability (~20 pts) and next steps",
                                                           "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": PD})
r["inputs_reviewed"] = R
t = TH["theses"].get("PYXS")
if t:
    t["th_view"] = ("MICVO: 39% response alone in 2L+ head and neck cancer and 50-70% with pembrolizumab in 1L (n=22); Ph3 "
                    "aligned, start mid-2027; {cash} of cash after the October raise.")

# ---------------- SPRO ----------------
r = IX["SPRO"]
S3 = "https://www.sec.gov/Archives/edgar/data/1701108/000119312526458637/spro-ex99_1.htm"
S18 = "https://www.sec.gov/Archives/edgar/data/1701108/000119312526503326/spro-20261218.htm"
r["stage"] = "Phase 2-ready (Phase 1 complete by Innovent; Ph2 start Q2 2027)"
r["odds_ev"] = [{"f": "mechanism_validated", "lr": 1.3,
                 "why": "CD40L blockade met a Ph3 in SLE (dapirolizumab, PHOENYCS GO); untested in IgG4-RD",
                 "src": "https://pubmed.ncbi.nlm.nih.gov/42214397/"}]
r["debt_note"] = "HCRx $105M milestone/royalty note (Jul 2026), repaid from GSK Utebzi payments; Spero keeps 35% of the excess"
prog_upsert(r, {"name": "Utebzi first-commercial-sale milestone from GSK ($50.8M, due 1Q27; applied to the HCRx note)",
                "kind": "marketed", "royalty": True, "peak": 50.756e6, "pos": 0.95, "yrs_left": 1,
                "note": "first commercial sale Dec 10 2026 (8-K Dec 18); the HCRx note it repays is carried in debt"})
cat_upsert(r, "UTEBZI (legacy asset) US launch", {"t": "Dec 10 2026", "e": "UTEBZI (legacy asset) US launch (GSK) + milestones", "s": "2026-12-10",
                                                  "d": "2026-12-10", "lab": "Dec 10", "p": 3, "st": "done",
                                                  "out": "first commercial sale; $50.8M GSK milestone due 1Q27, applied to the HCRx note",
                                                  "dd": "2026-12-18", "src": S18})
r["call_reason"] = ("SP001 (anti-CD40L from Innovent) starts a Ph2 in IgG4-RD in Q2 2027, behind approved inebilizumab; "
                    "Utebzi's GSK payments (the $50.8M launch milestone first) repay the $105M HCRx note before Spero's 35% share.")
r["val_note"] = ("SP001 IgG4-RD: peak $500M as a third entrant, at Ph2-entry odds (Innovent's Ph1 done) with CD40L validated in "
                 "SLE. Debt is the HCRx note; the $50.8M GSK milestone that repays it is counted; later GSK royalties and "
                 "Spero's 35% residual are not.")
r["inputs_reviewed"] = R
t = TH["theses"].get("SPRO")
if t:
    t["th_view"] = r["call_reason"]
    t["th_miss"] = ("At {cap}, the market prices Spero near cash less the HCRx note; Spero's 35% residual in GSK Utebzi payments "
                    "after the note is repaid is not in our value either.")
    t["th_cat"] = "SP001 Ph2 start (Q2 2027) and Utebzi sales under GSK (they set when the HCRx note is repaid)."

# ---------------- VERA ----------------
r = IX["VERA"]
V3 = "https://www.sec.gov/Archives/edgar/data/1831828/000119312526449780/vera-ex99_1.htm"
r["cash"] = 459e6
r["cash_note"] = "$384.0M at Sep 30 + $75M debt draw in late October (pro forma $459M, Q3 release); up to $350M more available"
r["debt"] = 150.4e6
r["debt_note"] = "Term loan $75.4M at Sep 30 + $75M drawn late Oct 2026"
r["pos_comm"] = 0.55
r["pos_comm_why"] = ("Q3 sales $10.3M in 12 weeks, ~700 start forms; best outcome data in IgAN (HR 0.24) but weekly SC vs oral "
                     "and monthly rivals")
cat_upsert(r, "Atacicept full-approval sBLA submission", {"t": "Nov 3 2026", "e": "Atacicept full-approval sBLA submission (IgAN)",
                                                          "s": "2026-11-03", "d": "2026-11-03", "lab": "Nov 3", "p": 3, "st": "done",
                                                          "out": "sBLA submitted; full approval expected mid-2027", "dd": "2026-11-05", "src": V3})
r["call_reason"] = ("Trutakna has accelerated approval (Jul 7 2026) and ORIGIN 3's final analysis (progression HR 0.24, eGFR "
                    "slope -0.6 vs -5.6) backs the sBLA for full approval submitted Nov 3 (decision mid-2027). Launch: $10.3M "
                    "in Q3 and ~700 start forms; the risk is share in a crowded IgAN field.")
r["val_note"] = ("Peak $1.25B (~12.5K patients x $100K) with 55% launch odds: strong outcome data and an early launch of "
                 "$10.3M in 12 weeks, against weekly injections in a field of oral and monthly drugs. Cash $459M pro forma, "
                 "debt $150M.")
r["inputs_reviewed"] = R

# ---------------- CPIX/ODTX/etc. inputs date already set above ----------------
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(pt, "w"), ensure_ascii=False, indent=1)
print("w2-o23 patch applied")
