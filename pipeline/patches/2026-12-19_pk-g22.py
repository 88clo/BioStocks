"""Dec 19 2026, peak arithmetic group pk-g22: ALEC ASND BLTE COYA EBS GLSI INBX KYMR MIRM NVCT PRAX RXRX SVRA VERA ZVRA.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each number sourced or marked 'judged') for the lead,
and corrects peak_sales / net_price / peak_basis where the sourced arithmetic differs materially. Idempotent.
Main changes: VERA list price is $425K/yr (biopharmadive), not ~$100K net -> peak $1.7B; INBX chondrosarcoma pool is a few hundred
advanced patients a year -> $75M; NVCT PNH is ~13/million -> $650M; RXRX FAP -> $850M; ASND lead is now YORVIPATH alone, with
YUVIWEL and SKYTROFA moved to marketed programs (company total unchanged at $5.5B); EBS skipped (base business, no single lead)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"
PM = lambda pmid: f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
ALZ = "https://www.alz.org/alzheimers-dementia/facts-figures"
FIERCE_YORVI = "https://www.fiercepharma.com/pharma/ascendis-scores-hard-fought-fda-nod-hormone-replacement-therapy-yorvipath"
BPD_YORVI = "https://www.biopharmadive.com/news/ascendis-fda-approval-yorvipath-hypoparathyroidism-pth/723924/"
BPD_VERA = "https://www.biopharmadive.com/news/vera-fda-approve-trutakna-IgAN-kidney-disease-atacicept/824620/"
SVRA_PR = ("https://www.biospace.com/press-releases/savara-announces-new-u-s-health-claims-data-analysis-finds-over-50-increase-"
           "in-the-estimated-number-of-autoimmune-pulmonary-alveolar-proteinosis-autoimmune-pap-patients-compared-to-previous-claims-analysis")
SEER_BR = "https://seer.cancer.gov/statfacts/html/breast.html"
SEER_SUB = "https://seer.cancer.gov/statfacts/html/breast-subtypes.html"

B = {}
B["ALEC"] = {"pool": 7.2e6, "pool_what": "Americans 65+ living with Alzheimer's dementia (US, living)", "pool_src": ALZ,
    "elig": 0.30, "elig_what": "early (MCI/mild), amyloid-confirmed, no ARIA exclusion", "elig_src": "judged: roughly a third of diagnosed AD is early-stage; amyloid and MRI screening drop more",
    "share": 0.03, "share_why": "preclinical brain shuttle, behind Leqembi/Kisunla and Roche trontinemab; class uptake still low",
    "price": 27000, "per": "year", "price_what": "Leqembi WAC $26.5K/yr, Kisunla ~$32K/yr; ~10% net discount",
    "price_src": "judged: comparators Leqembi $26,500/yr and Kisunla $32,000/yr list (company launch pricing; not fetched this pass)",
    "region": "US", "note": "US only; EU upside not counted. Calc $1.75B vs our $2.0B (within 15%)."}
B["ASND"] = {"pool": 170000, "pool_what": "hypoparathyroidism, living (US 70-90K + EU5 ~90K)", "pool_src": FIERCE_YORVI,
    "elig": 0.70, "elig_what": "chronic hypoPT not adequately controlled on calcium + active vitamin D",
    "elig_src": "judged: most chronic patients have symptoms or hypercalciuria on conventional therapy",
    "share": 0.25, "share_why": "first and only approved PTH replacement; Q3 2026 YORVIPATH EUR291M (+103%)",
    "price": 125000, "per": "year", "price_what": "blend: US net ~$150K (Evercore modeled $150-160K), EU ~$100K/yr",
    "price_src": "judged: EU ~$100K/yr (" + BPD_YORVI + "); US analyst model $150-160K (" + FIERCE_YORVI + ")",
    "region": "US+EU5", "note": "YORVIPATH only; EU5 pool judged at a similar ~25-35/100K. YUVIWEL and SKYTROFA are separate marketed programs."}
B["BLTE"] = {"pool": 39000, "pool_what": "Stargardt disease, living (US+EU5 at ~1:17,000)", "pool_src": PM(37460155),
    "elig": 0.70, "elig_what": "diagnosed ABCA4 Stargardt with measurable atrophic lesions", "elig_src": "judged: many are undiagnosed or past the treatable stage",
    "share": 0.35, "share_why": "first-ever Stargardt drug, oral; anatomical benefit only (36% slower lesion growth)",
    "price": 120000, "per": "year", "price_what": "blend: US ~$150K net, EU ~$80K; no approved Stargardt comparator",
    "price_src": "judged: orphan oral chronic therapy priced below ultra-rare orals; no approved comparator in Stargardt",
    "region": "US+EU5", "note": "Prevalence 1:17,000 (PubMed review) vs the 1:10,000 in our pool table; peak cut from $1.4B."}
B["COYA"] = {"pool": 29824, "pool_what": "ALS, living (US, 2018 National ALS Registry, capture-recapture)", "pool_src": PM(37602649),
    "share": 0.15, "share_why": "add-on to riluzole/edaravone; ALS patients adopt new agents fast (Relyvrio-like)",
    "price": 150000, "per": "year", "price_what": "Radicava/Relyvrio-class pricing ~$150-170K WAC; small net discount",
    "price_src": "judged: comparators Radicava ORS and Relyvrio listed ~$150-170K/yr (not fetched this pass)",
    "region": "US", "note": "Product sales (Dr. Reddy's sells; Coya earns royalties, applied elsewhere). US only."}
B["EBS"] = {"skip": "base business: NARCAN (~40% of revenue) plus anthrax/smallpox government contracts; peak is the FY26 revenue guide, not one indication"}
B["GLSI"] = {"pool": 316950, "pool_what": "new invasive female breast cancer cases a year (US)", "pool_src": SEER_BR,
    "elig": 0.0252, "elig_what": "HER2+ (~14%) x residual disease/high risk (~40%) x HLA-A*02 (~45%)",
    "elig_src": "HER2+ share " + SEER_SUB + "; residual-disease and HLA-A*02 fractions judged from the FLAMINGO-01 design",
    "share": 0.45, "share_why": "add-on to standard trastuzumab; well tolerated; needs HLA typing",
    "price": 110000, "per": "course", "price_what": "full vaccine course (primary series + boosters)",
    "price_src": "judged: comparator adjuvant Kadcyla 14 cycles ~$150K+ list; vaccine priced below it",
    "region": "US", "note": "US only; EU upside not counted."}
B["INBX"] = {"pool": 1700, "pool_what": "new chondrosarcoma cases a year, US+EU5 (~0.25/100K)", "pool_src": PM(39893587),
    "elig": 0.40, "elig_what": "conventional (~85%) that becomes unresectable or metastatic",
    "elig_src": "judged: most conventional chondrosarcoma is cured by surgery",
    "share": 0.60, "share_why": "first approved drug; no effective chemo; randomized PFS HR 0.48",
    "price": 200000, "per": "year", "price_what": "blend: US ~$250K, EU ~$140K; oncology antibody pricing",
    "price_src": "judged: rare-oncology antibodies list ~$20-25K/month in the US",
    "compliance": 0.9, "region": "US+EU5",
    "note": "Japan registry 0.159/100K; Western rates judged ~0.2-0.3/100K. Old $250M implied every case advanced and treated."}
B["KYMR"] = {"pool": 6.6e6, "pool_what": "US adults with moderate-to-severe atopic dermatitis (living)", "pool_src": PM(30389491),
    "elig": 0.35, "elig_what": "inadequately controlled on topicals, systemic candidates", "elig_src": "judged: share of mod-severe adults who go systemic",
    "share": 0.10, "share_why": "oral with Dupixent-like efficacy vs injectables and JAKs (boxed warning)",
    "price": 40000, "per": "year", "price_what": "Dupixent ~$48K/yr WAC; parity pricing, ~20% net discount",
    "price_src": "judged: comparator Dupixent WAC ~$4K per 28 days (not fetched this pass)",
    "region": "US", "note": "US adults only; adolescents, EU and asthma/COPD upside not counted."}
B["MIRM"] = {"pool": 160000, "pool_what": "PBC (~130K, 39.2/100K) + PSC (~30K), US living", "pool_src": PM(29277621),
    "elig": 0.30, "elig_what": "moderate-to-severe cholestatic pruritus", "elig_src": "judged: itch is common in both, moderate-severe in about a third",
    "share": 0.10, "share_why": "PSC first (no drug); PBC crowded (linerixibat, PPAR agonists)",
    "price": 120000, "per": "year", "price_what": "PBC second-line orals ~$150K/yr WAC; ~20% net",
    "price_src": "judged: comparators Livdelzi and Iqirvo listed ~$140-150K/yr (not fetched this pass)",
    "region": "US", "note": "PSC prevalence ~10/100K judged."}
B["NVCT"] = {"pool": 8600, "pool_what": "PNH, living, US+EU5 (~13 per million)", "pool_src": PM(37523317),
    "share": 0.20, "share_why": "second oral factor-B vs iptacopan; C5 antibodies entrenched",
    "price": 375000, "per": "year", "price_what": "blend: US ~$450K net (Fabhalta ~$550K WAC), EU ~$300K",
    "price_src": "judged: comparator Fabhalta (iptacopan) ~$550K/yr US list (not fetched this pass)",
    "region": "US+EU5", "note": "US pre-IND. Prevalence 13/million vs the 12K pool we used; peak cut from $1.0B."}
B["PRAX"] = {"pool": 7.01e6, "pool_what": "essential tremor, US living (2.2% of population)", "pool_src": PM(25157323),
    "elig": 0.30, "elig_what": "diagnosed and on or seeking drug treatment", "elig_src": "judged: ~2M+ US patients seek treatment (company estimate)",
    "share": 0.06, "share_why": "first new ET drug in decades vs generic propranolol/primidone",
    "price": 15000, "per": "year", "price_what": "branded neuro oral ~$20K WAC, ~25% net",
    "price_src": "judged: comparator branded CNS orals (e.g. Xcopri, Nurtec) list ~$12-20K/yr",
    "region": "US", "note": "US only; old $2.25B added ~$0.45B EU with no EU filing or partner. Peak cut to $1.9B."}
B["RXRX"] = {"pool": 65000, "pool_what": "FAP, living, US+EU5 (~1:10,000)", "pool_src": "https://rarediseases.info.nih.gov/diseases",
    "elig": 0.40, "elig_what": "post-colectomy with significant residual polyp burden", "elig_src": "judged: most FAP patients are colectomized; drug targets pouch/duodenal burden",
    "share": 0.25, "share_why": "first FAP drug, but chronic MEK inhibitor toxicity in a precancerous condition",
    "price": 130000, "per": "year", "price_what": "blend: US ~$160K, EU ~$95K; MEK-inhibitor rare pricing",
    "price_src": "judged: comparator Koselugo (selumetinib, NF1) rare-disease MEK pricing",
    "region": "US+EU5", "note": "Lead asset only; platform valued separately. Peak cut from $1.5B."}
B["SVRA"] = {"pool": 8300, "pool_what": "aPAP, living: US ~5,500 (claims) + EU5 ~2,800 (7-10/million)", "pool_src": SVRA_PR,
    "share": 0.35, "share_why": "first approved drug; whole-lung lavage the only alternative",
    "price": 153000, "per": "year", "price_what": "blend: US ~$180K net, EU ~$100K; inhaled orphan biologic",
    "price_src": "judged: unpriced; comparator inhaled orphan Arikayce ~$150K+/yr list; EU prevalence " + PM(35227171),
    "region": "US+EU5"}
B["VERA"] = {"pool": 160000, "pool_what": "IgA nephropathy, US living (Vera estimate)", "pool_src": BPD_VERA,
    "elig": 0.50, "elig_what": "at risk of progression (proteinuria >=1 g/day)", "elig_src": "judged: Vera targets about half the population",
    "share": 0.07, "share_why": "weekly SC vs monthly Voyxact, oral Fabhalta/Vanrafia/Filspari",
    "price": 300000, "per": "year", "price_what": "list $425K/yr (Voyxact $390K WAC); ~30% gross-to-net",
    "price_src": BPD_VERA,
    "region": "US", "note": "Old $100K net ignored the $425K list price; peak raised from $1.25B."}
B["ZVRA"] = {"pool": 4900, "pool_what": "NPC, living, US+EU5 (~1:120-150K)", "pool_src": PM(30066180),
    "elig": 0.40, "elig_what": "diagnosed", "elig_src": "judged: NPC is heavily underdiagnosed",
    "share": 0.60, "share_why": "first NPC drug in US; miglustat off-label; Aqneursa competes",
    "price": 250000, "per": "year", "price_what": "blend: US ~$350K net (weight-based), EU ~$150K",
    "price_src": "judged: no list price fetched; Q3 2026 revenue $37.8M (~$150M/yr) over a few hundred US patients",
    "region": "US+EU5", "note": "MIPLYFFA only; celiprolol (vEDS) not in lead."}

# peak corrections where the sourced arithmetic differs materially (>15%)
FIX = {
 "BLTE": (1.15e9, 120000, "Stargardt 39K US+EU5 (1:17K) x 70% dx x 35% x $120K blended = $1.15B"),
 "COYA": (6.7e8, 150000, "ALS 30K US x 15% add-on share x $150K = $670M product sales"),
 "INBX": (7.5e7, 200000, "Chondrosarcoma 1.7K/yr US+EU5 x 40% advanced x 60% x 0.9 yr x $200K = $75M"),
 "NVCT": (6.5e8, 375000, "PNH 8.6K US+EU5 (13/M) x 20% x $375K blended = $650M"),
 "PRAX": (1.9e9, 15000, "ET 7M US x 30% treated x 6% x $15K net = $1.9B (US only)"),
 "RXRX": (8.5e8, 130000, "FAP 65K US+EU5 x 40% x 25% x $130K blended = $850M"),
 "VERA": (1.7e9, 300000, "IgAN 160K US x 50% at risk x 7% x $300K net ($425K list) = $1.7B"),
}
for t, (pk, npz, basis) in FIX.items():
    r = R[t]; r["peak_sales"] = pk; r["net_price"] = npz; r["peak_basis"] = basis

# ASND: lead = YORVIPATH; the other two products become marketed programs (company total unchanged at $5.5B)
r = R["ASND"]
r["peak_sales"] = 3.5e9; r["net_price"] = 125000
r["peak_basis"] = "YORVIPATH: hypoPT 170K US+EU5 x 70% x 25% x $125K blended = $3.7B (we use $3.5B)"
r["rev_other_q"] = 88e6  # Q3 2026 product revenue EUR366M, of which YORVIPATH EUR291M; the other EUR75M (~$88M) is SKYTROFA + YUVIWEL
r["programs"] = [
    {"name": "YUVIWEL (navepegritide; achondroplasia)", "kind": "marketed", "peak": 1.2e9, "pos": 0.9,
     "note": "FDA accelerated approval Feb 2026, EC approval Dec 10 2026 (launch Q1 2027); BioMarin license ~20% US royalty through May 2030 (judged $1.2B)"},
    {"name": "SKYTROFA (lonapegsomatropin; growth hormone deficiency)", "kind": "marketed", "peak": 8.0e8, "pos": 0.95,
     "note": "Q2 2026 EUR55M; weekly GH vs daily and other weeklies; adult GHD and EU growth (judged $0.8B)"}]
r["val_note"] = ("Lead = YORVIPATH (peak $3.5B; Q3 EUR291M, +103%). YUVIWEL ($1.2B) and SKYTROFA ($0.8B) are valued as separate "
                 "marketed programs, so the three products still total $5.5B. Launch odds 90%: established and growing.")
R["INBX"]["val_note"] = ("Ozekibart odds 85% (from 70%): BLA accepted with no filing review issues, PDUFA Apr 14 2027, on randomized "
    "ChonDRAgon data; peak ~$75M (only ~1.7K chondrosarcomas a year US+EU5, ~40% ever advanced). INBRX-106 head and neck as a program.")
R["INBX"]["call_reason"] = ("Ozekibart's chondrosarcoma BLA (PDUFA Apr 14 2027) rests on randomized ChonDRAgon (PFS HR 0.48), but the "
    "market is tiny (~$75M peak); INBRX-106 (cORR 48% vs 27%, n=63) is early, and there is $277M of debt.")
R["VERA"]["val_note"] = ("Peak $1.7B (~5.6K patients x $300K net on a $425K list) with 55% launch odds: strong outcome data and an "
    "early launch of $10.3M in 12 weeks, against weekly injections in a field of oral and monthly drugs. Cash $459M pro forma, debt $150M.")
R["COYA"]["val_note"] = ("Value is Coya's ~13% royalty on a $670M ALS product plus ~$40M development milestones, not the product itself. "
    "Low-dose IL-2 alone missed its ALS survival endpoint (MIROCALS).")

for t, b in B.items():
    r = R[t]; r["peak_build"] = b; r["inputs_reviewed"] = REV
    if "pool" in b:
        n = b["pool"] * b.get("elig", 1) * b["share"] * b.get("compliance", 1)
        r["treated"] = round(n); r["peak_pts"] = round(n); r["net_price"] = b["price"]
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g22 peak builds applied")
