"""Dec 19 2026, peak arithmetic group pk-g1: sourced r.peak_build for AAPG ALXO AUPH CADL CRSP ENGN GYRE IOVA LENZ MNPR
OKUR PTCT SEPN TGTX VRCA (lead program only). peak = pool x elig x share x price x compliance; `treated` and `net_price`
(effective net per treated patient, compliance included) are set to match the build so consistency_check agrees.
One peak changed: VRCA $300M -> $236M (BCC course priced like a dermatology procedure, not oncology). Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

SEER_CML = "https://seer.cancer.gov/statfacts/html/cmyl.html"          # 9,650 new 2026; 76,692 living with CML (2023)
SEER_PROST = "https://seer.cancer.gov/statfacts/html/prost.html"       # 333,830 new 2026; 69.5% localized
SEER_COMMON = "https://seer.cancer.gov/statfacts/html/common.html"     # melanoma 112,000 new / 8,510 deaths; bladder 84,530; female breast 321,910
PM_SLE = "https://pubmed.ncbi.nlm.nih.gov/33474834/"                   # CDC registries: 204,295 US SLE (2018)
PM_LN = "https://pubmed.ncbi.nlm.nih.gov/36190835/"                    # ~40% of SLE develop LN
PM_MS = "https://pubmed.ncbi.nlm.nih.gov/30770430/"                    # Wallin 2019: 727,344 adults 2010, extrapolated to ~1M 2017
PM_HYPO = "https://pubmed.ncbi.nlm.nih.gov/23737456/"                  # Powers 2013: 58,793 insured US chronic hypopara
PM_PKU = "https://pubmed.ncbi.nlm.nih.gov/32668217/"                   # Hillert 2020: 0.45M PKU worldwide
PM_NMSC = "https://pubmed.ncbi.nlm.nih.gov/25928283/"                  # Rogers 2015: 5,434,193 NMSC US 2012; BCC:SCC 1.0 in Medicare
NIDDK_WD = "https://www.niddk.nih.gov/health-information/liver-disease/wilson-disease/definition-facts"  # 1 in 30,000
DC = "https://www.drugs.com/price-guide/"
IOVA_Q3 = "https://www.sec.gov/Archives/edgar/data/1425205/000110465926123030/tm2628901d1_ex99-1.htm"

B = {
 "AAPG": {"pool": 200000, "pool_what": "people living with CML, US 76.7K (SEER 2023) + EU5 ~75K + China treated ~50K (judged)", "pool_src": SEER_CML,
          "elig": 0.15, "elig_what": "3L+ or T315I (resistant/intolerant to >=2 TKIs)", "elig_src": "judged: ~15% of chronic-phase CML reach 3L or carry T315I",
          "share": 0.20, "share_why": "vs ponatinib and asciminib in 3L/T315I; China leader, US/EU after POLARIS-2",
          "price": 120000, "per": "year", "price_what": "blend: US ~$245K net (ponatinib $287K list), EU ~55% of US, China NRDL ~$15K",
          "price_src": "judged: comparator Iclusig lists $23,940 per 30 tablets = $287K/yr (" + DC + "iclusig)", "region": "US+EU5+CN"},
 "ALXO": {"pool": 35000, "pool_what": "HER2+ metastatic breast cancer patients a year, US ~15K + EU5 ~20K", "pool_src": SEER_COMMON,
          "elig_src": "judged: US 321,910 female breast cancers (SEER 2026) x ~15% HER2+ x ~30% metastatic ~ 15K; EU5 scaled",
          "share": 0.10, "share_why": "add-on CD47 blocker in later-line HER2+ after Enhertu; gastric upside not counted",
          "price": 110000, "per": "year", "price_what": "add-on antibody priced like pertuzumab, ~$150K US net; EU at ~50% of US",
          "price_src": "judged: comparator Perjeta-class add-on antibody ~$150K/yr US net; no evorpacept price yet", "region": "US+EU5"},
 "AUPH": {"pool": 204295, "pool_what": "US people with SLE (CDC National Lupus Registry meta-analysis, 2018)", "pool_src": PM_SLE,
          "elig": 0.40, "elig_what": "lupus nephritis (~40% of SLE)", "elig_src": PM_LN,
          "share": 0.05, "share_why": "oral add-on vs Benlysta/Gazyva and MMF+steroids; ~2.7K pts now",
          "price": 180000, "per": "year", "price_what": "list $18,302 per 180 caps (1 month, 6 caps/day) = $220K/yr, ~18% GTN",
          "price_src": DC + "lupkynis", "compliance": 0.65, "region": "US",
          "note": "run-rate check: 2026 LUPKYNIS ~$315M (+12% y/y in Q3); generic not before Dec 2036"},
 "CADL": {"pool": 333830, "pool_what": "US new prostate cancer cases a year (SEER 2026 estimate)", "pool_src": SEER_PROST,
          "elig": 0.22, "elig_what": "localized intermediate/high-risk treated with radiotherapy",
          "elig_src": "judged: 69.5% localized (SEER) x ~half intermediate/high risk x ~60% choose RT",
          "share": 0.10, "share_why": "add-on to RT for intermediate-risk; urology/rad-onc adoption, no competitor",
          "price": 130000, "per": "course", "price_what": "3 intraprostatic injections, one course; priced like an autologous prostate immunotherapy",
          "price_src": "judged: comparator Provenge (sipuleucel-T) ~$130K list per course; no CAN-2409 price", "region": "US"},
 "CRSP": {"pool": 6000000, "pool_what": "adults with severe hypertriglyceridemia (TG>=500), US ~3M + EU5 ~3M (living)",
          "pool_src": "judged: ~1% of US adults have TG>=500 in NHANES (sHTG cohort PMID 24434825); pool table cites https://www.ahajournals.org/doi/10.1161/CIR.0000000000001303 (not re-fetched)",
          "elig": 0.05, "elig_what": "refractory: TG>=880 or pancreatitis despite statin/fibrate/omega-3",
          "elig_src": "judged: top ~5% of sHTG by severity/pancreatitis history",
          "share": 0.03, "share_why": "one-time edit vs olezarsen/plozasiran injections; ~3% of eligible edited per year",
          "price": 330000, "per": "course", "price_what": "one-time in vivo edit; US ~$400K net, EU ~60% of US",
          "price_src": "judged: no comparator one-time lipid edit; ~5-8 years of APOC3/ANGPTL3 injectables (~$60K/yr)",
          "region": "US+EU5", "note": "steady state yearly treated; backlog of prevalent patients supports early years"},
 "ENGN": {"pool": 84530, "pool_what": "US new bladder cancer cases a year (SEER 2026 estimate)", "pool_src": SEER_COMMON,
          "elig": 0.08, "elig_what": "BCG-unresponsive NMIBC with CIS",
          "elig_src": "judged: ~75% NMIBC x ~35% high-risk x ~30% BCG-unresponsive",
          "share": 0.18, "share_why": "behind TAR-200 and cretostimogene; easy intravesical, no special handling",
          "price": 150000, "per": "year", "price_what": "below Adstiladrin $61.3K/dose x4/yr = $245K list; Anktiva ~$35.8K/dose",
          "price_src": "judged: comparator Adstiladrin lists $61,293 per 4-vial dose (" + DC + "adstiladrin)", "region": "US"},
 "GYRE": {"pool": 2600000, "pool_what": "China chronic hepatitis B patients with diagnosed liver fibrosis (living)",
          "pool_src": "judged: ~2.6M diagnosed per company 10-K market section, as recorded in data/indication-pools.json (not re-fetched)",
          "share": 0.065, "share_why": "first approved anti-fibrotic for CHB; NRDL access, adds to antivirals",
          "price": 3000, "per": "year", "price_what": "NRDL-level China pricing (~RMB 21K/yr), net",
          "price_src": "judged: China NRDL-listed chronic liver drugs ~RMB 15-25K/yr; product sales, Gyre keeps 69.7%", "region": "CN",
          "note": "product sales; Gyre's economic share 69.7% applied elsewhere"},
 "IOVA": {"pool": 18500, "pool_what": "advanced melanoma progressing after anti-PD-1 a year (~deaths): US 8,510 (SEER) + EU5 ~10K",
          "pool_src": SEER_COMMON,
          "elig": 0.55, "elig_what": "fit for TIL: resectable lesion, ECOG 0-1, can tolerate IL-2",
          "elig_src": "judged: TIL trial eligibility excludes ~45% (brain mets, PS, organ function)",
          "share": 0.30, "share_why": "only approved post-PD-1 cell therapy; ATC capacity limits; EU after 2027",
          "price": 430000, "per": "course", "price_what": "US ~$515K list, ~$480K net; EU/UK ~60% of US; Q3 US Amtagvi $102M",
          "price_src": "judged: US Amtagvi ~$102M/qtr on ~200 infusions/qtr (" + IOVA_Q3 + ")", "region": "US+EU5"},
 "LENZ": {"pool": 128000000, "pool_what": "US adults with presbyopia (living)",
          "pool_src": "judged: LENZ cites ~128M US presbyopes (https://ir.lenz-tx.com); pool table cites https://www.nei.nih.gov/learn-about-eye-health/eye-health-data-and-statistics (not re-fetched)",
          "share": 0.002, "share_why": "cash-pay drops vs free readers; Vuity precedent; ~38K paid Rx in Q3",
          "price": 400, "per": "year", "price_what": "~$68 net per pack x ~6 packs/yr (Q3: $2.6M on 38K paid Rx)",
          "price_src": "judged: Q3 2026 product revenue $2.6M on ~38K paid prescriptions (company Q3 release)", "region": "US"},
 "MNPR": {"pool": 22000, "pool_what": "Wilson disease patients, US+EU5 (1 in 30,000 x ~670M people)", "pool_src": NIDDK_WD,
          "share": 0.15, "share_why": "once-daily vs trientine/penicillamine/zinc; neuro-Wilson focus; slow switches",
          "price": 100000, "per": "year", "price_what": "US ~$140K net (trientine brands list $100-300K/yr), EU ~50% of US",
          "price_src": "judged: comparator branded trientine (Cuvrior/Syprine) US list >$100K/yr", "region": "US+EU5",
          "note": "genetic studies suggest 1 in 7,000 carry causal ATP7B variants (NIDDK): upside; pays Alexion royalty"},
 "OKUR": {"pool": 112000, "pool_what": "HR+/HER2- metastatic breast cancer reaching 2L a year, US ~50K + EU5 ~62K",
          "pool_src": SEER_COMMON, "elig": 0.40, "elig_what": "PIK3CA-mutant (~40% of HR+/HER2- advanced)",
          "elig_src": "judged: ~40% PIK3CA-mutant in SOLAR-1 / INAVO120 screening (review PMID 40642892)",
          "share": 0.10, "share_why": "crowded: inavolisib, alpelisib, capivasertib, STX-478, RLY-2608",
          "price": 130000, "per": "year", "price_what": "per treated patient: ~10 months on drug at oral PI3K price; EU ~55% of US",
          "price_src": "judged: comparator Piqray/Itovebi ~$25K/month US list; ~30% GTN", "region": "US+EU5"},
 "PTCT": {"pool": 450000, "pool_what": "people with PKU worldwide (living)", "pool_src": PM_PKU,
          "elig": 0.25, "elig_what": "diagnosed, managed and in reimbursed markets (US, EU, LatAm, ME)",
          "elig_src": "judged: PTC markets cover ~1/4 of the world PKU population",
          "share": 0.05, "share_why": "vs Kuvan/generic sapropterin, Palynziq, diet; >2K on Sephience in Q3",
          "price": 270000, "per": "year", "price_what": "US list $534 per 1 g packet (60 mg/kg/d adult ~$0.9M/yr); blended net ~$270K",
          "price_src": DC + "sephience", "region": "global",
          "note": "run-rate check: Q3 2026 Sephience $182M on >2K patients (~$360K annualized per patient)"},
 "SEPN": {"pool": 150000, "pool_what": "chronic hypoparathyroidism, US ~77K (59K insured adults 2008) + EU5 ~75K (judged)", "pool_src": PM_HYPO,
          "elig": 0.50, "elig_what": "inadequately controlled on calcium + active vitamin D",
          "elig_src": "judged: about half of chronic hypopara patients uncontrolled or symptomatic on conventional therapy",
          "share": 0.20, "share_why": "oral vs daily-injection Yorvipath; first oral PTH1R agonist, Phase 1",
          "price": 100000, "per": "year", "price_what": "US ~$140K net (discount to injectable PTH), EU ~50% of US",
          "price_src": "judged (unsourced today): Yorvipath (TransCon PTH) US list reported ~$280K+/yr", "region": "US+EU5"},
 "TGTX": {"pool": 1000000, "pool_what": "US adults with MS (Wallin 2019: 727K in 2010, ~1M extrapolated)", "pool_src": PM_MS,
          "elig": 0.20, "elig_what": "on anti-CD20 therapy (Ocrevus/Kesimpta/Briumvi)",
          "elig_src": "judged: ~200K US MS patients on anti-CD20s", "share": 0.17,
          "share_why": "1-hour infusion twice a year vs Ocrevus/Kesimpta; subcutaneous Ocrevus competes",
          "price": 58000, "per": "year", "price_what": "list $11,566 per 150 mg vial x 6 vials/yr = $69K; ~15% GTN",
          "price_src": DC + "briumvi", "region": "US",
          "note": "run-rate check: Q3 2026 revenue $240M (~$1B/yr, +52% y/y)"},
 "VRCA": {"pool": 2700000, "pool_what": "US basal-cell carcinomas a year (~half of 5.43M NMSC, 2012; BCC:SCC 1:1)", "pool_src": PM_NMSC,
          "elig": 0.05, "elig_what": "poor surgical candidates or cosmetically sensitive facial lesions",
          "elig_src": "judged: most BCC is excised/Mohs; ~5% need or prefer a non-surgical option",
          "share": 0.07, "share_why": "intratumoral injection vs surgery, imiquimod, hedgehog inhibitors",
          "price": 25000, "per": "course", "price_what": "a few injections per lesion; well below vismodegib (~$14K/month); Mohs ~$1-2K",
          "price_src": "judged: no comparator intratumoral BCC drug; priced vs hedgehog-inhibitor months", "region": "US"},
}
BASIS = {
 "VRCA": "BCC 2.7M/yr US x 5% non-surgical x 7% share x $25K/course = $236M (was $300M at $110K)",
 "AUPH": "LN 82K US (40% of 204K SLE) x 5% x $180K net x 65% on drug = $478M; generic >=2036",
 "PTCT": "Sephience: 450K PKU worldwide x 25% in markets x 5% x ~$270K blended net = $1.5B",
 "SEPN": "Hypopara 150K US+EU5 x 50% uncontrolled x 20% oral share x $100K blended net = $1.5B",
}
PEAK = {"VRCA": 236e6}
for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    if t in PEAK: r["peak_sales"] = PEAK[t]
    if t in BASIS: r["peak_basis"] = BASIS[t]
    r["treated"] = round(b["pool"] * b.get("elig", 1) * b["share"])
    r["net_price"] = round(b["price"] * b.get("compliance", 1))
    r["inputs_reviewed"] = REV
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g1 peak builds applied:", len(B))
