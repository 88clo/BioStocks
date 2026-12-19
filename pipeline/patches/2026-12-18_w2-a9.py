"""Dec 18 2026 (wave 2, w2-a9): odds framework evidence for ALEC AVLN COAG FBIO INVA MPLT PBYI SANA TRAX ZLAB,
plus sourced factual fixes found on the way. Idempotent: sets values, never appends. Run scripts/odds_framework.py after.
Framework results within 10 points of the judged pos are accepted (pos := pos_fw); the two larger gaps (COAG HMB-002,
COAG sutacimig) were re-judged and the framework accepted (see val_note)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}

PM = "https://pubmed.ncbi.nlm.nih.gov/"
K8 = {
    "ALEC": "https://www.sec.gov/Archives/edgar/data/1653087/000119312526449813/alec-ex99_1.htm",
    "AVLN": "https://www.sec.gov/Archives/edgar/data/1540171/000119312526457053/ck0001540171-ex99_1.htm",
    "COAG": "https://www.sec.gov/Archives/edgar/data/2114044/000119312526454414/d22670dex991.htm",
    "INVA": "https://www.sec.gov/Archives/edgar/data/1080014/000119312526447366/d177079dex991.htm",
    "MPLT_Q3": "https://www.sec.gov/Archives/edgar/data/1770069/000119312526462061/mplt-ex99_1.htm",
    "MPLT_TL": "https://www.sec.gov/Archives/edgar/data/1770069/000119312526316820/d139086dex991.htm",
    "SANA": "https://www.sec.gov/Archives/edgar/data/1770121/000119312526449791/sana-ex99_1.htm",
    "TRAX": "https://www.sec.gov/Archives/edgar/data/2091349/000119312526445405/trax-ex99_1.htm",
    "ZLAB": "https://www.sec.gov/Archives/edgar/data/1704292/000162828026070517/zlab-2026115x8kex991.htm",
}

EV = {
 "ALEC": [
   {"f": "mechanism_validated", "lr": 1.3, "why": "Targets pyroGlu3-Abeta like approved donanemab; low end: no AL137 human data yet",
    "src": PM + "37459141/"}],
 "AVLN": [
   {"f": "mechanism_validated", "lr": 1.6, "why": "Oral pirfenidone approved in IPF (ASCEND); MIST is PPF, so below default",
    "src": PM + "24836312/"},
   {"f": "single_arm_only", "why": "AP01 efficacy so far is open-label (ATLAS Ph1b, n=91); MIST Ph2b reads 2H27",
    "src": PM + "41866486/"}],
 "COAG": [
   {"f": "mechanism_validated", "lr": 1.3, "why": "VWF-raising prophylaxis approved on ABR (rVWF); HMB-002 ABR 20.1->1.6 but 9 pts, 28 days",
    "src": PM + "35439298/"}],
 "MPLT": [
   {"f": "rct_ph2_positive", "why": "ZEPHYR RCT met PANSS primary: -4.5 vs placebo, p=0.015 (n=307)", "src": K8["MPLT_TL"]},
   {"f": "mechanism_validated", "why": "M1/M4 agonist + peripheral antagonist, as approved KarXT (Cobenfy) in schizophrenia",
    "src": PM + "38104575/"},
   {"f": "small_effect", "lr": 0.8, "why": "Effect size 0.37 (-4.5 PANSS) vs KarXT EMERGENT-2 0.61 (-9.6)", "src": K8["MPLT_TL"]}],
 "SANA": [
   {"f": "mechanism_validated", "lr": 1.3, "why": "Islet replacement approved in T1D (Lantidra 2023); HIP islets only in 1 pt (UP421)",
    "src": PM + "37525584/"},
   {"f": "novel_modality", "why": "First hypoimmune-edited iPSC-derived islet product; no approved precedent", "src": K8["SANA"]},
   {"f": "financing_risk", "lr": 0.8, "why": "Cash $121.7M at 9/30, runway only into mid-2027, before SC451 data", "src": K8["SANA"]}],
 "TRAX": [
   {"f": "rct_ph2_positive", "lr": 1.5, "why": "Randomized Ph1b gluten-challenge cohort: VH:CrD +0.49 vs pbo, p=0.009; small n",
    "src": K8["TRAX"]},
   {"f": "surrogate_risk", "why": "No regulator-accepted registrational endpoint in celiac; late-stage design not yet agreed",
    "src": K8["TRAX"]}],
 "ZLAB": [
   {"f": "mechanism_validated", "why": "DLL3 validated: tarlatamab approved, OS win vs chemo in 2L SCLC (Ph3)", "src": PM + "40454646/"},
   {"f": "single_arm_only", "why": "All zoci efficacy is single-arm Ph1 (1L ORR 81.8%, n=33); DLLEVATE interim 2H27",
    "src": K8["ZLAB"]}],
}
for t, ev in EV.items():
    r = I[t]; r["odds_ev"] = ev; r.pop("pos_override_why", None)

# COAG sutacimig (Phase 3, single-arm SOLARA): FDA recommended a randomized design; company proceeded single-arm.
for pr in I["COAG"].get("programs") or []:
    if pr.get("name", "").startswith("Sutacimig"):
        pr["odds_ev"] = [{"f": "single_arm_only", "lr": 0.6,
                          "why": "SOLARA single-arm vs run-in although FDA recommended a randomized design",
                          "src": K8["COAG"]}]
        pr.pop("pos_override_why", None)
        pr["note"] = ("SOLARA single-arm Ph3 (~75 pts, 24-wk run-in then 48-wk weekly SC; FDA had recommended an RCT) "
                      "initiated Nov 2026; Ph2 LTE ATBR -62% to -84%; ~10K GT+FVII patients x 20% x ~$250K")

# MPLT VISTA (ADP Ph2): no catalog evidence yet (BMS's controlled ADEPT muscarinic data still unreported) -> base rate.

# ---- text that must follow the new odds ----
I["ALEC"]["val_note"] = ("PoS 6% (framework: preclinical neurology base x antibody, x1.3 because AL137's pyroGlu3-Abeta target is "
    "validated by donanemab; no human data yet). Peak $2B: ~10-15% of a $12-15B anti-amyloid market for a later shuttle entrant. "
    "Cash $294M = $138.7M at 9/30 + $100M Genentech upfront + ~$70M net Oct offering - $15M Spur payment (runway into 2H 2029).")
I["COAG"]["val_note"] = ("PoS 49% (framework; was judged 25%): Ph1/2 hematology base for a rare-disease antibody is 43%, and raising "
    "VWF is how approved prophylaxis works (rVWF approved on an open-label ABR study), so HMB-002's ABR 20.1->1.6 counts, "
    "if lightly (9 pts, 28 days). No concrete evidence supports holding it at 25%. Sutacimig 68%: Ph3 hematology base, cut "
    "because FDA recommended a randomized trial and SOLARA is single-arm. Peak unchanged.")
I["MPLT"]["val_note"] = ("27% odds (framework: Ph2 psychiatry base 13%, x1.7 ZEPHYR RCT win, x1.8 mechanism approved as Cobenfy, "
    "x0.8 effect size 0.37 vs KarXT's 0.61). Peak $1.2B (later entrant at ~$15K net). Emraclidine's failure was an M4-only PAM, "
    "not this mechanism.")
I["SANA"]["val_note"] = ("PoS 7% (framework: preclinical cell therapy; x1.3 islet replacement approved (Lantidra) and UP421 shows "
    "HIP islets survive without immunosuppression in 1 patient; x0.8 first hypoimmune iPSC product; x0.8 runway only into "
    "mid-2027). Peak $2.5B kept (a few thousand one-time treatments a year at ~$0.7-1M is conservative).")
I["TRAX"]["val_note"] = ("PoS 20% (framework, was 25%): Ph1/2 base 17% for an antibody, x1.5 for the randomized gluten-challenge win "
    "(small cohort), x0.8 because celiac has no agreed registrational endpoint. Anti-IL-15 AMG 714 missed the same histology "
    "endpoint in 2019, a caution but not a class failure. Peak $2.4B: ~60-80k treated US/EU at ~$35k net for a first "
    "disease-modifying drug.")

# ---- sourced factual fixes ----
# ALEC: the US IND is guided Q2 2027; first-in-human is in Australia (HREC submitted Oct 2026) by Apr 2027 -- no Q1 IND.
I["ALEC"]["call_reason"] = ("Short: after two failed programs, Alector's value rests on a preclinical brain-carrier platform and AL137, "
    "whose first dosing slipped to Apr 2027 (US IND Q2 2027).")
for c in I["ALEC"].get("cat_sched") or []:
    if c.get("e", "").startswith("AL137 IND filing"):
        c["e"] = "AL137 Australian ethics (HREC) clearance ahead of first-in-human"
        c["src"] = K8["ALEC"]
I["ALEC"]["pool_key_fixed"] = "alz_early"   # AL137 targets early amyloid+ AD (peak_basis), not all AD
# COAG: FDA did not endorse a single-arm Ph3; SOLARA started Nov 2026 single-arm after FDA recommended an RCT.
sf = I["COAG"].get("stage_full", "")
I["COAG"]["stage_full"] = sf.replace("Sutacimig (Glanzmann) Phase 3 FDA-endorsed, start 2H 2026.",
    "Sutacimig (Glanzmann) single-arm Ph3 SOLARA initiated Nov 2026 (FDA had recommended a randomized design).").replace(
    "Cash $457.5M at Jun 30 2026 after $346.7M May IPO", "Cash $430.2M at Sep 30 2026 (after $346.7M May IPO)")
for c in I["COAG"].get("cat_sched") or []:
    if "Sutacimab" in c.get("e", ""): c["e"] = c["e"].replace("Sutacimab", "Sutacimig")
# TRAX: cash after the Oct $200M PIPE is $343M pro forma (Q3 release), not $168.0M at Jun 30.
sf = I["TRAX"].get("stage_full", "")
I["TRAX"]["stage_full"] = sf.replace("Cash $168.0M at Jun 30, runway into Q2 2028.",
    "Pro forma cash $343M after the Oct 2026 $200M private placement.")
I["TRAX"]["efficacy"] = I["TRAX"].get("efficacy", "").replace("cash $168.0M at Jun 30, runway into Q2 2028.",
    "pro forma cash $343M after the Oct 2026 $200M private placement.")
# INVA: 2026 US product guidance ($150M+) is "on track", not met (Q3 release); NUZOLVENCE launched.
I["INVA"]["pos_comm_why"] = ("Hospital anti-infectives + vasopressor growing 45% y/y (Q3 US $43.3M); on track for 2026 guidance of "
    "$150M+ US sales; NUZOLVENCE now launched")
d = I["INVA"].get("drug", "")
if "NUZOLVENCE" not in d:
    I["INVA"]["drug"] = d.replace("ZEVTERA)", "ZEVTERA, NUZOLVENCE)")

for t in "ALEC AVLN COAG FBIO INVA MPLT PBYI SANA TRAX ZLAB".split():
    I[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("w2-a9: odds evidence for", ", ".join(EV), "+ COAG sutacimig; fixes ALEC COAG TRAX INVA")
