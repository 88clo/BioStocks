"""Dec 18 2026 (wave 2, w2-a7): odds framework evidence for AKBA ATYR CCCC ENGN IMVT LYCA OLMA RNAC TENX XFOR,
plus sourced factual fixes. Idempotent. Run scripts/odds_framework.py afterwards (it turns odds_ev into pos_fw / pos)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}

SEC = "https://www.sec.gov/Archives/edgar/data/"
ATYR_Q3 = SEC + "1339970/000133997026000076/atyr-ex99_1.htm"
CCCC_Q3 = SEC + "1662579/000162828026070560/exhibit991q32026earnings.htm"
ENGN_NOV = SEC + "1980845/000119312526456703/engn-ex99_1.htm"
IMVT_BATO = SEC + "1764013/000176401325000037/exhibit9912025319.htm"
IMVT_Q = SEC + "1764013/000176401326000121/exhibit9912026119.htm"
LYCA_Q3 = SEC + "1806540/000162828026076810/lyciaex991.htm"
OLMA_Q3 = SEC + "1750284/000119312526454403/olma-ex99_1.htm"
OLMA_NAME = SEC + "1750284/000119312526458572/olma-ex99_1.htm"
RNAC_Q3 = SEC + "1453687/000145368726000110/exhibit991_earningsrelease.htm"
TENX_Q3 = SEC + "34956/000119312526448517/d33477dex991.htm"
XFOR_ID = SEC + "1501697/000150169726000084/ex991_x4presentation.htm"
AKBA_Q3 = SEC + "1517022/000151702226000083/q32026pr.htm"
PM = "https://pubmed.ncbi.nlm.nih.gov/"

EV = {
 "ATYR": [
   {"f": "prior_failure_same_drug", "lr": 0.3, "why": "EFZO-FIT Ph3 missed steroid-taper primary (p=0.33); FVC flat overall (p=0.79)", "src": ATYR_Q3},
   {"f": "regulator_agreed", "why": "FDA aligned on the FVC-primary Ph3 protocol in restrictive-lung sarcoidosis (Q3 2026)", "src": ATYR_Q3},
   {"f": "financing_risk", "lr": 0.7, "why": "Ph3 only with a partner; $50.3M cash after a ~60% headcount cut", "src": ATYR_Q3}],
 "CCCC": [
   {"f": "mechanism_validated", "lr": 2.0, "why": "IKZF1/3 degradation is how len/pom work in MM; mezigdomide 41% ORR in triple-class-refractory", "src": PM + "37646702/"},
   {"f": "single_arm_only", "why": "Ph1 53% ORR and MOMENTUM (n~100, IRC ORR) are both single-arm", "src": CCCC_Q3}],
 "ENGN": [
   {"f": "pivotal_positive", "lr": 3, "why": "LEGEND pivotal cohort: 56% any-time CR (n=120); 12-mo CR 24%, at the Adstiladrin bar, not above", "src": ENGN_NOV}],
 "IMVT": [
   {"f": "mechanism_validated", "lr": 2.2, "why": "FcRn approved in MG/CIDP; sister mAb batoclimab met its MG Ph3 (MG-ADL -5.6) and CIDP Ph2b", "src": IMVT_BATO}],
 "LYCA": [
   {"f": "mechanism_validated", "lr": 1.5, "why": "Anti-IgE (omalizumab) proven in food allergy RCT (OUtMATCH); deeper depletion's gain unproven", "src": PM + "38407394/"},
   {"f": "novel_modality", "lr": 0.8, "why": "First antibody-small molecule cataLYTAC degrader in clinic; healthy-volunteer PD only", "src": LYCA_Q3}],
 "OLMA": [
   {"f": "mechanism_validated", "lr": 1.5, "why": "Oral SERD beat SOC ET in 2L (EMERALD, HR 0.70 all / 0.55 ESR1m); wild-type benefit weaker", "src": PM + "35584336/"}],
 "RNAC": [
   {"f": "rct_ph2_positive", "lr": 1.3, "why": "Ph2b RCT n=26: MGC>=5 responders 67% vs 27% (p=0.047), small and fragile", "src": PM + "41514038/"},
   {"f": "high_placebo", "lr": 0.8, "why": "27% placebo responders in Ph2b; MG trials carry large placebo MG-ADL responses", "src": PM + "41514038/"},
   {"f": "novel_modality", "lr": 0.85, "why": "No mRNA (non-integrating) CAR-T approved in any disease; outpatient, no lymphodepletion", "src": RNAC_Q3}],
 "TENX": [
   {"f": "prior_failure_same_drug", "lr": 0.3, "why": "LEVEL Ph3 missed primary (6MWD +3.5m, p=0.63) and KCCQ key secondary; only a subgroup signal", "src": TENX_Q3}],
 "XFOR": [
   {"f": "mechanism_validated", "lr": 1.8, "why": "CXCR4 antagonism raised ANC in the 4WHIM Ph3 and won WHIM approval (2024)", "src": PM + "40223492/"},
   {"f": "single_arm_only", "why": "Chronic-neutropenia efficacy so far from an open-label Ph2 (ANC rises)", "src": XFOR_ID},
   {"f": "surrogate_risk", "lr": 0.8, "why": "4WARD co-primary annualized infection rate is untested in a controlled CN trial", "src": XFOR_ID}],
}
OVR = {  # judged pos kept or reset, with the evidence for differing from the framework
 "ATYR": (0.10, "Base assumes a funded Ph3; this one has no partner and rests on a post-hoc n=44 FVC subgroup (overall FVC p=0.79)"),
 "CCCC": (0.25, "Ph2 base counts exploratory Ph2s; MOMENTUM is an IRC-ORR n~100 single-arm AA design in post-TCE MM, where ~30-40% ORR has won AA"),
 "IMVT": (0.65, "pos spans a 4-indication $4B peak: Graves'/MG ~80% (fw), CIDP reads 2028, D2T RA path unagreed after mixed Ph2b; CLE Ph2b failed"),
 "RNAC": (0.60, "Ph2b is n=26 at p=0.047 (one responder from a miss); cell-therapy uplift comes from oncology CAR-Ts, not placebo-controlled autoimmune trials"),
 "XFOR": (0.55, "4WARD needs ANC and infection-rate primaries; infection benefit untested in controlled CN; N cut 176->126 after FDA Type C"),
}
for t, ev in EV.items():
    r = I[t]; r["odds_ev"] = ev
    if t in OVR: r["pos"], r["pos_override_why"] = OVR[t]
    else: r.pop("pos_override_why", None)

# stage text says Phase 2, but LEGEND's pivotal cohort has read out and the BLA starts YE2026: treat as Ph3 read
I["ENGN"]["odds_stage_override"] = "p3"

# approved lead: launch odds judged
a = I["AKBA"]
a["pos_comm"] = 0.4
a["pos_comm_why"] = "Vafseo $14.8M in Q3 (destocking) vs $21.3M Q2; $100M peak needs ~7x patients at the post-TDAPA bundle price"
a["efficacy"] = a["efficacy"].replace("Vafseo revenue: FY2025 $227.3M (+49% YoY); Q1'26 $15.8M, Q2'26 $21.3M and growing sequentially;",
    "Vafseo net revenue: Q1'26 $15.8M, Q2'26 $21.3M, Q3'26 $14.8M (inventory reduction at largest customer; patients +8.1% QoQ);")
a["call_reason"] = "Vafseo fell to $14.8M in Q3 on destocking while patients rose 8%; VOICE showed fewer hospitalizations vs ESAs; the Jan 2027 move from TDAPA into the bundle is the key test."
a["eff_src_url"] = AKBA_Q3

# sourced factual fixes
I["OLMA"]["name"] = "Olema Oncology, Inc."  # renamed Nov 12 2026 (8-K)
I["OLMA"]["name_src"] = OLMA_NAME
l = I["LYCA"]
l["stage_full"] = l["stage_full"].replace("IPO priced Oct 22 2026 at $18, 17.64M shares, $317.5M gross; trading began Oct 23.",
    "IPO priced Oct 22 2026 at $18: 20.286M shares incl. the full option, $365.2M gross (~$335M net); trading began Oct 23.")
l["stage_full"] = l["stage_full"].replace("runway guided into 2H 2029", "runway guided into 2030")
l["val_note"] = "Odds 15%: Phase 1 base rate; IgE is validated in food allergy (Xolair) and one 70 mg dose removed 96% of IgE, but there are no patient data and catalytic degraders are a new modality."
x = I["TENX"]
x["call_reason"] = "Ph3 LEVEL missed its primary and key secondary (Aug 2026); odds 20% (failed-Ph3 framework). Value now rests on an enriched LEVEL-2 built on a subgroup signal that FDA has not yet endorsed; Type C feedback is next."
x["val_note"] = "20% odds; Ph3 missed, a subgroup needs a new trial."

for t in list(EV) + ["AKBA"]:
    I[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False)
print("w2-a7: odds evidence for", ", ".join(EV), "| overrides:", ", ".join(OVR), "| AKBA pos_comm, OLMA name, LYCA IPO")
