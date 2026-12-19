"""Dec 18 2026 wave-2 full review, group o4 (ABVX ARTV CADL CRVS ETRA IKT KYTX MNKD OTLK RCKT SVRA VRXA).
Each name rebuilt from its latest 10-Q/10-K/6-K and 8-K exhibits (SEC EDGAR) before comparing with our inputs; only
sourced errors are changed, and evidence is recorded as odds_ev (scripts/odds_framework.py turns it into pos).
Run scripts/odds_framework.py and scripts/build_pipeline_programs.py after this. Idempotent.

- ABVX: Sep 30 share count 87.54M (Jul 2026 offering of 7.36M ADSs not in our 79.82M fd count); cash EUR 1,119.1M
  (not EUR 1.04B) ~ $1.31B; Crohn's program gets recorded evidence.
- ARTV: catalyst rows still carried AlloNK lupus data and the strategic review; replaced by the Pinnacle dividend/close.
- CADL: fd shares below the SEC cover count; three duplicate BLA rows; AURORA Ph3 (post-IO NSCLC) was not valued.
- CRVS: PTCL peak assumed every US r/r patient treated for a year; HS/asthma rows stale; AD program evaluated as a
  rare oncology program (inherited the lead's ta/prevalence); call_reason garbled.
- ETRA, IKT: duplicate catalyst rows; evidence recorded.
- KYTX: gMG program named lupus nephritis (KYSA-6 is a gMG Ph2/3 vs SOC); thesis catalyst stale; duplicated val_note.
- MNKD: inhaled clofazimine (ICoN-1) was discontinued but still in the peak basis; nintedanib DPI counted twice in the
  default pipeline rows ($3.5B each); debt composition noted; launch odds reason recorded.
- OTLK: cash $11.2M -> $41.1M and note $18.4M -> $20.8M (FY Sep 30 2026 10-K, Dec 18); US launch Nov 2026; call text
  was a pre-PDUFA note; launch odds judged.
- RCKT: RP-L102 (Fanconi) and RP-L301 (PKD) are no longer pursued (10-Q) but default rows valued them; peak basis
  contradicted the odds; catalyst rows split (dosing mid-2027, topline mid-2028).
- SVRA: modality tagged vaccine (molgramostim is a recombinant protein); missed-PDUFA rows; RTW royalty condition.
- VRXA: cash/debt were Dec 2025 values (CHF 1.6M); Jun 30 2026 cash CHF 15.8M, High Trail note $19.25M ($10M prepaid
  Nov 25, $9.25M due Dec 31).
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
tp = root / "data/theses.json"; TH = json.load(open(tp))
R = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"

def drop_dup(cs, pred, why):
    for e in cs:
        if pred(e) and e.get("st") != "done":
            e.update({"st": "done", "out": why, "dd": R}); e.pop("k", None)

def upsert_cat(cs, key, row):
    for e in cs:
        if e.get("e", "").startswith(key):
            e.clear(); e.update(row); return
    cs.insert(0, row)

def set_prog(r, name, row):
    progs = [x for x in (r.get("programs") or []) if x.get("name") != name]
    progs.append(dict(name=name, **row)); r["programs"] = progs

# ---------------- ABVX
r = IX["ABVX"]
Q3 = SEC + "1956827/000195682726000031/abvx-20260930.htm"
r["inputs"]["fd_shares_m"] = 87.54; r["inputs"]["bs_date"] = "2026-09-30"
r["mc"] = r["price"] * 87.54e6
r["cash"] = 1309e6
r["cash_note"] = "EUR 1,119.1M cash + short-term investments at Sep 30 2026 (6-K Dec 14) at ~$1.17/EUR"
r["val_note"] = ("Peak $3.0B in UC (US $55K / EU $18K net); Crohn's valued separately. Cash EUR 1.12B (~$1.31B) at "
                 "Sep 30 2026; 87.5M shares after the Jul 2026 offering.")
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 8, "why": "ABTECT-1/-2 induction and 44-wk maintenance Ph3s all met primary endpoints", "src": Q3},
    {"f": "regulator_agreed", "why": "Positive pre-NDA meeting: FDA aligned on NDA content and format (Q3 6-K)", "src": Q3}]
for x in r.get("programs") or []:
    if x.get("name", "").startswith("Obefazimod Crohn"):
        x.update({"stage": "Phase 2", "y": 5, "odds_ev": [
            {"f": "same_molecule_ph3_elsewhere", "lr": 1.5, "why": "Ph3-proven in UC; UC-to-CD translation imperfect for oral drugs", "src": Q3}]})
        x.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# ---------------- ARTV
r = IX["ARTV"]
M8K = SEC + "1817241/000119312526493831/d521596dex991.htm"
cs = r.get("cat_sched") or []
drop_dup(cs, lambda e: e.get("e") == "Lupus / SSc data", "dropped: AlloNK discontinued Oct 27 2026")
for e in cs:
    if e.get("e", "").startswith("Strategic alternatives review"):
        e.update({"t": "Dec 11 2026", "lab": "Dec 11", "s": "2026-12-11", "d": "2026-12-11", "st": "done",
                  "out": "Pinnacle merger agreed Dec 11 2026 (all-stock; holders keep ~2.2% + CVR)", "dd": R, "src": M8K}); e.pop("k", None); e.pop("note", None)
upsert_cat(cs, "Initial ~$200M cash dividend", {"t": "by late Jan 2027", "e": "Initial ~$200M cash dividend (within 45 days of Dec 11, board approval)",
           "k": 1, "s": "2026-12-11", "d": "2027-01-25", "lab": "Jan '27", "p": 3, "st": "up", "src": M8K})
if not any(e.get("e", "").startswith("Pinnacle merger close") for e in cs):
    cs.append({"t": "1H27", "e": "Pinnacle merger close; second ~$40M dividend before closing", "s": "2027-01-01", "d": "2027-06-30",
               "lab": "1H27", "p": 3, "st": "up", "src": M8K})
r["cat_sched"] = cs
TH["theses"]["ARTV"]["th_cat"] = ("Initial ~$200M dividend (by late Jan 2027), then ~$40M more and the Pinnacle close in 1H 2027. "
                                  "We would exit if the dividends come in well below ~$240M.")
r["inputs_reviewed"] = R

# ---------------- CADL
r = IX["CADL"]
Q3C = SEC + "1841387/000119312526458316/cadl-ex99_1.htm"; NOV = SEC + "1841387/000119312526482061/d149558d8k.htm"
r["inputs"]["fd_shares_m"] = 78.45; r["mc"] = r["price"] * 78.45e6
cs = r.get("cat_sched") or []
drop_dup(cs, lambda e: e.get("e") in ("CAN-2409 BLA submission (localized prostate cancer)", "BLA submission mid-2027"),
         "dropped: duplicate of the aglatimagene BLA submission row")
for e in cs:
    if e.get("e", "").startswith("Aglatimagene BLA submission"):
        e["note"] = "FDA Type B minutes received Nov 23: proposed BLA insufficient to file (missing biopsies); Candel still plans mid-2027"; e["src"] = NOV
    if e.get("e", "").startswith("FDA path on the aglatimagene filing") and not e.get("out"):
        e.update({"out": "dropped: duplicate of the FDA dialogue row", "dd": R})
    if e.get("e") == "FDA dialogue outcome 1Q27":
        e["note"] = "company: dialogue ongoing incl. under RMAT; 1Q27 timing is our estimate (unconfirmed)"
r["cat_sched"] = cs
r["odds_ev"] = [
    {"f": "pivotal_positive", "lr": 3, "why": "PrTK03 (n=745, SPA) met DFS, HR 0.70; low end as FDA disputes how DFS was ascertained", "src": Q3C},
    {"f": "surrogate_risk", "lr": 0.6, "why": "FDA: ~39% missing 2-yr biopsies may hide DFS events; BLA insufficient to file", "src": NOV}]
r["pos_override_why"] = ("FDA minutes (Nov 23) say the BLA is insufficient to file; the catalog has no factor for an explicit "
                         "regulator objection, so a refuse-to-file/CRL path keeps us at 18% vs the 57% chain")
set_prog(r, "Aglatimagene + pembrolizumab in post-IO non-squamous NSCLC (AURORA Ph3 vs docetaxel, OS)", {
    "peak": 500e6, "pos": 0.29, "y": 5, "stage": "Phase 3", "kind": "pipeline", "pool_key": "nsclc",
    "note": "Ph3 first site opened 2026; ~35K US 2L+ post-IO non-squamous/yr x ~8% x ~$150K + EU",
    "odds_ev": [
        {"f": "single_arm_only", "lr": 0.6, "why": "Ph2a single-arm mOS 24.5 mo vs historical docetaxel; open-label Ph3", "src": Q3C},
        {"f": "financing_risk", "lr": 0.9, "why": "Runway into Q2 2028 does not cover a ~150-site OS trial", "src": Q3C}]})
r["inputs_reviewed"] = R

# ---------------- CRVS
r = IX["CRVS"]
Q3V = SEC + "1626971/000117184326007175/exh_991.htm"
r["peak_sales"] = 300e6; r["treated"] = 2800
r["peak_basis"] = "R/R PTCL ~3K US + 4K EU5/yr x ~40% x ~$110K US/$55K EU per ~6-mo course"
r["call_reason"] = ("Oral ITK inhibitor: PTCL Ph3 (n=150 vs belinostat/pralatrexate, PFS) enrolling; the larger value is the "
                    "200-patient placebo-controlled AD Ph2, plus HS (data 1H27) and asthma (start Q1 2027).")
r["val_note"] = ("PTCL peak $300M (r/r PTCL is ~3K US patients a year on ~6-month courses, not 3K patient-years); "
                 "AD Ph2 and other T-cell diseases valued as separate programs.")
r["odds_ev"] = [{"f": "single_arm_only", "why": "PTCL activity so far from the single-arm Ph1/1b; Ph3 is the first RCT", "src": Q3V}]
cs = r.get("cat_sched") or []
for e in cs:
    if e.get("e", "").startswith("Planned Ph2 initiation in asthma"):
        e.update({"st": "done", "out": "HS Ph1b enrolling (data 1H27); asthma Ph2 to start by Q1 2027 (Q3 release)", "dd": R, "src": Q3V}); e.pop("note", None)
    if e.get("e", "").startswith("PTCL Ph3 independent futility"):
        e["note"] = "not in the Q2/Q3 2026 releases (unverified)"
if not any(e.get("e", "").startswith("Soquelitinib HS Ph1b initial data") for e in cs):
    cs.append({"t": "1H27", "e": "Soquelitinib HS Ph1b initial data", "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "src": Q3V})
    cs.append({"t": "Mar 2027", "e": "Angel Pharma (China) AD Ph1b cohort 1 data (n=24)", "s": "2027-03-01", "d": "2027-03-31", "lab": "Mar '27", "p": 2, "st": "up", "src": Q3V})
r["cat_sched"] = cs
for x in r.get("programs") or []:
    if x.get("name", "").startswith("Soquelitinib in atopic dermatitis"):
        x.update({"stage": "Phase 2", "ta": "Derm", "prevalence": 6600000, "odds_ev": [
            {"f": "rct_ph2_positive", "lr": 1.3, "why": "Small placebo-controlled Ph1 cohort: EASI-75 75% vs 20% at wk 8", "src": Q3V}]})
r["inputs_reviewed"] = R

# ---------------- ETRA
r = IX["ETRA"]
Q3E = SEC + "2088082/000119312526458464/etra-20261112.htm"
cs = r.get("cat_sched") or []
drop_dup(cs, lambda e: e.get("e") == "SURPASS enrollment completion (sHLH)", "dropped: duplicate of the SURPASS enrollment row")
r["cat_sched"] = cs
r["odds_ev"] = [{"f": "single_arm_only", "lr": 0.7, "why": "Ph1b n=12 (100% 8-wk OS); SURPASS single-arm vs retrospective COMPASS control", "src": Q3E}]
r["val_note"] = ("Odds from the framework: 100% 8-week survival in 12 frontline malignancy-HLH patients vs ~50% historically, "
                 "discounted for single-arm evidence and an external-control registration path.")
r["inputs_reviewed"] = R

# ---------------- IKT
r = IX["IKT"]
Q3I = SEC + "1750149/000119312526455560/d95716d8k.htm"
cs = r.get("cat_sched") or []
drop_dup(cs, lambda e: e.get("e") == "IKT-001 IMPROVE-PAH Part A interim (PAH)", "dropped: duplicate of the Part A interim safety row (1H27)")
r["cat_sched"] = cs
r["call_reason"] = ("No efficacy data yet for IKT-001 itself; the case rests on imatinib's Ph3 IMPRES (6MWD +32 m) with a prodrug "
                    "meant to fix its tolerability. Part A interim (n=50, 1H27) is safety only.")
r["odds_ev"] = [
    {"f": "same_molecule_ph3_elsewhere", "why": "Oral imatinib met its Ph3 in PAH (IMPRES, 6MWD and PVR)", "src": Q3I},
    {"f": "safety_signal", "why": "IMPRES: subdural haematomas and poor tolerability stopped imatinib in PAH", "src": Q3I},
    {"f": "class_failure", "lr": 0.6, "why": "Inhaled imatinib (AV-101) failed its Ph2b IMPAHCT in 2024", "src": Q3I}]
r["inputs_reviewed"] = R

# ---------------- KYTX
r = IX["KYTX"]
PD = SEC + "1994702/000119312526496751/kytx-20261215.htm"; Q3K = SEC + "1994702/000119312526457040/kytx-20261112.htm"
CABA = SEC + "1759138/000119312526495254/"
r["stage_full"] = ("BLA for SPS accepted Dec 14 2026 with Priority Review; PDUFA Jun 15 2027 (single-arm KYSA-8, n=26). "
                   "gMG Ph2/3 KYSA-6 (vs SOC, n=66) enrollment completes mid-2027.")
r["catalyst"] = "Miv-cel SPS PDUFA Jun 15 2027 (Priority Review)"
r["val_note"] = ("Approval odds from the framework (Filed, single-arm registrational data, class read-through from the fatal "
                 "ICANS case that paused Cabaletta's CD19 CAR-T trials in Dec 2026). gMG valued as a separate program.")
r["odds_ev"] = [
    {"f": "single_arm_only", "lr": 0.7, "why": "KYSA-8 open-label single-arm (n=26) with functional endpoints", "src": PD},
    {"f": "safety_signal", "lr": 0.85, "why": "Class read-through: Cabaletta paused CD19 CAR-T trials after a fatal ICANS (Dec 14)", "src": CABA}]
progs = r.get("programs") or []
for x in progs:
    if x.get("name", "").startswith("Miv-cel in myasthenia gravis"):
        x.clear(); x.update({"name": "Miv-cel gMG (KYSA-6 Ph2/3 vs SOC, n=66; primary completion Sep 2027)", "peak": 600e6, "pos": 0.15,
                             "y": 3, "kind": "pipeline", "pool_key": "gmg", "stage": "Phase 2/3", "prevalence": 80000,
                             "odds_ev": [
                                 {"f": "single_arm_only", "why": "Ph2 gMG data open-label (durable MSE up to 1.5 yr)", "src": Q3K},
                                 {"f": "safety_signal", "lr": 0.85, "why": "Class read-through: Cabaletta CD19 CAR-T pause (Dec 2026)", "src": CABA}]})
r["programs"] = progs
TH["theses"]["KYTX"]["th_cat"] = "PDUFA Jun 15 2027 (Priority Review). We would cut on a CRL or a request for a randomized trial."
r["inputs_reviewed"] = R

# ---------------- MNKD
r = IX["MNKD"]
Q3M = SEC + "899460/000119312526449743/mnkd-20261105.htm"; QM = SEC + "899460/000119312526449776/mnkd-20260930.htm"
r["peak_basis"] = "Afrezza (adult+pediatric) + Furoscix + Tyvaso DPI royalties ($37.5M Q3); clofazimine dropped"
r["pos_comm_why"] = ("Q3 revenue $101.9M (+24%; royalties $37.5M); $600M needs Furoscix ReadyFlow and pediatric Afrezza "
                     "to roughly double product sales ($45M/q)")
r["debt_note"] = "Blackstone term loan $325M (2030) + Tyvaso royalty-sale liability ~$140M + financing liability ~$95M (10-Q)"
set_prog(r, "Nintedanib Dry Powder Inhalation", {"peak": 0, "pos": 0, "kind": "pipeline",
         "note": "same program as MNKD-201; listed only to stop the default row counting it twice"})
set_prog(r, "MNKD-201", {"peak": 1000e6, "pos": 0.25, "y": 5, "stage": "Phase 2", "kind": "pipeline", "pool_key": "ipf", "ta": "Lung",
         "prevalence": 140000, "note": "nintedanib DPI in IPF; Ph1b INFLO-1 tolerable, global Ph2 underway (Q3 release)",
         "odds_ev": [{"f": "mechanism_validated", "lr": 2.0, "why": "Same molecule approved orally in IPF (Ofev); inhaled reformulation", "src": Q3M}]})
r["inputs_reviewed"] = R

# ---------------- OTLK
r = IX["OTLK"]
K10 = SEC + "1649989/000110465926139146/otlk-20260930x10k.htm"
r["cash"] = 41.1e6; r["debt"] = 20.8e6
r["cash_note"] = "Sep 30 2026 (FY10-K filed Dec 18); going-concern doubt"
r["debt_note"] = "Atlas March 2026 note: $20.8M principal, interest and exit fee"
r["inputs"]["fd_shares_m"] = 246.23; r["inputs"]["bs_date"] = "2026-09-30"; r["mc"] = r["price"] * 246.23e6
r["pos"] = 1.0; r["pos_comm"] = 0.35
r["pos_comm_why"] = ("US launch Nov 2026; FY26 net revenue -$1.3M (UK returns); ~66% of wet-AMD starts use cheap "
                     "repackaged Avastin; going-concern doubt")
r["call_reason"] = ("LYTENAVA launched in the US in Nov 2026 against cheap off-label Avastin; FY26 net revenue was negative "
                    "and the 10-K carries going-concern doubt with $41M of cash.")
cs = r.get("cat_sched") or []
for e in cs:
    if e.get("e", "").startswith("ONS-5010 (LYTENAVA) US launch") and e.get("st") != "done":
        e.update({"st": "done", "out": "Launched commercially in the US in November 2026 (10-K)", "dd": R, "src": K10}); e.pop("note", None)
r["cat_sched"] = cs
r["inputs_reviewed"] = R

# ---------------- RCKT
r = IX["RCKT"]
Q3R = SEC + "1281895/000114036126043434/ef20085455_8k.htm"; QR = SEC + "1281895/000119312526458320/rckt-20260930.htm"
r["peak_basis"] = "~900 identified US Danon pts (~4K males est.); ~200 one-time doses/yr x $2M, pool depletes"
r["odds_stage_override"] = "p3"
r["odds_ev"] = [
    {"f": "regulator_agreed", "why": "Sep 15 2026 FDA alignment on 12-pt pivotal design and 12-mo co-primaries", "src": Q3R},
    {"f": "single_arm_only", "why": "Ph1 and pivotal Ph2 are single-arm", "src": Q3R},
    {"f": "safety_signal", "lr": 0.5, "why": "May 2025: capillary leak, one death, clinical hold; TMA at high dose", "src": QR},
    {"f": "surrogate_risk", "why": "Accelerated approval on LAMP2 expression + LVMI, not clinical outcomes", "src": Q3R}]
cs = r.get("cat_sched") or []
for e in cs:
    if e.get("e") == "RP-A501 Danon disease pivotal update" and e.get("st") != "done":
        e.update({"st": "done", "out": "FDA alignment Sep 15; dosing completion mid-2027, topline mid-2028", "dd": R, "src": Q3R}); e.pop("note", None)
    if e.get("e", "").startswith("RP-A501 pivotal Ph2 dosing completion"):
        e.update({"t": "mid-2028", "e": "RP-A501 pivotal Ph2 topline (Danon, 7/12 success bar)", "lab": "mid-28", "src": Q3R})
if not any(e.get("e", "").startswith("RP-A501 pivotal dosing completion") for e in cs):
    cs.append({"t": "mid-2027", "e": "RP-A501 pivotal dosing completion", "s": "2027-04-01", "d": "2027-09-30", "lab": "mid-27", "p": 2, "st": "up", "src": Q3R})
r["cat_sched"] = cs
for n in ("L102", "L301"):
    set_prog(r, n, {"peak": 0, "pos": 0, "kind": "pipeline",
                    "note": "no longer pursued; Rocket is seeking partners and will not file/enroll (Q3 2026 10-Q)"})
r["inputs_reviewed"] = R

# ---------------- SVRA
r = IX["SVRA"]
MISS = "https://www.pharmexec.com/view/fda-misses-deadline-savara-rare-lung-disease-drug-leaving-approval-timeline-open"
QS = SEC + "1160308/000119312526453535/svra-20260930.htm"
r["modality"] = "Antibody & protein"
r["stage_full"] = "Filed: FDA missed the Nov 22 2026 goal date (announced Nov 20); review ongoing, no new action date"
r["catalyst"] = "FDA action on molgramostim BLA (no date set); RTW $75M needs approval by Mar 31 2027"
r["debt_note"] = "Hercules $30M; RTW pays $75M on approval by Mar 31 2027 for a 7%-1% US royalty capped at $187.5M"
r["odds_ev"] = [{"f": "cmc_risk", "lr": 0.5, "why": "2025 RTF on CMC; 3-month extension; Nov 22 goal date missed with no new date", "src": MISS}]
cs = r.get("cat_sched") or []
for e in cs:
    if e.get("e", "").startswith("FDA PDUFA decision on molgramostim") and e.get("st") != "done":
        e.update({"st": "done", "out": "FDA said Nov 20 it will miss the Nov 22 goal date; review ongoing, no new date", "dd": R, "src": MISS}); e.pop("k", None); e.pop("note", None)
    if e.get("e", "").startswith("FDA action on molgramostim BLA"):
        e.update({"t": "no date", "lab": "pending", "s": "2026-12-18", "d": "2027-03-31",
                  "note": "no revised date given; RTW $75M lapses if not approved by Mar 31 2027", "src": QS})
r["cat_sched"] = cs
r["call_reason"] = ("FDA missed the Nov 22 PDUFA with no new date after a 2025 CMC refuse-to-file; IMPALA-2 hit its endpoints, "
                    "so the risk is process and timing; approval by Mar 31 2027 also unlocks RTW's $75M.")
r["inputs_reviewed"] = R

# ---------------- VRXA
r = IX["VRXA"]
H1 = SEC + "2079109/000182912626013490/veraxabiotechag_ex99-2.htm"
r["cash"] = 19.8e6; r["debt"] = 22.4e6
r["cash_note"] = "CHF 15.8M at Jun 30 2026 (~$1.25/CHF); $10M of the High Trail note prepaid Nov 25 from it"
r["debt_note"] = "High Trail note $19.25M at Jun 30 ($9.25M left, due Dec 31 2026) + CHF 2.5M shareholder loan"
r["inputs"]["bs_date"] = "2026-06-30"
r["odds_ev"] = [{"f": "financing_risk", "lr": 0.8, "why": "Cash CHF 15.8M (Jun 30) vs ~$22M debt; IND-ready only early 2028", "src": H1}]
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-o4 review applied")
