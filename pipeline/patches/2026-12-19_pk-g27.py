"""Dec 19 2026, peak arithmetic group pk-g27: ALT ATYR CABA CRMD ELVN GUTS IONS LEGN MNOV ODTX PRTA SCTX TENX VOR.
Sets r.peak_build (pool x eligible x share x net price, each with a source) for the lead program, and keeps
peak_sales / net_price / treated / peak_basis consistent with that arithmetic. Idempotent.
Peaks changed on our own arithmetic: ODTX $3.0B -> $1.4B, SCTX $5.0B -> $3.15B, VOR $3.0B -> $2.0B.
Net prices restated (peak unchanged within 15%): ALT, CABA, CRMD, ELVN, LEGN, MNOV, PRTA, TENX, VOR."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"
DC = "https://www.drugs.com/price-guide/"
AHA = "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001303"

B = {
 "ALT": dict(pool=22_000_000, pool_what="US adults with MASH (living, 2026; 16.5M in 2015 rising to 27M by 2030)", pool_src="https://doi.org/10.1002/hep.29466",
     elig=0.07, elig_what="F2-F3 fibrosis (~35%) and diagnosed/under specialist care (~20%)", elig_src="judged: Rezdiffra label population F2-F3; most MASH undiagnosed",
     share=0.04, share_why="3rd-line entrant behind Wegovy and Rezdiffra; FGF21s and other duals coming",
     price=14000, per="year", price_what="priced near GLP-1 obesity (~$16K list), ~15% net discount", price_src=f"judged: comparators Wegovy (MASH-approved) ~$16K/yr list ({DC}wegovy), Rezdiffra WAC $47.4K/yr ({DC}rezdiffra)",
     region="US"),
 "ATYR": dict(pool=150_000, pool_what="US adults living with sarcoidosis (~60 per 100K)", pool_src="https://doi.org/10.1513/AnnalsATS.201511-760OC",
     elig=0.3, elig_what="symptomatic pulmonary sarcoid on chronic steroids (steroid-sparing candidates)", elig_src="judged: ~90% pulmonary, roughly a third need long-term therapy",
     share=0.05, share_why="first approved biologic but modest effect; methotrexate/infliximab used off-label",
     price=100000, per="year", price_what="orphan biologic ~$125K list, ~20% net discount", price_src=f"judged: comparator Acthar Gel (labelled for sarcoidosis) ({DC}acthar)",
     region="US"),
 "CABA": dict(pool=90_000, pool_what="adults living with idiopathic inflammatory myopathy, US+EU5 (14-17 per 100K)", pool_src="https://doi.org/10.1002/mus.23302",
     elig=0.25, elig_what="refractory DM/ASyS/IMNM after steroids + immunosuppressant/IVIg", elig_src="judged: rese-cel trial entry criteria; ~25% refractory",
     share=0.07, share_why="one-time CAR-T: ~7% of refractory pool infused a year at peak; site capacity",
     price=400000, per="course", price_what="US ~$450K net (oncology CAR-T WAC ~$465K+), EU5 ~65% of US; blended", price_src=f"judged: comparator Carvykti launch WAC $465K ({DC}carvykti)",
     region="US+EU5", note="one-time therapy; yearly infusions drawn from a prevalent backlog"),
 "CRMD": dict(pool=80_000, pool_what="US hemodialysis patients dialysing through a central venous catheter", pool_src="https://www.usrds.org/annual-data-report/",
     share=0.25, share_why="big dialysis chains (Fresenius, USRC, IRC) kept use after TDAPA ended",
     price=5000, per="year", price_what="post-TDAPA add-on $2.37/unit 2H26, 2027 average 'at least double' -> ~$5K/pt-yr", price_src="judged from Q3 2026 call (DefenCath $12M underlying in Q3): https://nasdaq.com/articles/cormedix-crmd-q3-2026-earnings-call-transcript",
     region="US", note="DefenCath only; Melinta/REZZAYO hospital portfolio is separate"),
 "ELVN": dict(pool=150_000, pool_what="people living with CML, US+EU5+JP (US from SEER, ex-US scaled by population)", pool_src="https://seer.cancer.gov/statfacts/html/cmyl.html",
     elig=0.3, elig_what="2L+ (switch for resistance or intolerance)", elig_src="judged: ~30% of chronic-phase patients leave 1L TKI",
     share=0.3, share_why="best-in-class 2L+ if ENABLE-2 wins; Scemblix and generic TKIs entrenched",
     price=140000, per="year", price_what="US ~$210K net (Scemblix list ~$262K/yr less 20%), EU5/JP ~$70K; blended", price_src=f"{DC}scemblix ($21,854 per 60 x 40mg)",
     region="US+EU5+JP"),
 "GUTS": dict(pool=100_000_000, pool_what="US adults with obesity (40.3%, NHANES 2021-23)", pool_src="https://www.cdc.gov/nchs/products/databriefs/db508.htm",
     elig=0.02, elig_what="stopping a GLP-1 after weight loss in a given year (~2M)", elig_src="judged: ~6-8M US on GLP-1s for weight, roughly a third stop each year",
     share=0.01, share_why="endoscopic procedure; GI capacity, coverage and Category III CPT limit uptake",
     price=15000, per="course", price_what="one procedure ~$15K net (device + facility), cash-pay heavy early", price_src="judged: endoscopic bariatric procedures (ESG) cost ~$15-20K self-pay; Revita CPT 1122T from 2027",
     region="US", note="procedures a year; repeat treatments not modelled"),
 "IONS": dict(pool=3_600_000, pool_what="US adults with sHTG (TG > 500 mg/dL)", pool_src="https://www.fiercepharma.com/pharma/ionis-scores-landmark-fda-label-expansion-tryngolza",
     elig=0.28, elig_what="high-risk sHTG (~1M, incl. ~500K with TG > 880)", elig_src="https://www.fiercepharma.com/pharma/ionis-slashes-tryngolzas-price-tag-down-ahead-anticipated-expansion-wider-shtg-market",
     share=0.06, share_why="first sHTG label with pancreatitis benefit; plozasiran close behind; slow launch",
     price=30000, per="year", price_what="list cut to $40K/yr (Apr 2026), ~25% net discount", price_src="https://www.fiercepharma.com/pharma/ionis-slashes-tryngolzas-price-tag-down-ahead-anticipated-expansion-wider-shtg-market",
     region="US", note="TRYNGOLZA only; DAWNZERA and royalties are separate programs"),
 "LEGN": dict(pool=63_000, pool_what="new multiple myeloma cases a year, US+EU5 (US ~36K SEER, EU5 ~27K)", pool_src="https://seer.cancer.gov/statfacts/html/mulmy.html",
     elig=0.45, elig_what="reach 2L+ lenalidomide-exposed and fit for CAR-T", elig_src="judged: CARTITUDE-4 population; ~half of patients reach 2L fit",
     share=0.4, share_why="leading BCMA CAR-T; bispecifics and anito-cel compete; run-rate $2.8B and growing",
     price=410000, per="course", price_what="US WAC $465K at launch (now higher), EU5 lower; blended net", price_src=f"{DC}carvykti",
     region="US+EU5", note="product sales; J&J profit split applied elsewhere"),
 "MNOV": dict(pool=60_000, pool_what="people living with ALS, US+EU5 (US 29.8K, 2018 CRC estimate)", pool_src="https://doi.org/10.1080/21678421.2023.2245858",
     share=0.12, share_why="oral add-on to riluzole/edaravone; few options after Relyvrio withdrawal",
     price=48000, per="year", price_what="US ~$60K net, EU5 ~60% of US; blended", price_src="judged: below Relyvrio's ~$158K/yr list and Radicava ORS; old generic molecule (Ketas) limits price",
     region="US+EU5"),
 "ODTX": dict(pool=1_800_000, pool_what="people living with UC, US+EU5 (US ~1.07M = 45% of 2.39M IBD)", pool_src="https://doi.org/10.1053/j.gastro.2023.07.003",
     elig=0.2, elig_what="moderate-severe UC needing advanced therapy", elig_src="judged: ~40% moderate-severe, about half on advanced drugs",
     share=0.12, share_why="new oral mechanism vs Rinvoq, Zeposia, Velsipity, obefazimod, IL-23s",
     price=32000, per="year", price_what="US ~$40K net (oral S1P/JAK list $75-90K, ~50% off), EU5 ~50%; blended", price_src=f"judged: comparator Velsipity list ~$79K/yr ({DC}velsipity)",
     region="US+EU5"),
 "PRTA": dict(pool=1_800_000, pool_what="people living with Parkinson's, US+EU5 (US ~1.0M, Marras 2018; EU5 ~0.8M)", pool_src="https://doi.org/10.1038/s41531-018-0058-0",
     elig=0.3, elig_what="early PD (H&Y 1-2, within ~3 years of diagnosis)", elig_src="judged: PADOVA/Ph3 entry criteria",
     share=0.035, share_why="IV monthly antibody with modest slowing; access and infusion burden",
     price=23000, per="year", price_what="US ~$28K net (anti-amyloid mAbs $26.5-32K list, Medicare-heavy), EU5 lower", price_src=f"judged: comparator Leqembi $26.5K/yr list ({DC}leqembi)",
     region="US+EU5", note="Roche product sales; Prothena's royalty/milestones applied elsewhere"),
 "SCTX": dict(pool=35_000_000, pool_what="adults with coronary heart disease, US+EU5 (US ~20M, AHA)", pool_src=AHA,
     elig=0.3, elig_what="LDL-C above goal despite statin", elig_src="judged: ~30% of treated ASCVD not at goal",
     share=0.005, share_why="one-time edit per year: 0.5% of eligible treated a year; VERVE-102 and oral PCSK9s compete",
     price=60000, per="course", price_what="one-time ~10 yrs of PCSK9 net; US ~$75K, EU5 ~$40K; blended", price_src=f"judged: comparator Repatha list ~$5.9K/yr ({DC}repatha)",
     region="US+EU5", note="one-time therapy; patients a year"),
 "TENX": dict(pool=6_700_000, pool_what="US adults with heart failure", pool_src=AHA,
     elig=0.4, elig_what="HFpEF (~half) with pulmonary hypertension (83% of HFpEF)", elig_src="https://doi.org/10.1016/j.jacc.2008.11.051",
     share=0.0018, share_why="needs RHC-confirmed PH-HFpEF at PH centres; few diagnosed",
     price=40000, per="year", price_what="between HF drugs (Verquvo ~$7K) and PAH drugs ($100K+); ~10% net discount", price_src=f"judged: comparator Verquvo ({DC}verquvo) and PAH orals ({DC}uptravi)",
     region="US"),
 "VOR": dict(pool=200_000, pool_what="people living with MG, US+EU5 (US 37 per 100K = ~124K; EU5 ~76K)", pool_src="https://doi.org/10.1002/mus.28006",
     elig=0.4, elig_what="generalized MG inadequately controlled on standard therapy (biologic candidates)", elig_src="judged: ~85% generalized, about half need advanced therapy",
     share=0.2, share_why="third mechanism after FcRn and complement; subQ weekly; crowded",
     price=125000, per="year", price_what="US ~$160K net (below FcRn/complement), EU5 ~60%; blended", price_src="judged: comparator Vyvgart ~$225K/yr in ICER review (https://icer.org/assessment/myasthenia-gravis-2021/)",
     region="US+EU5"),
}
BASIS = {
 "ALT": "22M US MASH x 7% F2-F3 diagnosed x 4% x $14K net = $860M (~$800M)",
 "ATYR": "150K US sarcoid x 30% on chronic steroids x 5% x $100K = $225M (~$210M)",
 "CABA": "90K IIM US+EU5 x 25% refractory x 7%/yr x $400K one-time = $630M (~$700M)",
 "CRMD": "80K US catheter HD pts x 25% x ~$5K post-TDAPA = $100M (DefenCath)",
 "ELVN": "150K CML US+EU5+JP x 30% 2L+ x 30% x $140K blended = $1.9B; Scemblix comparator",
 "GUTS": "100M US obese x 2% stopping GLP-1/yr x 1% x $15K/procedure = $300M",
 "IONS": "3.6M US sHTG x 28% high-risk x 6% x $30K net ($40K list) = $1.8B",
 "LEGN": "63K MM/yr US+EU5 x 45% CAR-T-fit 2L+ x 40% x $410K = $4.65B; J&J split",
 "MNOV": "60K ALS US+EU5 x 12% x $48K blended = $350M",
 "ODTX": "1.8M UC US+EU5 x 20% advanced x 12% x $32K blended = $1.4B (cut from $3B)",
 "PRTA": "1.8M PD US+EU5 x 30% early x 3.5% x $23K blended = $435M (Roche sales)",
 "SCTX": "35M CHD US+EU5 x 30% not at goal x 0.5%/yr x $60K one-time = $3.15B",
 "TENX": "6.7M US HF x 40% PH-HFpEF x 0.18% x $40K = $193M",
 "VOR": "200K MG US+EU5 x 40% biologic-eligible x 20% x $125K = $2.0B (cut from $3B)",
}
PEAK = {"ODTX": 1.4e9, "SCTX": 3.15e9, "VOR": 2.0e9}

for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    if t in PEAK: r["peak_sales"] = PEAK[t]
    r["net_price"] = b["price"]
    r["treated"] = round(b["pool"] * b.get("elig", 1) * b["share"] * b.get("compliance", 1))
    if t in BASIS: r["peak_basis"] = BASIS[t]
    r["inputs_reviewed"] = REV
    calc = b["pool"] * b.get("elig", 1) * b["share"] * b["price"] * b.get("compliance", 1)
    assert abs(calc / r["peak_sales"] - 1) <= 0.15, (t, calc, r["peak_sales"])
    assert len(b["share_why"]) <= 90 and len(b["price_what"]) <= 90 and len(r.get("peak_basis") or "") <= 90, t
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g27: peak_build set for", len(B), "tickers")
