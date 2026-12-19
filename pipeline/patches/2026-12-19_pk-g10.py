"""Dec 19 2026, peak arithmetic group pk-g10: ACOG ANRO BBIO CGTX DBVT EWTX IAM JAZZ LYCA NGEN PBLS RARE SMMT TSHA WWB.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each number with its source) for the lead program.
Where the sourced arithmetic differed from our stored peak by more than 15% the peak (and net_price, peak_basis, treated)
is changed to match: ANRO $2.4B->$1.8B (generic-component combo priced off Auvelity, not $16K), BBIO $6.4B->$5.2B
(ICER net $183K, ~28K US patients at peak), EWTX $3.5B->$2.7B (Camzyos net $64K, EU5 at ~55%).
JAZZ and RARE are multi-product company peaks: peak_build = skip. Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

ICER = "https://icer.org/wp-content/uploads/2025/10/ICER_2025_Launch-Price-and-Access-Final-Report_For-Publication.pdf"
AHA_HCM = "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001303"
SEER_LUNG = "https://seer.cancer.gov/statfacts/html/lungb.html"
GUPTA_KIDS = "https://doi.org/10.1542/peds.2018-1235"
GUPTA_ADULTS = "https://doi.org/10.1001/jamanetworkopen.2018.5630"

B = {
 "ACOG": {"pool": 6700000, "pool_what": "Americans 65+ living with Alzheimer's dementia (US, living)",
          "pool_src": "https://www.sec.gov/Archives/edgar/data/1655923/000121390026037614/ea0280314-10k_alphacog.htm",
          "elig": 0.30, "elig_what": "on Alzheimer's medication (>2M/yr per the 10-K)",
          "elig_src": "https://www.sec.gov/Archives/edgar/data/1655923/000121390026037614/ea0280314-10k_alphacog.htm",
          "share": 0.0095, "share_why": "~19K pts: LTC niche vs generic donepezil; run-rate ~$31M (Q3 $7.75M)",
          "price": 7900, "per": "year", "price_what": "WAC $820/month ($9,840/yr) less ~20% net",
          "price_src": "https://www.sec.gov/Archives/edgar/data/1655923/000121390026037614/ea0280314-10k_alphacog.htm",
          "region": "US", "note": "Chronic: treated prevalence. US only (ex-US not launched)."},
 "ANRO": {"pool": 41000000, "pool_what": "adults with major depression, US 21M (NIMH, past-year MDE) + EU5 ~20M (judged), living",
          "pool_src": "https://www.nimh.nih.gov/health/statistics/major-depression",
          "elig": 0.30, "elig_what": "treatment-resistant (failed >=2 adequate antidepressant trials)",
          "elig_src": "judged: ~30% of treated MDD meet TRD criteria (STAR*D remission falls after 2 steps)",
          "share": 0.03, "share_why": "adjunct in TRD vs atypicals/Spravato/Auvelity; generic pramipexole+ondansetron substitution",
          "price": 7560, "per": "year", "price_what": "blend: US ~$10K net (Auvelity-type branded combo), EU5 ~50% of US",
          "price_src": "judged: comparator Auvelity WAC $624/30 days = ~$7.6K/yr (https://www.axsome.com/wp-content/uploads/2024/11/auvelity-colorado.pdf)",
          "compliance": 0.65, "region": "US+EU5",
          "note": "Chronic: treated prevalence. Peak cut $2.4B->$1.8B: both components are generic, so price anchors to Auvelity, not $16K."},
 "BBIO": {"pool": 240000, "pool_what": "ATTR-CM patients in the US (BridgeBio estimate, living, mostly undiagnosed)",
          "pool_src": "https://www.biospace.com/business/pfizer-mounts-defense-of-cardiac-blockbuster-as-alnylam-bridgebio-enter-market",
          "elig": 0.42, "elig_what": "diagnosed and on disease-modifying therapy by peak (~100K)",
          "elig_src": "judged: ~24K on tafamidis in 2024 (same BioSpace page); diagnosis rising with scintigraphy",
          "share": 0.28, "share_why": "vs tafamidis (generics later this decade) and Amvuttra; 2nd stabilizer, strong ACT-EARLY data",
          "price": 183404, "per": "year", "price_what": "list $244,539/yr; IPD Analytics net estimate $183,404 (ICER)",
          "price_src": ICER, "region": "US",
          "note": "US product only; EU (Bayer) and Japan (Alexion) are royalties valued elsewhere. Run-rate Q3 $253M (~5.5K pts)."},
 "CGTX": {"pool": 1000000, "pool_what": "Americans living with Lewy body dementia (US, living)",
          "pool_src": "https://www.ninds.nih.gov/health-information/disorders/dementia-lewy-bodies",
          "elig": 0.35, "elig_what": "diagnosed DLB with hallucinations/psychosis",
          "elig_src": "judged: ~75% of DLB hallucinate, but DLB is only 4-7.5% of diagnosed dementia (https://doi.org/10.1017/S0033291713000494) so <half diagnosed",
          "share": 0.07, "share_why": "first DLB-specific drug; vs off-label pimavanserin/quetiapine; elderly, Medicare",
          "price": 30000, "per": "year", "price_what": "Nuplazid-type pricing (~$4K/month list) less ~35% Medicare net",
          "price_src": "judged: comparator pimavanserin (Nuplazid) lists ~$4K/month; no fetched source",
          "region": "US", "note": "Chronic: treated prevalence. US only; EU5 would add upside (not counted)."},
 "DBVT": {"pool": 1600000, "pool_what": "US children with peanut allergy (2.2% of ~73M children, living)",
          "pool_src": GUPTA_KIDS,
          "elig": 0.25, "elig_what": "ages 4-7 (VITESSE label population), ~4 of 18 pediatric years",
          "elig_src": "judged: label age band share of the pediatric pool",
          "share": 0.064, "share_why": "~25.6K pts: patch convenience vs Palforzia OIT and Xolair; avoidance remains default",
          "price": 12000, "per": "year", "price_what": "parity with Palforzia OIT (~$11K/yr list), small net discount",
          "price_src": "judged: comparator Palforzia launched at ~$890/month list; no fetched source",
          "region": "US", "note": "Chronic: treated prevalence. US only (EU filing later); 1-3 yr label (EPITOPE) would add."},
 "EWTX": {"pool": 600000, "pool_what": "diagnosed HCM, US ~300K (AHA/ACC 2024 guideline) + EU5 ~300K (judged), living",
          "pool_src": AHA_HCM,
          "elig": 0.60, "elig_what": "symptomatic obstructive + non-obstructive HCM needing therapy beyond beta-blockers",
          "elig_src": "judged: ~2/3 obstructive; nHCM symptomatic share added",
          "share": 0.15, "share_why": "3rd sarcomere drug in oHCM (Camzyos, Myqorzo); possible first in nHCM",
          "price": 50500, "per": "year", "price_what": "Camzyos list $89,500, net $64,127 (ICER) at parity; EU5 ~55% of US, blended",
          "price_src": ICER, "region": "US+EU5",
          "note": "Chronic: treated prevalence. Peak cut $3.5B->$2.7B: net price ~$64K US (not $100K) with EU5 at ~55%."},
 "IAM": {"pool": 75000, "pool_what": "new HER2-altered advanced solid tumours a year, US ~35K + EU5 ~40K (composite, judged from SEER)",
         "pool_src": "https://seer.cancer.gov/statfacts/",
         "elig": 0.50, "elig_what": "later-line / brain-metastatic HER2 (post T-DXd/zongertinib), all tumour types",
         "elig_src": "judged: US = HER2+ mBC ~15K + HER2m/amp NSCLC ~5K + HER2+ GEA ~6K + other ~9K",
         "share": 0.30, "share_why": "oral, brain-penetrant; crowded (zongertinib ~70% ORR, T-DXd, tucatinib)",
         "price": 145000, "per": "year", "price_what": "oral HER2 TKI parity (tucatinib-type ~$190K US net); EU5 ~55%, blended",
         "price_src": "judged: comparator tucatinib (Tukysa) lists ~$20K/month; no fetched source",
         "compliance": 0.75, "region": "US+EU5", "note": "Oncology: yearly incidence; ~9 months on drug (mPFS)."},
 "JAZZ": {"skip": "Diversified pharma: $5B peak is whole-company revenue (Xywav, Epidiolex, Rylaze, Zepzelca, Ziihera); no product dominates; zanidatamab is built as a program"},
 "LYCA": {"pool": 32000000, "pool_what": "US with convincing IgE-type food allergy (adults 10.8%, >26M; children 7.6%, ~5.6M), living",
          "pool_src": GUPTA_ADULTS,
          "elig": 0.15, "elig_what": "physician-diagnosed, severe or multi-food, biologic candidates",
          "elig_src": "judged: ~half report severe reactions, ~45% multiple foods, ~1/3 physician-confirmed (" + GUPTA_KIDS + ")",
          "share": 0.015, "share_why": "~72K pts: better anti-IgE vs Xolair, OIT and avoidance; biologic use still low",
          "price": 25000, "per": "year", "price_what": "Xolair list $30-60K/yr; ~45% below midpoint after rebates",
          "price_src": "https://www.xolair.com/cost.html", "region": "US",
          "note": "Chronic: treated prevalence. US only; ex-US excluded."},
 "NGEN": {"pool": 305000, "pool_what": "Americans living with spinal cord injury (NSCISC, living)",
          "pool_src": "https://www.nscisc.uab.edu/",
          "elig": 0.40, "elig_what": "chronic cervical SCI (tetraplegia) with some preserved function",
          "elig_src": "judged: tetraplegia is ~60% of SCI (NSCISC); trial-like subset ~2/3 of that",
          "share": 0.05, "share_why": "first repair drug, no competitor; one course a patient, backlog-driven",
          "price": 165000, "per": "course", "price_what": "judged 12-week SC course; Qalsody (rare neuro) lists $213K/yr",
          "price_src": "judged: comparator Qalsody list $213,450 (" + ICER + ")",
          "region": "US",
          "note": "One-time course on the prevalent backlog (~6K/yr at peak); steady state is ~18K new SCI/yr. EU not counted."},
 "PBLS": {"pool": 60000, "pool_what": "people living with desmoid tumours, US ~30K + EU5 ~30K",
          "pool_src": "https://rarediseases.org/rare-diseases/desmoid-tumor/",
          "elig": 0.20, "elig_what": "progressing / needing systemic therapy at a given time",
          "elig_src": "judged: most are watched or resected; ~1 in 5 on systemic therapy",
          "share": 0.225, "share_why": "best-in-class ORR 72% vs Ogsiveo 41% and varegacestat; Ph3 reads 2029",
          "price": 226000, "per": "year", "price_what": "Ogsiveo list $352,838, IPD net $282,270 (ICER); EU5 ~55%, blended",
          "price_src": ICER, "region": "US+EU5",
          "note": "Chronic: treated prevalence. Ogsiveo WAC $29K/30 days (SpringWorks 8-K)."},
 "RARE": {"skip": "Multi-product company peak ($1.5B = Crysvita + Dojolvi + Mepsevii + Evkeeza + GENGLYCOS/FAYUVI launches); no single-indication build reproduces it"},
 "SMMT": {"pool": 53000, "pool_what": "1L metastatic squamous NSCLC a year, US ~20K + EU5 ~25K + JP ~8K (judged from SEER)",
          "pool_src": SEER_LUNG,
          "share": 0.35, "share_why": "PFS HR 0.70 vs pembro+chemo; OS interim 1H27 decides; Keytruda incumbent",
          "price": 125000, "per": "year", "price_what": "Keytruda parity (~$205K/yr US list, ~$170K net); EU5/JP ~55%, blended",
          "price_src": "judged: comparator pembrolizumab ~$11.8K per 3-week dose US list; no fetched source",
          "compliance": 0.75, "region": "US+EU5+JP",
          "note": "Oncology: yearly incidence; ~9 months on drug. Arithmetic $1.74B vs $2.0B peak (within 15%)."},
 "TSHA": {"pool": 15000, "pool_what": "people living with Rett syndrome, US ~7K + EU5 ~8K",
          "pool_src": "https://rarediseases.org/rare-diseases/rett-syndrome/",
          "elig": 0.45, "elig_what": "MECP2-confirmed, age/stage eligible for AAV dosing",
          "elig_src": "judged: excludes very young/late-stage and AAV9-seropositive",
          "share": 0.10, "share_why": "only Rett gene therapy; one dose; Daybue chronic alternative; capacity-limited",
          "price": 2360000, "per": "course", "price_what": "US ~$3.0M (Zolgensma $2.5M, Elevidys $3.2M, Kebilidi $3.95M); EU ~$1.8M",
          "price_src": ICER + " ; Zolgensma: https://xtalks.com/the-most-expensive-drugs-on-the-market-in-2026-and-why-they-cost-so-much-4682/",
          "region": "US+EU5",
          "note": "One-time therapy on the prevalent backlog (~675/yr at peak); incidence only ~200/yr US, so peak fades after the backlog."},
 "WWB": {"pool": 45000000, "pool_what": "current asthma, US ~25M (CDC) + EU5 ~20M (judged ~6% of 325M), living",
         "pool_src": "https://www.cdc.gov/asthma/most_recent_national_asthma_data.htm",
         "elig": 0.08, "elig_what": "severe asthma (GINA step 4-5)",
         "elig_src": "judged: ~5-10% of asthma is severe (pool table asthma_sev)",
         "share": 0.025, "share_why": "~90K pts: twice-yearly TSLP vs Tezspire, depemokimab, Dupixent; late entrant",
         "price": 26000, "per": "year", "price_what": "Tezspire WAC ~$4,120/dose x12 = $49K; US net ~$33K, EU5 ~55%, blended",
         "price_src": "https://pharmadossier.com/blog/severe-asthma-biologic-access-landscape",
         "compliance": 0.85, "region": "US+EU5", "note": "Chronic: treated prevalence."},
}

# Corrected peaks / prices where our sourced arithmetic differs (or where the old net price no longer matches the build)
FIX = {
 "ANRO": {"peak_sales": 1800000000.0, "net_price": 7560,
          "peak_basis": "MDD 41M US+EU5 x 30% TRD x 3% x ~$7.6K blended x 65% persistence = ~$1.8B"},
 "BBIO": {"peak_sales": 5200000000.0, "net_price": 183404,
          "peak_basis": "ATTR-CM 240K US x 42% treated x 28% share x $183K net (ICER) = ~$5.2B (US product)"},
 "EWTX": {"peak_sales": 2700000000.0, "net_price": 50500,
          "peak_basis": "HCM 600K diagnosed US+EU5 x 60% x 15% x ~$50K blended (Camzyos net $64K US) = ~$2.7B"},
 "CGTX": {"net_price": 30000, "peak_basis": "LBD 1M US x 35% diagnosed w/ psychosis x 7% x ~$30K (Nuplazid-type) = ~$0.7B"},
 "IAM":  {"net_price": 145000, "peak_basis": "~75K HER2-altered adv. tumours/yr US+EU5 x 50% later-line x 30% x $145K x 0.75 yr = ~$1.2B"},
 "LYCA": {"net_price": 25000, "peak_basis": "Food allergy 32M US x 15% severe/diagnosed x 1.5% x $25K (Xolair-type net) = ~$1.8B"},
 "NGEN": {"net_price": 165000, "peak_basis": "SCI 305K US x 40% tetraplegic x 5%/yr backlog x $165K course = ~$1.0B"},
 "TSHA": {"net_price": 2360000, "peak_basis": "Rett 15K US+EU5 x 45% x 10%/yr backlog x ~$2.36M blended = ~$1.6B"},
 "WWB":  {"net_price": 26000, "peak_basis": "Asthma 45M US+EU5 x 8% severe x 2.5% x ~$26K blended x 85% = ~$2.0B"},
 "ACOG": {"peak_basis": "AD 6.7M US x 30% on Rx x ~1% (19K) x $7.9K net (WAC $820/mo) = ~$150M"},
 "DBVT": {"peak_basis": "Peanut allergy 1.6M US kids x 25% aged 4-7 x 6.4% x $12K = ~$307M"},
 "PBLS": {"peak_basis": "Desmoid 60K US+EU5 x 20% on systemic x 22.5% x ~$226K blended = ~$0.6-0.7B"},
 "SMMT": {"peak_basis": "1L sq NSCLC ~53K/yr US+EU5+JP x 35% x ~9 mo x ~$125K blended = ~$1.7-2.0B"},
}

for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    for kk, v in FIX.get(t, {}).items():
        r[kk] = v
    if "skip" not in b and t in FIX and r.get("net_price"):
        r["treated"] = round(r["peak_sales"] / r["net_price"])
    r["inputs_reviewed"] = REV
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g10: peak_build on", len(B), "names")
