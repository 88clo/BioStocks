"""Dec 19 2026 peak arithmetic (branch pk-g26): r.peak_build for ALNY ATTO BRVE CRDL ELOX GPCR INVA LCTX MNKD OCUL PRQR SANA TECX VOGX.
peak = pool x elig x share x net price [x compliance]; scripts/peak_build.py checks it reproduces peak_sales within 15%.
Changed peak: ELOX $400M -> $304M (sourced arithmetic: NORD Alport prevalence x ~7.5% nonsense x 30% share x $300K).
Skipped (multi-product, no dominant lead indication): INVA, MNKD. Idempotent."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p))
AHA = "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001303"
REIN = "https://doi.org/10.1001/jamaophthalmol.2022.4401"
B = {
  "ALNY": {"pool": 300000, "pool_what": "ATTR-CM patients living, US+EU5+JP (US ~150K, ex-US judged ~equal)",
           "pool_src": "https://www.biopharmadive.com/news/alnylam-amvuttra-price-ttr-cardiomyopathy-competition/743175/",
           "share": 0.13, "share_why": "silencer of choice vs tafamidis generics/Attruby; ~40K on drug at peak",
           "price": 300000, "per": "year", "price_what": "US list ~$476K/yr, ~25% net; EU/JP ~55% of US; blended ~$300K",
           "price_src": "https://www.biopharmadive.com/news/alnylam-amvuttra-price-ttr-cardiomyopathy-competition/743175/",
           "region": "US+EU5+JP", "note": "Most ATTR-CM undiagnosed; Amvuttra already ~$5B run-rate (2026 guide $4.7-5.1B)"},
  "ATTO": {"pool": 16500000, "pool_what": "US adults with atopic dermatitis, living", "pool_src": "https://doi.org/10.1016/j.jid.2018.08.028",
           "elig": 0.4, "elig_what": "moderate-to-severe AD (6.6M), high-itch phenotype", "elig_src": "https://doi.org/10.1016/j.jid.2018.08.028",
           "share": 0.0075, "share_why": "anti-IL-31 itch niche vs Dupixent, Nemluvio, JAKs; long-acting dosing",
           "price": 40000, "per": "year", "price_what": "Dupixent list ~$49K/yr, ~20% net discount",
           "price_src": "judged: comparator Dupixent ~$3,800 per 2 pens (list), Nemluvio priced at parity", "region": "US",
           "note": "CPUO (pool table ~2M US, judged) is upside not counted"},
  "BRVE": {"pool": 600000, "pool_what": "diagnosed HCM, US+EU5, living (~300K US)", "pool_src": AHA,
           "elig": 0.6, "elig_what": "symptomatic NYHA II-III, obstructive + non-obstructive", "elig_src": "judged: ~2/3 of diagnosed HCM symptomatic",
           "share": 0.026, "share_why": "3rd cardiac myosin inhibitor behind mavacamten and aficamten",
           "price": 75000, "per": "year", "price_what": "Camzyos list ~$100K+/yr; US net ~$80K, EU ~60%; blended",
           "price_src": "judged: comparator Camzyos launched at $89,500/yr WAC (BMS, Apr 2022)", "region": "US+EU5",
           "note": "ex-Greater China product sales; 5-10% royalty to Hengrui applied elsewhere"},
  "CRDL": {"pool": 25000, "pool_what": "US patients with a pericarditis recurrence each year (Kiniksa est. 18-35K)",
           "pool_src": "https://investors.kiniksa.com/static-files/672a1fba-9372-4b2a-8efc-35c4cab3bcba",
           "elig": 0.5, "elig_what": "multiple recurrences (~40-50% per Kiniksa)",
           "elig_src": "https://investors.kiniksa.com/static-files/672a1fba-9372-4b2a-8efc-35c4cab3bcba",
           "share": 0.2, "share_why": "oral alternative to Arcalyst injections; weak efficacy evidence so far",
           "price": 100000, "per": "year", "price_what": "~60% below Arcalyst (~$250K/yr list); Epidiolex CBD is ~$32K/yr",
           "price_src": "judged: comparator Arcalyst (rilonacept) list ~$250K/yr; no CardiolRx price", "region": "US",
           "note": "Price is the soft number: at Epidiolex-like pricing peak would be ~$80M"},
  "ELOX": {"pool": 45000, "pool_what": "US Alport syndrome patients, living (NORD 1/5,000-1/10,000; 30-60K)",
           "pool_src": "https://rarediseases.org/rare-diseases/alport-syndrome/",
           "elig": 0.075, "elig_what": "nonsense (premature stop) COL4A3/4/5 variants, ~5-10%", "elig_src": "judged: ~5-10% of Alport variants are nonsense",
           "share": 0.3, "share_why": "only genotype-targeted option, on top of ACEi/SGLT2/sparsentan",
           "price": 300000, "per": "year", "price_what": "ultra-rare genotype-specific pricing; small net discount",
           "price_src": "judged: comparator Translarna (ataluren) ~EUR300K/yr EU list", "region": "US",
           "note": "Peak cut $400M -> $304M (implied share was 44%); MedlinePlus 1/50,000 would make pool ~7K"},
  "GPCR": {"pool": 100000000, "pool_what": "US adults with obesity (40.3%, NHANES 2021-23), living",
           "pool_src": "https://www.cdc.gov/nchs/products/databriefs/db508.htm",
           "share": 0.0075, "share_why": "oral GLP-1 behind Wegovy pill and orforglipron; ~0.75M on drug",
           "price": 4000, "per": "year", "price_what": "oral GLP-1 cash/net ~$150-$350/month; ~$333/mo net",
           "price_src": "judged: comparators Wegovy pill and orforglipron self-pay $149-$349/mo (Nov 2025 pricing deals)", "region": "US"},
  "INVA": {"skip": "Multi-product hospital anti-infective portfolio (Giapreza, Xacduro, Zevtera, Xerava, Nuzolvence); no single dominant indication; peak run-rate based"},
  "LCTX": {"pool": 1490000, "pool_what": "US late AMD (GA + nAMD), living", "pool_src": REIN,
           "elig": 0.4, "elig_what": "geographic atrophy share of late AMD (~600K)", "elig_src": "judged: GA ~40% of late AMD in US surveys",
           "share": 0.0126, "share_why": "one-time subretinal surgery; ~7.5K eyes/yr from the prevalent pool",
           "price": 100000, "per": "course", "price_what": "one-time cell therapy vs ~5 yrs of Syfovre/Izervay (~$13-26K/yr)",
           "price_src": "judged: comparator Syfovre $2,190 per injection WAC (Apellis, Feb 2023)", "region": "US",
           "note": "Roche product sales (Lineage gets royalties); treated a year from prevalent backlog; ex-US upside not counted"},
  "MNKD": {"skip": "Three lines (Afrezza ~$80M/yr, FUROSCIX ~$90M/yr, Tyvaso DPI royalties ~$150M/yr); none dominates; peak is the sum"},
  "OCUL": {"pool": 1490000, "pool_what": "US late AMD (nAMD + GA), living", "pool_src": REIN,
           "elig": 0.6, "elig_what": "neovascular (wet) AMD share of late AMD (~0.9M)", "elig_src": "judged: nAMD ~60% of late AMD",
           "share": 0.156, "share_why": "superiority vs aflibercept (SOL-1), 6-monthly dosing; vs Eylea HD/Vabysmo",
           "price": 18000, "per": "year", "price_what": "Eylea/Vabysmo ~$1,850-2,625/injection x 6-8/yr; small Part B discount",
           "price_src": "judged: comparator Vabysmo $2,190/vial and Eylea 2mg ~$1,850/vial WAC", "region": "US"},
  "PRQR": {"pool": 160000, "pool_what": "PBC + PSC + pediatric cholestasis, US+EU5, living", "pool_src": "https://rarediseases.org/rare-diseases/primary-sclerosing-cholangitis/",
           "elig": 0.25, "elig_what": "biliary atresia, PSC and other non-PBC cholestasis", "elig_src": "judged: PBC (~75%) well served by UDCA/PPARs",
           "share": 0.0375, "share_why": "first-in-class NTCP RNA editor; IBAT inhibitors (Bylvay/Livmarli) compete",
           "price": 250000, "per": "year", "price_what": "orphan pediatric cholestasis; Bylvay/Livmarli list ~$400K+; EU ~55%",
           "price_src": "judged: comparators Bylvay (odevixibat) and Livmarli (maralixibat) US list >$400K/yr", "region": "US+EU5"},
  "SANA": {"pool": 2000000, "pool_what": "US people with type 1 diabetes, living (CDC ~2M)",
           "pool_src": "https://www.cdc.gov/diabetes/php/data-research/index.html",
           "share": 0.0025, "share_why": "one-time cure w/o immunosuppression; manufacturing caps ~5K/yr",
           "price": 500000, "per": "course", "price_what": "one-time cell therapy; well below Casgevy $2.2M (much larger pool)",
           "price_src": "judged: comparator Casgevy $2.2M / Lyfgenia $3.1M WAC (Dec 2023)", "region": "US",
           "note": "Treated a year from the prevalent backlog; preclinical, risk in PoS"},
  "TECX": {"pool": 1500000, "pool_what": "US PH due to HFpEF (Group 2), living", "pool_src": AHA,
           "elig": 0.2, "elig_what": "combined pre/post-capillary PH (CpcPH, PVR>2 WU)", "elig_src": "judged: CpcPH ~12-38% of PH-HFpEF in cath series",
           "share": 0.06, "share_why": "first PH-HFpEF therapy if positive; sotatercept (CADENCE) competes",
           "price": 85000, "per": "year", "price_what": "well below Winrevair (~$240K/yr PAH list); HFpEF payer pressure",
           "price_src": "judged: comparator Winrevair (sotatercept) ~$14K/vial WAC (Merck, Mar 2024)", "region": "US"},
  "VOGX": {"pool": 310000, "pool_what": "PBH needing ongoing management, US 160K (Amylyx) + EU5 ~150K judged",
           "pool_src": "https://www.amylyx.com/document/ENDO-2026-burden-of-PBH.pdf",
           "share": 0.039, "share_why": "2nd to avexitide; generic acarbose; oral convenience",
           "price": 35000, "per": "year", "price_what": "US ~$45K net, EU ~55% of US; blended ~$35K",
           "price_src": "judged: no approved PBH drug; comparator avexitide (unpriced), orphan-ish oral endocrine ~$40-50K", "region": "US+EU5",
           "note": "Kissei royalty applied elsewhere"},
}
FIX = {"ELOX": {"peak_sales": 303750000.0, "net_price": 300000,
                "peak_basis": "45K US Alport (NORD) x 7.5% nonsense x 30% share x $300K net = $304M"}}
for r in D:
    t = r.get("ticker")
    if t not in B: continue
    r["peak_build"] = B[t]
    r.update(FIX.get(t, {}))
    r["inputs_reviewed"] = "2026-12-19"
json.dump(D, open(p, "w"), ensure_ascii=False); print("pk-g26: %d names" % len(B))
