"""Dec 18 2026 (engine gaps): retire judged sales multiples (r.ps_mult) where the DCF inputs exist, and structure PRTA's
partnered programs.

Established businesses -> r.franchise (the DCF at the company's own cash operating margin before R&D; see dcf-assumptions
'franchise'). Margin = (operating income + D&A + R&D) / revenue, trailing 12 months to Sep 30 2026, SEC XBRL companyconcept
(OperatingIncomeLoss, DepreciationDepletionAndAmortization / AmortizationOfIntangibleAssets, ResearchAndDevelopmentExpense,
revenue). life_left = years of exclusivity left (judged from LOE / generic-entry dates), erosion_yrs = how fast sales fall after.
Growing launches -> the standard category DCF (ps_mult removed). A multiple stays only with ps_mult_why.

PRTA (10-K FY2025, filed Feb 27 2026, Note 7): BMS-986446 (anti-MTBR tau, Ph2 TargetTau-1, BMS global rights): up to $562.5M
regulatory and sales milestones and tiered royalties high single digit to high teens. Coramitug (ATTR-CM, Ph3 CLEOPATTRA,
sold to Novo Nordisk 2021): up to $1.23B total, ~$100M earned, the rest development and sales milestones, no royalty."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
SRC = "SEC XBRL TTM to 2026-09-30"
FR = {
    "AMPH": dict(margin=0.39, life_left=10, erosion_yrs=10, src=f"{SRC}: op. income $139.7M + D&A $59.4M + R&D $92.3M on $745.8M revenue; injectable generics: a going concern where new launches offset price erosion, so a long life and a slow fade"),
    "COLL": dict(margin=0.43, life_left=8, erosion_yrs=5, src=f"{SRC}: op. income $124.1M + intangible amortization $229.2M on $815.2M revenue; Xtampza ER patents to ~2036 and Jornay growing offset the declining pain products"),
    "HRMY": dict(margin=0.49, life_left=4, erosion_yrs=2, src=f"{SRC}: op. income $219.4M + amortization $23.8M + R&D $237.6M on $989.4M revenue; WAKIX generic entry ~Jan 2030 under settlements"),
    "HALO": dict(margin=0.51, life_left=10, erosion_yrs=5, src=f"{SRC}: op. income $674.2M + D&A $128.6M + R&D $108.7M on $1,802M revenue; ENHANZE royalties run on partner products launched 2024-2026 into the mid-2030s, then step down"),
    "KRYS": dict(margin=0.61, life_left=9, erosion_yrs=5, src=f"{SRC}: op. income $227.5M + R&D $59.5M on $470.0M revenue; VYJUVEK biologic exclusivity to ~2035"),
    "EBS":  dict(margin=0.27, life_left=6, erosion_yrs=5, src="FY26 guidance (Nov 2 2026): $600-645M revenue, $110-140M adj. EBITDA, + R&D $41.2M (SEC TTM); biodefense contracts and declining OTC NARCAN"),
    "AMRN": dict(margin=0.0, life_left=3, erosion_yrs=3, src=f"{SRC}: op. loss $32.0M + amortization $2.6M + R&D $19.0M on $176.1M revenue (cash margin ~-6%, taken as 0): genericized Vascepa"),
}
for t, f in FR.items():
    r = I[t]; r["franchise"] = f; r.pop("ps_mult", None); r.pop("ps_mult_why", None)
I["KRYS"]["one_time"] = False  # VYJUVEK is a repeat-dose topical gel, not a one-time therapy
for t in ("RYTM", "ASND"):  # growing rare-disease launches: the standard category DCF fits
    I[t].pop("ps_mult", None)
KEEP = {
    "PTGX": "Royalty and profit-share revenue on two partnered launches (icotrokinra with J&J, rusfertide with Takeda) still ramping; TTM revenue includes milestones; terms to be structured in partners.json",
    "FBIO": "Holding company with no consolidated product revenue (Journey Medical is listed separately): value is cash, royalties and the stake, so the multiple applies to nothing",
    "PHAR": "IFRS filer (no SEC XBRL margins); Ruconest mature and Joenja growing; 3x reviewed Dec 18 (long/short review group 2)",
    "CRMD": "DefenCath's TDAPA add-on payment ended in 2026 and Melinta is being integrated: no clean post-TDAPA margin in filings yet (TTM margin overstates it)",
    "SIGA": "Lumpy government procurement (TPOXX BARDA/international orders): a quarter's revenue is not a run-rate",
    "AKBA": "Auryxia generic decline plus Vafseo's post-TDAPA reset in 2027: no stable margin yet",
    "KMDA": "IFRS filer (20-F); plasma-derived portfolio at roughly mid-20s% EBITDA margin, so 2x sales is about 8x EBITDA",
    "SRPT": "Elevidys restrictions and the ESSENCE confirmatory result make the decline rate the key judgement; R&D-heavy P&L in transition after the 2025 restructuring; 1.5x reviewed Dec 18 (group 4)",
    "HRTX": "Pending acquisition by CorMedix: the price tracks the deal terms",
}
for t, why in KEEP.items():
    if isinstance(I[t].get("ps_mult"), (int, float)): I[t]["ps_mult_why"] = why
r = I["PRTA"]; progs = [q for q in (r.get("programs") or []) if q.get("name") not in ("BMS-986446 (tau, BMS)", "Coramitug (ATTR-CM, Novo Nordisk)")]
progs += [
    {"name": "BMS-986446 (tau, BMS)", "kind": "pipeline", "stage": "Phase 2", "y": 5, "peak": 3.0e9, "pos": 0.08,
     "partner": {"terr": 0, "roy_in": 0.13, "milestones": 281e6, "dev_share": 0, "books_sales": "BMS",
                 "src": "10-K FY2025 Note 7", "why": "BMS global rights; up to $562.5M regulatory and sales milestones (half counted: the rest is sales-based) and tiered high-single to high-teen royalties (~13%)"},
     "basis": "Early AD anti-tau antibody; product peak ~$3B if it works; tau antibodies have failed before, so Ph2 odds held at 8%"},
    {"name": "Coramitug (ATTR-CM, Novo Nordisk)", "kind": "pipeline", "stage": "Phase 3", "y": 3, "peak": 1.5e9, "pos": 0.35,
     "partner": {"terr": 0, "roy_in": 0, "milestones": 565e6, "dev_share": 0, "books_sales": "Novo Nordisk",
                 "src": "10-K FY2025 Note 7", "why": "Sold to Novo Nordisk (2021): $1.23B total, ~$100M earned; ~$1.13B left in development and sales milestones (half counted), no royalty"},
     "basis": "Ph3 CLEOPATTRA in ATTR-CM; amyloid depleter with a positive Ph2 cardiac signal; milestones only"},
]
r["programs"] = progs; r["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("ps_mult retire: franchise", len(FR), "| category DCF 2 | kept", len(KEEP), "| PRTA programs", len(progs))
