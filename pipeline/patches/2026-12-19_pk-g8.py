"""Dec 19 2026, peak arithmetic group pk-g8: ACHV ANL AVXL CGEN CUVL ETRA HUMA IVVD LXEO NBTX OVID RANI SLGL TRVI WHWK.
Writes r.peak_build (pool x eligible x share x net price, each with a source or a stated judgement) for the lead program.
Where the sourced arithmetic disagreed with the stored peak, the peak / net price / basis follow the arithmetic:
  OVID $1.0B -> $510M (net price reset to the cenobamate comparator, ~$15K not $40K);
  NBTX product peak $1.5B -> $830M (peak_sales is now the PRODUCT peak; partners.json product_peak follows, royalty applied there);
  AVXL / RANI / SLGL / CUVL net price corrected, peak unchanged. Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
pp = root / "data/partners.json"; PA = json.load(open(pp))
REV = "2026-12-19"

SEER = "https://seer.cancer.gov/statfacts/html/"
B = {
 "ACHV": {"pool": 28_800_000, "pool_what": "US adults who smoke cigarettes (11.6%, 2022), living", "pool_src": "https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html",
          "elig": 0.5, "elig_what": "make a quit attempt in a given year", "elig_src": "judged: CDC reports about half of adult smokers try to quit each year",
          "share": 0.06, "share_why": "~1/3 of quit attempts use a drug; cytisinicline ~1 in 5 of those vs generic varenicline",
          "price": 1200, "per": "course", "price_what": "12-week course; brand Chantix ~$500+/mo list, generic varenicline far less",
          "price_src": "judged: comparator varenicline (https://www.drugs.com/price-guide/varenicline); ~$400/mo net premium for tolerability",
          "region": "US", "note": "Courses per year (one per treated quit attempt). EU/other excluded."},
 "ANL": {"pool": 104_880, "pool_what": "US deaths a year from pancreatic (51,980) + colorectal (52,900) cancer, 2025 est.", "pool_src": SEER + "pancreas.html ; " + SEER + "colorect.html",
         "elig": 0.7, "elig_what": "RAS-mutant (PDAC ~92%, CRC ~50%), deaths as proxy for advanced 2L+", "elig_src": "judged: KRAS/NRAS mutation rates in PDAC and CRC",
         "share": 0.08, "share_why": "Ph1 follower behind daraxonrasib and other pan-RAS agents; NSCLC upside excluded",
         "price": 170000, "per": "course", "price_what": "~8 months on drug; KRAS G12C pills list ~$20K+/mo, ~15% net discount",
         "price_src": "judged: comparator Krazati (https://www.drugs.com/price-guide/krazati)", "region": "US"},
 "AVXL": {"pool": 7_200_000, "pool_what": "Americans 65+ living with Alzheimer's dementia (2025)", "pool_src": "https://www.alz.org/alzheimers-dementia/facts-figures",
          "elig": 0.35, "elig_what": "diagnosed early-stage (MCI due to AD / mild dementia)", "elig_src": "judged: roughly a third of the living AD population is at the mild stage",
          "share": 0.04, "share_why": "oral, no MRI/infusions vs anti-amyloid IV; modest, contested efficacy",
          "price": 20000, "per": "year", "price_what": "Leqembi WAC $26,500/yr (Kisunla ~$32K); oral at ~25% below list net",
          "price_src": "judged: comparator Leqembi WAC $26,500/yr (Eisai launch PR, Jan 2023)", "region": "US"},
 "CGEN": {"pool": 20_890, "pool_what": "US new ovarian cancer cases a year (2025 est.)", "pool_src": SEER + "ovary.html",
          "elig": 0.5, "elig_what": "relapse platinum-sensitive and respond to platinum (maintenance setting)", "elig_src": "judged: ~70-80% relapse, ~60-70% of first relapses platinum-sensitive",
          "share": 0.2, "share_why": "maintenance after 2L platinum; PARPi already used in 1L for many",
          "price": 170000, "per": "course", "price_what": "~10 months of an IO antibody; Keytruda ~$200K/yr list, ~15% net off",
          "price_src": "judged: comparator Keytruda (https://www.drugs.com/price-guide/keytruda)", "region": "US"},
 "CUVL": {"pool": 8000, "pool_what": "EPP patients US+EU (~1 per 100K; range 1/75K-1/200K), living", "pool_src": "https://rarediseases.org/rare-diseases/erythropoietic-protoporphyria/ ; https://pubmed.ncbi.nlm.nih.gov/23114748/",
          "elig": 0.85, "elig_what": "adults (label 18+), diagnosed", "elig_src": "judged: SCENESSE adult label; EPP presents in childhood",
          "share": 0.12, "share_why": "implant every 2 months at specialist centres; new oral rivals (dersimelagon, bitopertin)",
          "price": 110000, "per": "year", "price_what": "blended US (~4-6 implants/yr) and EU (fewer, lower-priced implants)",
          "price_src": "judged: FY26 revenue A$94M (~US$65M) on several hundred treated patients implies ~$90-110K/pt-yr",
          "region": "US+EU", "note": "Approved; FY26 run-rate ~US$65M, peak $90M = growth in EU and US."},
 "ETRA": {"pool": 12_600, "pool_what": "US diagnosed sHLH cases a year (2025; growing ~11.5%/yr)", "pool_src": "https://www.sec.gov/Archives/edgar/data/0002088082/000119312526395670/d61940d424b4.htm",
          "share": 0.24, "share_why": "first-line malignancy-HLH (~45% of cases) plus some others; steroids/etoposide entrenched",
          "price": 150000, "per": "course", "price_what": "8-week antibody course in hospital; emapalumab (Gamifant) HLH courses cost more",
          "price_src": "judged: comparator emapalumab (Gamifant) list; orphan acute course, small net discount",
          "region": "US", "note": "Acute: yearly incidence (424B4 prospectus). T/NK lymphoma upside excluded."},
 "HUMA": {"pool": 140_000, "pool_what": "US new hemodialysis vascular accesses a year (incident HD + replacements)", "pool_src": "https://usrds-adr.niddk.nih.gov/",
          "elig": 0.5, "elig_what": "graft candidates: no suitable fistula or failed fistula maturation", "elig_src": "judged: fistula non-maturation common, esp. women; ~half need a graft or a redo",
          "share": 0.4, "share_why": "vs ePTFE graft and fistula; needs dialysis label and add-on reimbursement",
          "price": 18000, "per": "course", "price_what": "one vessel; Symvess (trauma) $29,500/unit; dialysis priced lower to compete",
          "price_src": "judged: comparator Symvess $29,500 (https://humacyte.gcs-web.com/news-releases/news-release-details/humacyte-provides-update-commercial-launch-and-pricing-symvesstm)",
          "region": "US"},
 "IVVD": {"pool": 7_000_000, "pool_what": "US immunocompromised adults (2.7% of adults), living", "pool_src": "https://pubmed.ncbi.nlm.nih.gov/27792809/",
          "share": 0.012, "share_why": "Pemgarda reached far fewer; vaccine-first practice; IM dosing helps",
          "price": 3000, "per": "year", "price_what": "~2 IM doses/yr at ~$1.5K; Pemgarda WAC ~$6.5K per IV dose every 3 months",
          "price_src": "judged: comparator Pemgarda $6,533 per 4.5 g dose (https://www.drugs.com/price-guide/pemgarda); broad-use pricing assumed lower",
          "region": "US", "note": "Broader non-immunocompromised use would add volume at lower price; not modeled."},
 "LXEO": {"pool": 8500, "pool_what": "US people with Friedreich ataxia (~1 in 40,000), living", "pool_src": "https://medlineplus.gov/genetics/condition/friedreich-ataxia/",
          "elig": 0.35, "elig_what": "diagnosed (~5K) with cardiomyopathy (~60%)", "elig_src": "judged: FARA ~5,000 diagnosed in US; cardiomyopathy in ~60%",
          "share": 0.1, "share_why": "one-time AAV: ~10% of the eligible backlog treated a year at peak",
          "price": 2_000_000, "per": "course", "price_what": "one-time gene therapy; Zolgensma ~$2.1M, Elevidys ~$3.2M list",
          "price_src": "judged: comparator Zolgensma WAC ~$2.1M (Novartis 2019)", "region": "US",
          "note": "One-time therapy: yearly treated = backlog draw-down; EU excluded."},
 "NBTX": {"pool": 140_000, "pool_what": "new head & neck cancers a year, US (~72K: oral cavity/pharynx + larynx) + EU5 (similar)", "pool_src": SEER + "oralcav.html ; " + SEER + "laryn.html",
          "elig": 0.24, "elig_what": "locally advanced (~60%) and cisplatin-ineligible (~40%) - NANORAY-312 population", "elig_src": "judged: stage mix and elderly/renal cisplatin ineligibility",
          "share": 0.45, "share_why": "single injection added to RT; no approved radioenhancer; J&J reach",
          "price": 55000, "per": "course", "price_what": "blended: US ~$70K (~cetuximab-with-RT course), EU5 ~55% of US",
          "price_src": "judged: comparator cetuximab (Erbitux) 8-week course with RT ~$60-70K list",
          "region": "US+EU5", "note": "PRODUCT sales booked by J&J; Nanobiotix ~10% royalty applied in partners.json."},
 "OVID": {"pool": 3_400_000, "pool_what": "US people with active epilepsy (3.0M adults + 470K children), living", "pool_src": "https://www.cdc.gov/epilepsy/data-research/facts-stats/index.html",
          "elig": 0.2, "elig_what": "focal-onset (~60%) and drug-resistant (~1/3)", "elig_src": "judged: standard focal share and ILAE drug-resistance rate",
          "share": 0.05, "share_why": "adjunct in a crowded field; vigabatrin-class efficacy without visual REMS if shown",
          "price": 15000, "per": "year", "price_what": "cenobamate (Xcopri) ~$1.3-1.5K/mo list; parity less ~15% net",
          "price_src": "judged: comparator Xcopri (https://www.drugs.com/price-guide/xcopri)", "region": "US",
          "note": "Rare developmental epilepsies (higher price) excluded."},
 "RANI": {"pool": 100_000_000, "pool_what": "US adults with obesity (40.3%, NHANES 2021-23), living", "pool_src": "https://www.cdc.gov/nchs/products/databriefs/db508.htm",
          "share": 0.0025, "share_why": "oral biologic vs injectable and oral GLP-1s (orforglipron, oral Wegovy)",
          "price": 6000, "per": "year", "price_what": "GLP-1 self-pay ~$350-500/mo now; net ~$500/mo",
          "price_src": "judged: comparator Wegovy (https://www.drugs.com/price-guide/wegovy) and Lilly/Novo direct cash prices",
          "region": "US", "note": "Product sales; 50/50 profit split with ProGen applied in partners.json."},
 "SLGL": {"pool": 11_000, "pool_what": "US people with Gorlin syndrome (~1 in 31,000), living", "pool_src": "https://medlineplus.gov/genetics/condition/gorlin-syndrome/",
          "elig": 0.6, "elig_what": "diagnosed adults with recurring BCCs", "elig_src": "judged: most adults develop multiple BCCs; under-diagnosis",
          "share": 0.5, "share_why": "only preventive; daily facial gel vs surgery; oral HHi poorly tolerated",
          "price": 55000, "per": "year", "price_what": "chronic orphan topical; oral vismodegib ~$15K/mo list",
          "price_src": "judged: comparator Erivedge (https://www.drugs.com/price-guide/erivedge); orphan topical well below",
          "region": "US", "note": "Ex-US excluded."},
 "TRVI": {"pool": 290_000, "pool_what": "US IPF patients 65+ (494.5/100K Medicare, 2011) x ~58M, living", "pool_src": "https://pubmed.ncbi.nlm.nih.gov/24875841/",
          "elig": 0.5, "elig_what": "moderate-severe chronic cough (cough in up to ~85%)", "elig_src": "judged: IPF cough literature (https://pubmed.ncbi.nlm.nih.gov/37156412/)",
          "share": 0.2, "share_why": "no approved IPF cough drug; opioid-class tolerability limits",
          "price": 25000, "per": "year", "price_what": "specialty pulmonary oral; antifibrotics ~$150K/yr, so add-on priced modestly",
          "price_src": "judged: comparator Ofev/Esbriet list ~$150K/yr; antitussive add-on priced far below",
          "region": "US", "note": "Claims-based prevalence (broad algorithm). Non-IPF ILD and EU excluded; RCC separate."},
 "WHWK": {"pool": 132_600, "pool_what": "US deaths/yr: NSCLC (85% of 124.7K lung) + ovarian 12.7K + uterine 13.9K (2L+ proxy)", "pool_src": SEER + "lungb.html ; " + SEER + "ovary.html ; " + SEER + "corp.html",
          "elig": 0.3, "elig_what": "PTK7-high tumours", "elig_src": "judged: PTK7 IHC-high in roughly a third of NSCLC/ovarian/endometrial",
          "share": 0.125, "share_why": "2L+ behind TROP2/HER2/B7-H4 ADCs; Ph1, no data yet",
          "price": 120000, "per": "course", "price_what": "~6 months of an ADC; Enhertu/Datroway ~$15K per 3 weeks list, net ~-20%",
          "price_src": "judged: comparator Enhertu (https://www.drugs.com/price-guide/enhertu)", "region": "US"},
}

FIX = {
 "AVXL": {"net_price": 20000, "peak_basis": "7.2M US AD x 35% early x 4% share x $20K net (Leqembi $26.5K list) = $2.0B"},
 "CUVL": {"net_price": 110000, "peak_basis": "EPP ~8K US+EU x 85% adults x 12% x ~$110K blended = $90M; FY26 ~US$65M"},
 "NBTX": {"peak_sales": 830_000_000, "net_price": 55000,
          "peak_basis": "Product: 140K HNSCC US+EU5 x 24% LA cis-inelig x 45% x $55K = $830M; J&J books"},
 "OVID": {"peak_sales": 510_000_000, "net_price": 15000,
          "peak_basis": "3.4M US epilepsy x 20% focal DRE x 5% x $15K net (Xcopri parity) = $510M"},
 "RANI": {"net_price": 6000, "peak_basis": "100M US obese x 0.25% x $6K net (GLP-1 cash ~$500/mo) = $1.5B product"},
 "SLGL": {"net_price": 55000, "peak_basis": "~11K US Gorlin x 60% adults w/ BCCs x 50% x $55K net = ~$180M"},
}

FIX["OVID"]["val_note"] = R["OVID"]["val_note"].replace(
    "~25K pts at ~$40K net ~= $1.0B.", "~34K pts (5% of ~680K US drug-resistant focal) at ~$15K net (cenobamate parity) ~= $510M (Dec 19: was ~$40K, $1.0B).")
FIX["NBTX"]["val_note"] = ("Peak $830M is J&J's PRODUCT sales (was a $600M royalty sales-equivalent of a $1.5B product): ~140K US+EU5 head & neck "
                           "cancers x 24% LA cisplatin-ineligible x 45% x ~$55K blended. Nanobiotix gets ~10% royalty plus milestones. Ph3 NANORAY-312 is the binary.")

for t, b in B.items():
    r = R[t]; r["peak_build"] = b; r.update(FIX.get(t, {})); r["inputs_reviewed"] = REV
    calc = b["pool"] * b.get("elig", 1) * b["share"] * b["price"] * b.get("compliance", 1)
    assert abs(calc / r["peak_sales"] - 1) <= 0.15, (t, calc, r["peak_sales"])

# NBTX: partners.json product_peak follows the rebuilt product peak (peak_sales is now the product, so pkx = 1).
e = PA.get("NBTX")
if e:
    e["product_peak"] = FIX["NBTX"]["peak_sales"]
    if "Dec 19 2026" not in e.get("why", ""):
        e["why"] = e.get("why", "") + " Dec 19 2026: product peak rebuilt from epidemiology x price: ~$830M (was $1.5B); peak_sales now = product."

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(PA, open(pp, "w"), ensure_ascii=False, indent=1)
print("pk-g8: peak_build on", len(B), "names")
