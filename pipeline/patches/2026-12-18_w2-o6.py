"""Dec 18 2026, wave 2 (w2-o6): full review of 12 Watch/Avoid names - ACOG ASMB CAPR CTOR EXEL IMNM LBRX MNPR PBLS RLAY TECX VYGR.
Each name rebuilt from Q3 2026 10-Q / 8-K Ex.99.1 filings and later 8-Ks, then compared with our inputs. Evidence for the odds
framework is recorded as r.odds_ev / p.odds_ev (scripts/odds_framework.py turns it into pos); approved leads get a judged
pos_comm with pos_comm_why. Idempotent: every edit sets a value or replaces a list by key. Run the odds framework after this."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
REV = "2026-12-18"
SEC = "https://www.sec.gov/Archives/edgar/data/"
S = {  # primary sources
 "ACOG_10Q": SEC + "1655923/000121390026118702/ea0310541-10q_alpha.htm",
 "ASMB_ER": SEC + "1426800/000119312526458314/asmb-ex99_1.htm",
 "CAPR_CRL": SEC + "1133869/000110465926130730/capr-ex99d1.htm",
 "CAPR_1214": SEC + "1133869/000110465926136787/capr-ex99d1.htm",
 "CTOR_1203": SEC + "1851484/000121390026126483/ea031442301ex99-1.htm",
 "CTOR_1209": SEC + "1851484/000121390026128067/ea0314700-8k_citius.htm",
 "EXEL_ER": SEC + "939767/000093976726000114/exel20260930exhibit991.htm",
 "IMNM_ER": SEC + "1472012/000119312526453556/imnm-ex99_1.htm",
 "IMNM_BMS": SEC + "1472012/000119312526413217/d114908d8k.htm",
 "LBRX_ER": SEC + "1691082/000119312526449887/d167920dex991.htm",
 "MNPR_NDA": SEC + "1645469/000143774926039299/ex_1056184.htm",
 "MNPR_ER": SEC + "1645469/000143774926036385/ex_1043550.htm",
 "PBLS_ER": SEC + "1657677/000119312526456892/ck0001657677-ex99_1.htm",
 "RLAY_ER": SEC + "1812364/000119312526447250/rlay-ex99_1.htm",
 "RLAY_1207": SEC + "1812364/000119312526488894/rlay-ex99_1.htm",
 "RLAY_1214": SEC + "1812364/000119312526495912/rlay-ex99_1.htm",
 "TECX_ER": SEC + "1681087/000119312526449965/tecx-ex99_1.htm",
 "VYGR_1210": SEC + "1640266/000119312526492671/d70198d8k.htm",
 "VYGR_ER": SEC + "1640266/000119312526467226/d184454dex991.htm",
 "VYGR_10Q": SEC + "1640266/000119312526449719/vygr-20260930.htm",
}
PM = lambda i: f"https://pubmed.ncbi.nlm.nih.gov/{i}/"

def cats(t, fn):
    I[t]["cat_sched"] = [c for c in (fn(c) for c in I[t].get("cat_sched") or []) if c]
def has(c, s): return s in (c.get("e") or "")
def addcat(t, c):
    if not any(x.get("e") == c["e"] for x in I[t].get("cat_sched") or []): I[t].setdefault("cat_sched", []).append(c)
def prog(t, name_key, P):
    L = [x for x in I[t].get("programs") or [] if name_key not in x.get("name", "")]
    L.append(P); I[t]["programs"] = L
def setp(t, name_key, **kw):
    for x in I[t].get("programs") or []:
        if name_key in x.get("name", ""): x.update(kw)

# ---------------- ACOG: approved; launch odds judged; text matched the call (said "Long" while the model says Avoid)
r = I["ACOG"]
r["rev_q"] = 7777002.0  # Q3 2026 total revenue (US $7.75M + China $0.03M), 10-Q
r["pos_comm"] = 0.55
r["pos_comm_why"] = "ZUNVEYL US sales $7.75M in Q3 (~$31M/yr, +31% q/q), ~21% of a $150M peak ~18 months into launch"
r["call_reason"] = "ZUNVEYL US sales grew ~31% q/q to $7.75M in Q3; a better-tolerated galantamine against generic donepezil caps the peak near $150M, which the price already reflects."

# ---------------- ASMB: post-quarter Gilead $75M; peak re-based (a $100K net price is a unit error for a herpes suppressant)
r = I["ASMB"]
r["cash"] = 389300000.0
r["cash_note"] = "Sep 30 2026 $314.3M + $75M Gilead collaboration extension fee received Nov 2026 (8-K Ex.99.1 Nov 12)"
r["net_price"] = 6000
r["peak_sales"] = 400000000.0
r["peak_basis"] = "~65K suppressive users US+EU5 on a weekly branded HPI x ~$6K net; Gilead sells, ASMB 40% US"
r["odds_ev"] = [
 {"f": "mechanism_validated", "why": "HPI class: pritelivir beat placebo (NEJM 2014) and valacyclovir (JAMA 2017) on HSV-2 shedding", "src": PM("24428466")}]
cats("ASMB", lambda c: None if c.get("e") == "Gilead GS-1179 Ph2 start (recurrent genital herpes)" else c)
addcat("ASMB", {"t": "1Q27", "e": "ABI-6250 Phase 2 start in cholestatic liver disease (PBC/PSC)", "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up"})
prog("ASMB", "ABI-6250 in chronic hepatitis delta", {
 "name": "ABI-6250 in chronic hepatitis delta (oral NTCP entry inhibitor; Ph2 dosing started Q3 2026; Gilead holds an option)",
 "kind": "pipeline", "stage": "Phase 2", "y": 5, "peak": 300000000.0, "pos": 0.3, "pool_key": "hdv", "ta": "Infectious viral",
 "note": "~6K treated HDV pts US+EU5 x ~$50K; valued as owned - economics if Gilead opts in are not disclosed",
 "odds_ev": [{"f": "mechanism_validated", "why": "NTCP entry inhibition validated: bulevirtide Ph3 MYR301 (NEJM 2023), approved in the EU", "src": PM("37345876")}]})
prog("ASMB", "ABI-6250 in PBC/PSC", {
 "name": "ABI-6250 in PBC/PSC (Ph2 start 1Q27; FDA Study May Proceed)", "kind": "pipeline", "stage": "Phase 2", "y": 6,
 "peak": 400000000.0, "pos": 0.15, "pool_key": "cholestatic", "ta": "Liver",
 "note": "NTCP inhibition is untested in cholestasis; base rate only"})

# ---------------- CAPR: stage text was unparseable ("CRL (Nov 2026)") so the model did not value the company at all
r = I["CAPR"]
r["stage"] = "Phase 3 (2nd CRL Nov 20 2026; Type A meeting 1Q27; a new trial is likely)"
r["yrs_appr"] = 4
r["peak_basis"] = "~3K DMD pts US+EU on chronic infusions x $300K net"
r["odds_ev"] = [
 {"f": "prior_failure_same_drug", "lr": 0.3, "why": "Two CRLs: FDA found the evidence of effectiveness insufficient (Nov 20 2026)", "src": S["CAPR_CRL"]}]
cats("CAPR", lambda c: dict(c, st="done", out="CRL Nov 20 2026 (second CRL)", dd="2026-11-20", src=S["CAPR_CRL"]) if has(c, "Nov 22, 2026 PDUFA") else c)
r["val_note"] = "Second CRL Nov 20: insufficient evidence of effectiveness; a new trial is the likely path (stage set to Phase 3). Interim CEO Kristi Elliott from Dec 11; 45% workforce cut saves ~$14M a year."

# ---------------- CTOR: approved; launch odds judged; Dec 2026 financing added
r = I["CTOR"]
r["pos_comm"] = 0.25
r["pos_comm_why"] = "Run-rate ~$6M vs a $100M peak a year into launch; units +82%/month in fiscal Q1 but mogamulizumab is entrenched"
r["cash"] = 23260000.0
r["cash_note"] = "Jun 30 2026 $16.56M + Dec 9 2026 $4.0M equity (~$3.7M net) + $3.0M loan Tranche 4A; Sep 30 balance not yet reported (10-K due)"
r["debt"] = 35050000.0
r["debt_note"] = "Notes $6.4M + due to Citius Pharma $10.0M + license payable $15.65M (6/30/26) + $3.0M Avenue Tranche 4A (Dec 9 2026)"
r["call_reason"] = "Fiscal Q1-to-date (Oct-Nov) 960 wholesaler units already beat the 792 of fiscal Q4, but run-rate is ~$6M a year, it raised $7M at $0.56 in Dec, and mogamulizumab dominates CTCL."

# ---------------- EXEL: the $5B lead peak priced every zanzalintinib indication at the mCRC filing's odds; split by indication
r = I["EXEL"]
r["peak_sales"] = 700000000.0
r["peak_basis"] = "3L+ mCRC ~55K/yr US+EU5; ~12K treated x ~$75K US / $35K EU (~4.5 months on drug)"
r["odds_ev"] = [
 {"f": "small_effect", "why": "STELLAR-303 ITT OS 10.9 vs 9.4 mo (HR 0.80); the NLM co-primary was not significant", "src": S["EXEL_ER"]}]
prog("EXEL", "Cabozantinib ex-US royalties", {
 "name": "Cabozantinib ex-US royalties (Ipsen, Takeda): $51.8M in Q3 2026", "kind": "marketed", "royalty": True, "yrs_left": 5,
 "peak": 207000000.0, "pos": 1.0, "y": 0, "note": "Q3 2026 royalty revenue x4; ~5 years left to the 2030-31 cabozantinib cliff (judged)"})
prog("EXEL", "Zanzalintinib + nivolumab in 1L non-clear-cell RCC", {
 "name": "Zanzalintinib + nivolumab in 1L non-clear-cell RCC (STELLAR-304 Ph3 vs sunitinib, topline 1Q27)", "kind": "pipeline",
 "stage": "Phase 3", "y": 2, "peak": 400000000.0, "pos": 0.55, "pool_key": "rcc",
 "odds_ev": [{"f": "mechanism_validated", "why": "Cabozantinib beat sunitinib in papillary RCC (PAPMET randomized Ph2)", "src": PM("37407886")}]})
prog("EXEL", "Zanzalintinib + belzutifan in advanced RCC", {
 "name": "Zanzalintinib + belzutifan in advanced RCC (Merck-run LITESPARK-033/034 Ph3)", "kind": "pipeline",
 "stage": "Phase 3", "y": 4, "peak": 1200000000.0, "pos": 0.55, "pool_key": "rcc",
 "note": "Successor to CABOMETYX in RCC before its 2030-31 cliff; Merck sponsors, each company sells its own drug",
 "odds_ev": [{"f": "mechanism_validated", "why": "VEGFR/MET TKI validated in RCC: cabozantinib beat everolimus (METEOR)", "src": PM("26406150")}]})
prog("EXEL", "Zanzalintinib in advanced NET", {
 "name": "Zanzalintinib in advanced NET (STELLAR-311 Ph2/3 vs everolimus)", "kind": "pipeline",
 "stage": "Phase 2/3", "y": 3, "peak": 300000000.0, "pos": 0.4,
 "odds_ev": [{"f": "mechanism_validated", "why": "Cabozantinib beat placebo in pretreated NET (CABINET Ph3)", "src": PM("39282913")}]})
prog("EXEL", "Zanzalintinib +/- pembrolizumab in MRD+ resected CRC", {
 "name": "Zanzalintinib +/- pembrolizumab in MRD+ resected CRC (STELLAR-316 Ph3, started Aug 2026)", "kind": "pipeline",
 "stage": "Phase 3", "y": 5, "peak": 800000000.0, "pos": 0.35, "note": "New adjuvant setting; base rate only"})
r["call_reason"] = "Zanzalintinib mCRC NDA under review (OS HR 0.80, PDUFA Mar 3 2027) - a modest ~$0.7B indication; the rest of the franchise (nccRCC topline 1Q27, RCC with belzutifan, NET, MRD+ CRC) is valued by indication at its own odds."
cats("EXEL", lambda c: None if has(c, "STELLAR-304 (nccRCC vs sunitinib) topline") and c.get("st") == "done" else
     (dict(c, e="Zanzalintinib NET (STELLAR-311) and RCC (LITESPARK-033/034) readouts", t="2027+", d="2028-12-31", lab="2027-28") if has(c, "HNSCC / RCC readouts") else c))

# ---------------- IMNM: exact PDUFA; BMS royalty buyout (Oct 2) - 4.43M new shares and $20M cash out
r = I["IMNM"]
r["inputs"]["fd_shares_m"] = 118.07
r["mc"] = round(r["price"] * 118.07e6, 0)
r["mc_note"] = "118.07M shares (10-Q cover Nov 4 2026) incl. 4.43M issued to BMS Oct 2 2026"
r["cash"] = 441600000.0
r["cash_note"] = "Sep 30 2026 $461.6M less $20.0M paid to BMS Oct 2 2026 for the royalty/milestone buyout"
r["catalyst"] = "Varegacestat desmoid PDUFA Apr 28, 2027"
cats("IMNM", lambda c: dict(c, e="Varegacestat desmoid PDUFA Apr 28, 2027", t="Apr 28 '27", s="2027-04-28", d="2027-04-28", lab="Apr 28 '27") if has(c, "PDUFA") else c)
r["call_reason"] = "RINGSIDE (n=156) cut progression risk 84% and hit every key endpoint; PDUFA Apr 28 2027, EMA validated the MAA, and the Oct 2026 BMS deal removed all royalties. Nirogacestat is the incumbent."
r["odds_ev"] = [
 {"f": "mechanism_validated", "lr": 1.3, "why": "Gamma-secretase inhibition approved in desmoid (nirogacestat, DeFi Ph3); filed base already counts most", "src": PM("36884323")}]
prog("IMNM", "IM-1021", {
 "name": "IM-1021 (ROR1 ADC) in B-cell lymphoma: ORR 64% (7/11) in DLBCL, Ph1", "kind": "pipeline", "stage": "Phase 1", "y": 6,
 "peak": 500000000.0, "pos": 0.08, "pool_key": "lbcl", "note": "Early single-arm Ph1; base rate"})

# ---------------- LBRX: net price above Cobenfy's list price for a US amisulpride; EU amisulpride is generic
r = I["LBRX"]
r["net_price"] = 15000
r["peak_sales"] = 900000000.0
r["peak_basis"] = "~60K US pts x ~$15K net (branded oral antipsychotic); EU amisulpride is generic"
r["odds_ev"] = [
 {"f": "rct_ph2_positive", "lr": 2.0, "why": "Ph2 placebo-controlled 4-week trial in acute schizophrenia significant at all doses", "src": S["LBRX_ER"]},
 {"f": "mechanism_validated", "why": "Engineered amisulpride; amisulpride is a widely used D2/D3 antipsychotic outside the US", "src": S["LBRX_ER"]},
 {"f": "high_placebo", "why": "Placebo response in acute schizophrenia trials has risen and sinks some Ph3s", "src": ""}]
r["val_note"] = "Peak $0.9B: a US amisulpride in a mostly generic antipsychotic market; NOVA-2 Ph3 topline 1H 2027; cash runway beyond Q2 2029."
r["call_reason"] = "NOVA-2 Ph3 topline 1H 2027 after a positive Ph2 at all doses; a branded amisulpride faces generics and KarXT, and the price already assumes success."
prog("LBRX", "LB-102 in bipolar I depression", {
 "name": "LB-102 in bipolar I depression (ILLUMINATE-1 Ph2, topline 1Q28)", "kind": "pipeline", "stage": "Phase 2", "y": 5,
 "peak": 500000000.0, "pos": 0.15, "note": "Base rate; MDD adjunct Ph2 starts early 2027"})

# ---------------- MNPR: evidence chain (surrogate primary endpoint; AstraZeneca dropped it after regulator talks)
r = I["MNPR"]
r["odds_ev"] = [
 {"f": "surrogate_risk", "why": "FoCus primary endpoint is copper mobilization, a lab surrogate, not a clinical outcome", "src": S["MNPR_NDA"]},
 {"f": "prior_failure_same_drug", "why": "AZ dropped it (2023) after 2 Ph2 copper studies missed and regulator talks", "src": "https://www.fiercebiotech.com/biotech/astrazeneca-dumps-855m-near-approval-rare-disease-drug-after-talks-regulators"}]

# ---------------- PBLS: both Q4 catalysts happened; stage odds from the FDA-aligned Phase 3; peak on the IMNM patient math
r = I["PBLS"]
cats("PBLS", lambda c: dict(c, st="done", out="ESMO 2026: ORR 72.2% (13/18) at 32 weeks, DCR 100% (n=46), no TRAE discontinuations", dd="2026-10-18", src=S["PBLS_ER"]) if has(c, "mature desmoid") else
     (dict(c, st="done", out="FDA aligned on dose, regimen and PEDESTAL Ph3 design", dd="2026-11-12", src=S["PBLS_ER"]) if c.get("e") == "FDA Ph3 alignment" else c))
r["odds_stage_override"] = "p3"
r["odds_ev"] = [
 {"f": "single_arm_only", "why": "All efficacy is single-arm Ph1/2 (ORR 72% at 32 weeks, n=18)", "src": S["PBLS_ER"]},
 {"f": "regulator_agreed", "why": "FDA alignment on dose, regimen and the randomized PEDESTAL Ph3 design", "src": S["PBLS_ER"]}]
r["net_price"] = 320000
r["peak_sales"] = 700000000.0
r["peak_basis"] = "~5-6K desmoid pts on systemic therapy US+EU; ~2.2K x ~$320K (GSI-parity price)"
r["val_note"] = "Peak $0.7B: desmoid has two GSIs (Ogsiveo ORR 41%; varegacestat 56%, HR 0.16); best-in-class activity, Ph3 reads 2029. Odds from the Ph3 stage (FDA-aligned). FAP, ACP, HCC are options."
r["call_reason"] = "Pair short vs IMNM: a $4.3B value for a desmoid drug (ORR 72%, n=18) whose Ph3 starts 1H 2027 and reads in 2029, two years after IMNM's approval."

# ---------------- RLAY: lead peak re-based (EU at US price); 1L triplet added; vascular-anomaly program re-tagged
r = I["RLAY"]
r["peak_sales"] = 1700000000.0
r["peak_basis"] = "2L PIK3CA HR+ mBC ~45K/yr US+EU5; ~30% share x ~11 mo: US ~6K x $180K + EU ~7.5K x $80K"
r["odds_ev"] = [
 {"f": "mechanism_validated", "why": "PI3Ka inhibition validated in PIK3CA-mutant HR+ mBC (inavolisib INAVO120 Ph3)", "src": PM("39476340")},
 {"f": "biomarker_selected", "lr": 1.3, "why": "PIK3CA-mutant population only", "src": S["RLAY_ER"]},
 {"f": "single_arm_only", "why": "Zovegalisib efficacy so far is single-arm Ph1/2 (mPFS 11.1 mo)", "src": S["RLAY_ER"]}]
r["catalyst"] = "ReDiscover-2 (2L Ph3) full enrollment mid-2027; 1L triplet Ph3 start early 2027; vascular-anomaly registrational topline end-2027"
setp("RLAY", "vascular anomalies", name="Zovegalisib in PIK3CA vascular anomalies (PROS + LM): VRR 75% (24/32), ASH Dec 14 2026; FDA-confirmed accelerated-approval path, topline end-2027",
     ta="Blood/vascular anomalies", odds_stage_override="p3",
     odds_ev=[{"f": "mechanism_validated", "why": "PI3Ka inhibition approved in PROS (alpelisib, EPIK-P1, accelerated approval)", "src": PM("37634128")},
              {"f": "regulator_agreed", "why": "FDA confirmed a pooled PROS+LM accelerated-approval path (Dec 2026)", "src": S["RLAY_1214"]},
              {"f": "single_arm_only", "why": "Single-arm Ph2 (ReInspire) with volumetric response by central review", "src": S["RLAY_1214"]}])
prog("RLAY", "1L HR+/HER2- PIK3CA-mut triplet", {
 "name": "Zovegalisib + atirmociclib (Pfizer, investigational) + ET in 1L HR+/HER2- PIK3CA-mut triplet Ph3 (start early 2027)",
 "kind": "pipeline", "stage": "Phase 3", "y": 5, "peak": 1500000000.0, "pos": 0.45,
 "note": "~16K US 1L PIK3CA-mut pts/yr; ~25% share, ~1.5 yrs on drug; also depends on atirmociclib's own approval",
 "odds_ev": [{"f": "mechanism_validated", "why": "PI3Ka inhibitor added to 1L CDK4/6 + ET improved outcomes (inavolisib INAVO120)", "src": PM("39476340")},
             {"f": "biomarker_selected", "lr": 1.3, "why": "PIK3CA-mutant population only", "src": S["RLAY_1207"]},
             {"f": "single_arm_only", "why": "Triplet data so far are single-arm Ph1/2 cohorts", "src": S["RLAY_1207"]}]})
cats("RLAY", lambda c: dict(c, e="ReDiscover triplet (zovegalisib + atirmociclib + ET) data update", t="2027", s="2027-01-01", d="2027-12-31", lab="2027", note="re-guided to 2027 (Q3 2026 release)") if has(c, "ReDiscover updated Ph1/2") else c)
addcat("RLAY", {"t": "mid-2027", "e": "ReDiscover-2 (2L Ph3) full enrollment", "s": "2027-05-01", "d": "2027-08-31", "lab": "mid-27", "p": 2, "st": "up"})
addcat("RLAY", {"t": "end-2027", "e": "ReInspire vascular-anomalies registrational topline", "s": "2027-10-01", "d": "2027-12-31", "lab": "YE27", "p": 4, "st": "up"})

# ---------------- TECX: evidence chain for TX45 in PH-HFpEF
r = I["TECX"]
r["odds_ev"] = [
 {"f": "class_failure", "lr": 0.6, "why": "Serelaxin (same RXFP1 agonism) failed RELAX-AHF-2; vasodilators have failed in PH-HFpEF", "src": PM("31433919")},
 {"f": "single_arm_only", "why": "TX45 efficacy so far is an open-label single-dose Ph1b hemodynamic study", "src": S["TECX_ER"]}]
r["val_note"] = "Base rate x relaxin's failure in acute HF and vasodilators' failure in PH-HFpEF. TENX's levosimendan Ph3 in this population also failed; APEX (PVR endpoint, enrollment completed June 2026) reads by end Jan 2027."

# ---------------- VYGR: VY7523 failed tau-PET and was discontinued Dec 10; lead is now VY1706 (one-time AAV)
r = I["VYGR"]
r["drug"] = "VY1706 - IV tau-silencing AAV gene therapy (VY7523 anti-tau antibody discontinued Dec 10 2026)"
r["stage"] = "Phase 1 (first patient dosing pending)"
r["net_price"] = 300000
r["peak_basis"] = "One-time IV AAV: ~6.7K early-AD pts a year US+EU x ~$300K"
r["catalyst"] = "VY1706 first patient dosing (pending enrollment); initial acute safety 1Q27"
cats("VYGR", lambda c: dict(c, st="done", out="Missed the tau-PET key secondary; VY7523 discontinued", dd="2026-12-10", src=S["VYGR_1210"]) if has(c, "VY7523") else c)
addcat("VYGR", {"t": "1Q27", "e": "VY1706 initial acute safety data", "k": 1, "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up"})
addcat("VYGR", {"t": "~1 yr after dosing", "e": "VY1706 CSF tau biomarker data (capsid validation)", "s": "2027-10-01", "d": "2028-06-30", "lab": "2028", "p": 3, "st": "up"})
r["odds_ev"] = [
 {"f": "class_failure", "lr": 0.6, "why": "Tau antibodies failed (semorinemab, gosuranemab, tilavonemab; VY7523 missed tau-PET Dec 2026)", "src": S["VYGR_1210"]},
 {"f": "novel_modality", "why": "First IV blood-brain-barrier AAV in Alzheimer's; no patient dosed yet", "src": S["VYGR_ER"]}]
r["val_note"] = "VY7523 failed tau-PET (Dec 10) and was dropped; VY1706 has not dosed a patient. Trades below its $132M cash. Neurocrine FA royalties valued as a program."
r["call_reason"] = "VY7523 missed its tau-PET endpoint and was discontinued (Dec 10); the stock trades below its $132M cash, and value rests on VY1706 (undosed) and partner royalties."
prog("VYGR", "NBIB-'223", {
 "name": "NBIB-'223 (Friedreich ataxia AAV, Neurocrine) - Ph1 start expected in coming months; royalties to Voyager",
 "kind": "pipeline", "stage": "Preclinical", "y": 7, "peak": 600000000.0, "pos": 0.05, "pool_key": "fa", "modality": "Gene therapy",
 "note": "FA ~11K US+EU5, one-time AAV; Skyclarys is the bar",
 "partner": {"terr": 0, "roy_in": 0.14, "milestones": 0, "dev_share": 0, "books_sales": "Neurocrine", "src": S["VYGR_10Q"],
             "why": "Neurocrine pays royalties low-teens to high-teens (US), high-single to mid-teens (ex-US), ~14%; milestones not counted"}})

for t in "ACOG ASMB CAPR CTOR EXEL IMNM LBRX MNPR PBLS RLAY TECX VYGR".split():
    I[t]["inputs_reviewed"] = REV
    if I[t].get("odds_ev"): I[t].pop("pos_override_why", None)
json.dump(D, open(p, "w"), ensure_ascii=False)

tp = root / "data/theses.json"; T = json.load(open(tp)); th = T["theses"]
if "ACOG" in th:
    th["ACOG"]["th_view"] = I["ACOG"]["call_reason"]
if "PBLS" in th:
    th["PBLS"]["th_view"] = I["PBLS"]["call_reason"]
    th["PBLS"]["th_cat"] = "PEDESTAL Ph3 start (1H 2027) and IMNM's PDUFA (Apr 28 2027). We would cover if activity in a larger Wnt-driven tumor (colorectal, liver) appears."
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-o6 review applied: ACOG ASMB CAPR CTOR EXEL IMNM LBRX MNPR PBLS RLAY TECX VYGR")
