"""Dec 18 2026: fixes from blind-audit round 5 (scratchpad audit5_B*.json), each re-checked against the cited filing.
Odds are recomputed afterwards by scripts/odds_framework.py (run it after this patch).

Call-changing findings
- VERA: the convenience penalty (weekly SC vs oral/monthly rivals) was charged twice, once in the $1.25B peak and again in
  launch odds 0.55. It now lives only in the peak; launch odds 0.75 reflect launch execution (Q3 $10.3M in 12 weeks,
  ~700 start forms, full-approval sBLA under review).
- NBP: pool was the zolbetuximab-eligible 15K. NovaBridge's Aug 2026 6-K: ~180K 1L GEA in US/EU4+UK/Japan, ~105K
  HER2-negative and CLDN18.2-positive (the population givastomig targets; ~70% CLDN18.2+ incl. low expressers). Peak
  $1.2B: ~105K x ~12% x ~$95K realized per patient (about 9 months on drug, lower ex-US prices). New pool entry.
- VKTX: $1.2B peak ignored the size of the incretin market: tirzepatide alone sold $16.1B in Q3 2026 (Lilly 8-K), the
  class runs at ~$90-100B a year. As a 4th-6th entrant with SC + oral and monthly maintenance, ~2-3% of a 2032 market of
  ~$120-150B at eroding prices: ~500K patients x ~$5K net = $2.5B (judgement).
- TRDA: VX-670 (DM1) is licensed to Vertex (Feb 2023; 10-Q Q3 2026 Note on the Vertex agreement): up to ~$485M milestones
  plus tiered royalties (rate undisclosed; ~10% assumed). Added as a partnered program (half the milestones counted).
  The 10-Q carries going-concern language: noted in cash_note.
- ATRA: market cap used 10.19M outstanding shares; Q3 weighted basic shares were 15.33M (pre-funded and penny warrants,
  incl. the HCRx $0.0001 warrant) -> fd 15.33M. The HCRx liability is repaid from the ex-US Ebvallo royalties/milestones,
  which we already treat as HCRx's, so only the $9.0M payment due Jan 1 2028 stays as debt. Odds: one prior-failure factor
  for both CRLs (the second on trial adequacy, 0.35), single-arm 0.8, manufacturing risk 0.8 (first CRL was third-party
  GMP), FDA Type A alignment 1.3; no cell-therapy uplift (framework now limits it to CAR-T/TCR/TIL oncology).
Material
- ATYR: efzofitimod is an Fc-fusion biologic, not a small molecule.
- NMRA: peak_basis still credited navacaprant (discontinued Jun 15 2026); now NMRA-511 alone.
- RNA: PRKAG2 pool: company cites 1,000-2,000 US patients; ~3K US+EU x 45% x $300K = $405M. +1.13M pre-funded warrants.
- DNTH: one odds figure covered gMG, CIDP and MMN, and 'replication' counted MMN's Ph2 for gMG. Lead = gMG + CIDP
  ($4.5B), MMN its own program (Ph3 not started; $600M).
- YARW: Fast Track is not an agreed registrational path; no efficacy data yet -> base rate (odds_ev empty).
- CUVL: a profitable established product was haircut by 50% launch odds and the category cost model; now valued at its own
  operating margin (franchise, FY26 operating income $27.9M on $64.3M) and 0.6 odds of growing to the $90M peak.
- NRIX: DAYBreak CLL-201 is a pivotal single-arm Ph2 designed for accelerated approval (company release) -> regulator_agreed 1.2.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
P = root / "data/data.json"; D = json.load(open(P)); I = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"

def inp(t): return I[t].setdefault("inputs", {})

# VERA
r = I["VERA"]; r["pos_comm"] = 0.75
r["pos_comm_why"] = "Convenience penalty sits in the $1.25B peak, not here; launch odds = execution: Q3 $10.3M in 12 weeks, ~700 start forms, best outcome data in class (ORIGIN 3 eGFR slope -0.6 vs -5.6), sBLA for full approval under review"
r["peak_basis"] = "IgAN: ~12,500 on drug x $100K = $1.25B, already cut from $1.7B for weekly SC vs oral/monthly rivals (the only place that penalty is charged)"

# NBP
r = I["NBP"]; r["prevalence"] = 105000; r["pool_key_fixed"] = "gastric_cldn_1l_all"; r["pool_key"] = "gastric_cldn_1l_all"
r["peak_sales"] = 1.2e9; r["net_price"] = 150000
r["peak_basis"] = "1L HER2-neg CLDN18.2+ GEA ~105K (US/EU4+UK/JP, company 6-K Aug 2026) x ~12% x ~$95K realized = ~$1.2B gross (NBP 50%)"

# VKTX
r = I["VKTX"]; r["peak_sales"] = 2.5e9; r["net_price"] = 5000
r["peak_basis"] = "Incretins ~$90-100B/yr (tirzepatide $16.1B in Q3 2026, Lilly 8-K); 4th-6th entrant: ~500K pts x ~$5K net = $2.5B"
r["peak_src"] = "https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/"

# TRDA
r = I["TRDA"]
progs = r.setdefault("programs", [])
if not any("VX-670" in str(p.get("name")) for p in progs):
    progs.append({"name": "VX-670 (DM1; licensed to Vertex)", "kind": "pipeline", "stage": "Phase 1/2", "y": 5, "peak": 1.5e9,
                  "ta": "Muscle", "modality": "RNA (siRNA, ASO, mRNA)", "prevalence": 80000,
                  "partner": {"terr": 0, "roy_in": 0.10, "milestones": 2.4e8, "dev_share": 0, "books_sales": "Vertex",
                              "src": "https://www.sec.gov/Archives/edgar/data/1689375/000168937526000064/trda-20260930.htm",
                              "why": "Vertex holds worldwide rights (Feb 2023); up to ~$485M milestones (half counted: much is sales-based) and tiered royalties (rate undisclosed; ~10% assumed)"},
                  "basis": "DM1 ~40K US + ~40K EU; product peak ~$1.5B if it works (Vertex sells); Entrada earns royalties and milestones",
                  "odds_ev": []})
GC = "Q3 2026 10-Q discloses substantial doubt about continuing as a going concern (runway into Q4 2027)."
if GC not in (r.get("cash_note") or ""): r["cash_note"] = ((r.get("cash_note") or "") + " " + GC).strip()

# ATRA
r = I["ATRA"]; inp("ATRA")["fd_shares_m"] = 15.33
if isinstance(r.get("price"), (int, float)): r["mc"] = r["price"] * 15.33e6
r["debt"] = 9.0e6
r["debt_note"] = "$9.0M payment due Jan 1 2028 (8-K). The ~$40M HCRx liability is repaid from the ex-US Ebvallo royalties/milestones we already treat as HCRx's, so it is not counted again."
r["odds_ev"] = [
    {"f": "prior_failure_same_drug", "lr": 0.35, "why": "Two CRLs: Jan 2025 (third-party GMP) and Jan 2026 (ALLELE adequacy); one factor for both", "src": "https://www.sec.gov/Archives/edgar/data/1604464/000119312526010342/"},
    {"f": "single_arm_only", "why": "ALLELE is single-arm vs historical control", "src": "https://www.sec.gov/Archives/edgar/data/1604464/000119312526210413/"},
    {"f": "cmc_risk", "why": "First CRL was a third-party manufacturing finding", "src": "https://www.sec.gov/Archives/edgar/data/1604464/000119312526010342/"},
    {"f": "regulator_agreed", "why": "Type A meeting May 2026 aligned the resubmission; PDUFA Mar 31 2027", "src": "https://www.sec.gov/Archives/edgar/data/1604464/000110465926125171/"}]

# ATYR
I["ATYR"]["modality"] = "Antibody & protein"
I["ATYR"]["moa"] = "Neuropilin-2 (NRP2)-binding Fc-fusion protein (biologic immunomodulator; company Q3 2026 release)"

# NMRA
I["NMRA"]["peak_basis"] = "NMRA-511 alone (V1a antagonist, AD agitation; paused Dec 10 pending funding): ~150K treated x ~$10K = $1.5B. Navacaprant discontinued Jun 15 2026"

# RNA
r = I["RNA"]; r["prevalence"] = 3000; r["peak_sales"] = 4.05e8
r["peak_basis"] = "PRKAG2 syndrome: company cites 1-2K US patients; ~3K US+EU x 45% x $300K = $405M"
fd = inp("RNA").get("fd_shares_m")
if fd and not inp("RNA").get("prefunded_added_r5"):
    inp("RNA")["fd_shares_m"] = round(fd + 1.13, 4); inp("RNA")["prefunded_added_r5"] = True
    if isinstance(r.get("price"), (int, float)): r["mc"] = r["price"] * inp("RNA")["fd_shares_m"] * 1e6

# DNTH
r = I["DNTH"]; r["peak_sales"] = 4.5e9
r["peak_basis"] = "gMG ~8K + CIDP ~7K on drug (US+EU) x ~$300K = $4.5B; MMN valued separately (Ph3 not started)"
r["odds_ev"] = [
    {"f": "rct_ph2_positive", "why": "MaGic randomized Ph2 in gMG positive", "src": "https://www.sec.gov/Archives/edgar/data/1690585/000169058526000039/dnth-ex99_1.htm"},
    {"f": "mechanism_validated", "lr": 1.3, "why": "Complement inhibitors approved in gMG; C1s (sutimlimab) approved in CAD; classical C1s unproven in gMG", "src": "https://www.sec.gov/Archives/edgar/data/1690585/000169058526000039/dnth-ex99_1.htm"}]
progs = r.setdefault("programs", [])
if not any("MMN" in str(p.get("name")) for p in progs):
    progs.append({"name": "DNTH103 in MMN (Ph3 to start 2027)", "kind": "pipeline", "stage": "Phase 2", "y": 5, "peak": 6e8,
                  "ta": "Immuno neuro", "modality": "Antibody & protein", "prevalence": 12000,
                  "basis": "MMN ~2K on drug US+EU x ~$300K",
                  "odds_ev": [{"f": "rct_ph2_positive", "lr": 2.0, "why": "MoMeNtum randomized Ph2: grip +20.7 kPa vs placebo, p<0.0001", "src": "https://www.sec.gov/Archives/edgar/data/1690585/000169058526000051/dnth-ex99_1.htm"}]})

# YARW
r = I["YARW"]; r["odds_ev"] = []; r.pop("pos_chain", None); r.pop("pos_fw", None)
r["peak_basis"] = "Graves' ~300K moderate-severe; ~30K treated x $50K (biologic) = $1.5B; odds = Ph2 base (no efficacy data yet)"

# CUVL
r = I["CUVL"]; r["pos_comm"] = 0.6
r["pos_comm_why"] = "Established and profitable (FY26 revenue US$64.3M, operating income $27.9M, no debt); 0.6 = odds of growing to the $90M peak, the base business is valued at its own margin"
r["franchise"] = {"margin": 0.43, "life_left": 10, "erosion_yrs": 5, "src": "20-F FY Jun 2026: operating income $27.9M on $64.3M revenue (R&D not added back: conservative); afamelanotide implant, no generic entrant expected this decade"}

# NRIX
r = I["NRIX"]; ev = r.setdefault("odds_ev", [])
if not any(e.get("f") == "regulator_agreed" for e in ev):
    ev.append({"f": "regulator_agreed", "lr": 1.2, "why": "DAYBreak CLL-201 is a pivotal single-arm Ph2 designed for accelerated approval (pirtobrutinib's path)", "src": "https://www.sec.gov/Archives/edgar/data/1549595/000154959526000048/nrix-20261013xexx991.htm"})

for t in ("VERA", "NBP", "VKTX", "TRDA", "ATRA", "ATYR", "NMRA", "RNA", "DNTH", "YARW", "CUVL", "NRIX"):
    I[t]["inputs_reviewed"] = TODAY
json.dump(D, open(P, "w"), ensure_ascii=False)

# pool entry for NBP
PP = root / "data/indication-pools.json"; J = json.load(open(PP))
J["indications"].setdefault("gastric_cldn_1l_all", {
    "label": "1L HER2-negative CLDN18.2-positive gastric/GEJ (incl. low expressers)", "aliases": "",
    "us_prevalence": 105000, "eu5_prevalence": 0, "us_incidence": 105000, "treated_share_default": 0.12,
    "kind": "yearly", "class": "oncology",
    "src": "https://www.sec.gov/Archives/edgar/data/1778016/000119312526357819/nbp-ex99_1.htm (US, EU4+UK, Japan combined)", "date": TODAY})
json.dump(J, open(PP, "w"), ensure_ascii=False, indent=1)

# YARW: odds = framework base (empty evidence): set from the framework's own compute
import importlib.util as iu
sp = iu.spec_from_file_location("of", root / "scripts/odds_framework.py"); of = iu.module_from_spec(sp); sp.loader.exec_module(of)
D = json.load(open(P)); I = {r["ticker"]: r for r in D}
r = I["YARW"]
c = of.compute(r.get("stage"), r.get("ta"), r.get("modality"), " ".join(str(r.get(k) or "") for k in ("drug", "moa")), r.get("prevalence"), [], r.get("odds_stage_override"), r.get("pool_key_fixed") or r.get("pool_key"))
if c: r["pos"] = c["pos_base"]; r["pos_base"] = c["pos_base"]
for p in I["TRDA"].get("programs") or []:
    if "VX-670" in str(p.get("name")):
        cp = of.compute(p["stage"], p["ta"], p["modality"], p["name"], p["prevalence"], [], None, None, prog=True)
        if cp: p["pos"] = cp["pos_base"]
json.dump(D, open(P, "w"), ensure_ascii=False)
print("round-5 fixes applied: 12 names")
