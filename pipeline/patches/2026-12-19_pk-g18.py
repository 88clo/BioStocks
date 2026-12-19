"""Dec 19 2026, peak arithmetic group pk-g18: r.peak_build for AGIO ARTV BHC COAG DRUG GALT IMRX KRRO MENS NTLA PHVS RNA SRZN VALN ZBIO.
peak = pool x elig x share x net price [x compliance]; each number carries a source or a 'judged:' reason. Idempotent.
Peak changes: COAG $2.0B -> $1.2B (VWD prophylaxis pool cannot carry 10K patients at $200K), BHC $0.8B -> $0.6B
(US-only arithmetic on HCUP AH discharges). ARTV skipped (lead discontinued; cash shell). RNA val_note made consistent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

HAE_POOL = "https://rarediseases.org/rare-diseases/hereditary-angioedema/"
HAE_PRICE = "https://www.fiercepharma.com/pharma/takeda-csl-hereditary-angioedema-meds-need-a-steep-discount-following-real-world-evidence"

B = {
 "AGIO": {"pool": 150000, "pool_what": "people living with SCD, US ~100K (CDC) + EU5 ~50K (judged)", "pool_src": "https://www.cdc.gov/sickle-cell/data/index.html",
          "elig": 0.75, "elig_what": "age >=16 (RISE UP population)", "elig_src": "judged: ~25% of SCD patients are under 16",
          "share": 0.05, "share_why": "oral Hb raiser in the Oxbryta gap; no VOC benefit, liver REMS; etavopivat follows",
          "price": 230000, "per": "year", "price_what": "WAC $25,760/28 days (~$336K/yr); US net ~$270K, EU ~55% of US, blended",
          "price_src": "https://www.agios.com/wp-content/uploads/2026/01/Agios-Pyrukynd-CO-Pricing-Sheet-2026.pdf",
          "compliance": 0.75, "region": "US+EU5", "note": "~75% persistence on AQVESME in thalassemia (Agios Q3)."},
 "ARTV": {"skip": "AlloNK discontinued Oct 27 2026; cash shell in the Pinnacle merger, lead valued at 0"},
 "BHC": {"pool": 121000, "pool_what": "US alcohol-associated hepatitis hospitalizations a year (HCUP NIS: 607K over 2016-20)",
         "pool_src": "https://doi.org/10.1016/j.alcohol.2024.03.003",
         "elig": 0.4, "elig_what": "severe AH (MDF >=32 / MELD 21-30, the AHFIRM population)", "elig_src": "judged: ~40% of AH admissions are severe",
         "share": 0.35, "share_why": "first approved AH drug vs steroids; Ph2b missed primary, so mortality claim uncertain",
         "price": 35000, "per": "course", "price_what": "one in-hospital course; no approved AH drug to anchor",
         "price_src": "judged: priced like an in-hospital liver rescue drug (terlipressin-class course, ~$35-40K)",
         "region": "US", "note": "US only; EU would add upside but is unpriced. Larsucosterol is wholly owned by Bausch Health."},
 "COAG": {"pool": 67000, "pool_what": "symptomatic VWD, US+EU5 (~1 per 10,000 of ~670M)",
          "pool_src": "judged: symptomatic VWD ~1/10,000 (ISTH), vs up to 1% carrying a VWF defect (NHLBI https://www.nhlbi.nih.gov/health/von-willebrand-disease)",
          "elig": 0.25, "elig_what": "type 3 + severe type 1/2 + heavy menstrual bleeding needing regular therapy",
          "elig_src": "judged: guidelines recommend prophylaxis for severe/frequent bleeding (rVWF Ph3, https://doi.org/10.1182/blood.2021014810)",
          "share": 0.35, "share_why": "first monthly SC prophylaxis vs twice-weekly IV VWF concentrate; early (9 pts)",
          "price": 200000, "per": "year", "price_what": "US ~$250K net (below Hemlibra), EU ~55% of US, blended",
          "price_src": "judged: comparator Hemlibra/VWF concentrate prophylaxis $300-500K/yr list in the US",
          "region": "US+EU5", "note": "Arithmetic gives ~$1.2B, not $2.0B: 10K prophylaxis patients would be ~60% of the eligible pool."},
 "DRUG": {"pool": 3400000, "pool_what": "US people with active epilepsy", "pool_src": "https://www.cdc.gov/epilepsy/data-research/facts-stats/index.html",
          "elig": 0.03, "elig_what": "DEE (LGS, Dravet, other) + drug-resistant absence", "elig_src": "judged: DEE ~1-2% and refractory absence ~1% of epilepsy",
          "share": 0.05, "share_why": "add-on in refractory DEE vs Fintepla/Epidiolex; US Ph2 on partial hold",
          "price": 90000, "per": "year", "price_what": "US net; comparator Fintepla ~$100K+/yr list",
          "price_src": "judged: comparator Fintepla (fenfluramine) US list ~$100K+/yr (https://www.drugs.com/price-guide/fintepla)",
          "region": "US", "note": "US only (EU upside excluded)."},
 "GALT": {"pool": 245000, "pool_what": "diagnosed compensated MASH cirrhosis with portal hypertension, US+EU5",
          "pool_src": "judged: diagnosed MASH cirrhosis ~250K US (NIDDK https://www.niddk.nih.gov/health-information/health-statistics), CSPH subset + EU5",
          "share": 0.1, "share_why": "biweekly IV vs oral Rezdiffra/GLP-1s; only outcome-trial drug if Ph3 works",
          "price": 35000, "per": "year", "price_what": "US ~$42K net (near Rezdiffra WAC $47.4K), EU ~55%, blended",
          "price_src": "judged: comparator Rezdiffra WAC $47,400/yr (Madrigal launch, Mar 2024)",
          "region": "US+EU5"},
 "IMRX": {"pool": 127500, "pool_what": "new pancreatic cancer cases a year, US 67.5K (SEER) + EU5 ~60K", "pool_src": "https://seer.cancer.gov/statfacts/html/pancreas.html",
          "elig": 0.5, "elig_what": "metastatic (de novo or recurrent) and fit for 1L chemo", "elig_src": "judged: ~51% distant at diagnosis (SEER) plus recurrences, minus unfit",
          "share": 0.12, "share_why": "add-on to GnP; RAS inhibitors (daraxonrasib) compete for 1L",
          "price": 130000, "per": "course", "price_what": "~8 months on drug; US ~$170K at MEK-inhibitor pricing (~$21K/mo), EU ~55%",
          "price_src": "judged: comparator Mekinist (trametinib) ~$20K+/month US list",
          "region": "US+EU5"},
 "KRRO": {"pool": 4000, "pool_what": "living UCD patients, US ~2K + EU5 ~2K (1 in 35,000 births)", "pool_src": "https://doi.org/10.1016/j.ymgme.2013.07.008",
          "share": 0.3, "share_why": "add-on to nitrogen scavengers; liver transplant and mRNA/gene therapies compete",
          "price": 150000, "per": "year", "price_what": "blended US+EU net, below Ravicti's US list",
          "price_src": "judged: comparator Ravicti (glycerol phenylbutyrate) US list well above $150K/yr for adults",
          "region": "US+EU5"},
 "MENS": {"pool": 14000000, "pool_what": "US men with LUTS suggestive of BPH",
          "pool_src": "https://www.niddk.nih.gov/health-information/urologic-diseases/prostate-problems/enlarged-prostate-benign-prostatic-hyperplasia",
          "elig": 0.3, "elig_what": "on drug therapy", "elig_src": "judged: most men with LUTS are untreated or watchful-waiting",
          "share": 0.01, "share_why": "botanical vs generic alpha-blockers/5-ARIs; failed US Ph3",
          "price": 1500, "per": "year", "price_what": "branded premium over generics (~$100-300/yr)",
          "price_src": "judged: generic tamsulosin/finasteride cost a few hundred $/yr; botanical priced at a modest brand premium",
          "region": "US"},
 "NTLA": {"pool": 13200, "pool_what": "people with HAE, US+EU5 (1 in 50,000 of ~660M)", "pool_src": HAE_POOL,
          "share": 0.045, "share_why": "one-time edit; ~600 patients/yr drawn from the prevalent pool",
          "price": 2500000, "per": "course", "price_what": "~5 yrs of Takhzyro ($461,611/yr WAC); US ~$2.8M, EU lower, blended",
          "price_src": HAE_PRICE, "region": "US+EU5",
          "note": "One-time therapy: pool is prevalent (incidence is negligible); ~4.5%/yr backlog drawdown sustains ~10+ years."},
 "PHVS": {"pool": 13200, "pool_what": "people with HAE, US+EU5 (1 in 50,000 of ~660M)", "pool_src": HAE_POOL,
          "share": 0.3, "share_why": "only oral on-demand + prophylaxis; vs Takhzyro, Orladeyo, Andembry, garadacimab",
          "price": 275000, "per": "year", "price_what": "Orladeyo list $485K/yr; US net ~$380K; EU ~£133K/yr (NICE); blended",
          "price_src": HAE_PRICE, "region": "US+EU5", "note": "EU price per NICE TA738: https://www.nice.org.uk/guidance/TA738/chapter/2-information-about-berotralstat"},
 "RNA": {"pool": 3000, "pool_what": "diagnosed PRKAG2 syndrome, US+EU5 (company cites 1-2K US)",
         "pool_src": "judged: Atrium cites 1-2K US patients (Form 10, https://www.sec.gov/Archives/edgar/data/2093101/000119312526432949/); EU5 similar",
         "share": 0.45, "share_why": "first disease-modifying therapy; no approved alternative",
         "price": 300000, "per": "year", "price_what": "ultra-rare cardiac siRNA; US ~$400K net, EU ~55%, blended",
         "price_src": "judged: comparator Amvuttra (vutrisiran) US list ~$475K/yr",
         "region": "US+EU5"},
 "SRZN": {"pool": 1800000, "pool_what": "nAMD + DME patients on anti-VEGF, US+EU5",
          "pool_src": "judged: US late AMD 1.49M (Rein 2022, https://doi.org/10.1001/jamaophthalmol.2022.4401), ~half neovascular, + DME; EU5 similar",
          "share": 0.05, "share_why": "late Wnt+VEGF entrant behind Restoret, TKIs, gene therapy",
          "price": 10300, "per": "year", "price_what": "US ~$13K (Vabysmo $2,190/vial x ~6/yr), EU ~$7K; blended",
          "price_src": "judged: comparator Vabysmo WAC ~$2,190 per vial (Genentech)",
          "region": "US+EU5"},
 "VALN": {"pool": 205000000, "pool_what": "people in Lyme-endemic areas: US high-incidence states ~85M + EU endemic ~120M",
          "pool_src": "https://www.cdc.gov/lyme/data-research/facts-stats/index.html",
          "elig": 0.6, "elig_what": "age >=5 with outdoor tick exposure", "elig_src": "judged: VALOR enrolled ages 5+ in endemic areas",
          "share": 0.025, "share_why": "courses/yr at steady state (new series + boosters); 73% efficacy, first Lyme vaccine",
          "price": 460, "per": "course", "price_what": "US ~$600 (3 doses at Shingrix-like ~$200), EU ~60%, blended",
          "price_src": "judged: comparator adult vaccines ~$200/dose (CDC price list https://www.cdc.gov/vaccines-for-children/php/awardees/current-cdc-vaccine-price-list.html)",
          "region": "US+EU", "note": "Product (Pfizer) sales; Valneva royalty 14-22% applied elsewhere."},
 "ZBIO": {"pool": 35000, "pool_what": "people with IgG4-RD, US ~18K (5.3/100K) + EU5 at the same rate", "pool_src": "https://doi.org/10.1136/ard-2023-223950",
          "elig": 0.7, "elig_what": "relapsing/active disease needing maintenance beyond steroids", "elig_src": "judged: most patients relapse after steroid taper",
          "share": 0.3, "share_why": "self-injected SC maintenance vs Uplizna infusions and off-label rituximab",
          "price": 150000, "per": "year", "price_what": "US ~$200K net (below Uplizna), EU ~55%, blended",
          "price_src": "judged: comparator Uplizna (inebilizumab) US list well above $200K/yr",
          "region": "US+EU5"},
}

PEAK = {  # corrected where sourced arithmetic differs materially
 "COAG": (1200000000.0, 200000, "~67K symptomatic VWD US+EU5 x 25% needing prophylaxis x 35% x ~$200K blended = $1.2B"),
 "BHC": (600000000.0, 35000, "~121K US AH admissions/yr x 40% severe x 35% x ~$35K course = $0.6B"),
}

for t, b in B.items():
    r = R[t]; r["peak_build"] = b; r["inputs_reviewed"] = REV
    if t in PEAK:
        r["peak_sales"], r["net_price"], r["peak_basis"] = PEAK[t]

vn = R["RNA"].get("val_note") or ""
R["RNA"]["val_note"] = vn.replace("Peak $147M: ~490 PRKAG2 patients x $300K.", "Peak $405M: ~3K diagnosed PRKAG2 patients US+EU5 x 45% x ~$300K.")

json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g18:", len(B), "peak_build set;", "peak changed:", list(PEAK))
