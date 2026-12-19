"""Dec 19 2026, peak arithmetic group pk-g19: AGMB ARVN BHVN COGT DSGN GENB IMTX KRSA MESO NTRB PLX RNAC STOK VANI ZLAB.
Writes r.peak_build (pool x elig x share x net price [x compliance], each with a source) for the lead program.
Where the sourced arithmetic disagrees with the stored peak, peak_sales / net_price / peak_basis follow the arithmetic.
Changes: IMTX $1.4B -> $1.0B (HLA-A*02:01 restriction ignored before); NTRB price $12K -> $3.3K/yr (generic-patch
parity +20%, per company); MESO price is the per-course Ryoncil price; PLX price/compliance re-based on Krystexxa. Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"
PM = "https://pubmed.ncbi.nlm.nih.gov/"

B = {
 "AGMB": dict(pool=1_600_000, pool_what="Crohn's disease patients living, US (~0.9M of CDC's 2.4-3.1M IBD) + EU5 (~0.7M)",
   pool_src="https://www.cdc.gov/inflammatory-bowel-disease/php/facts-stats/index.html",
   elig=0.25, elig_what="symptomatic stricturing (B2) Crohn's at a given time",
   elig_src=PM + "26519461/ (Western cohorts: 1/3 stricturing or penetrating at diagnosis, 1/2 by 20 yrs; B2 alone ~25% judged)",
   share=0.10, share_why="first anti-fibrotic; oral add-on to biologics vs dilation/surgery; Ph2b still to read",
   price=50_000, per="year", price_what="US ~$65K net (Skyrizi maint. list ~$130K/yr, ~50% off); EU ~55% of US; blended",
   price_src="judged: comparator Skyrizi maintenance list ~$21K per q8w dose (https://www.drugs.com/price-guide/skyrizi)",
   region="US+EU5", note="treated prevalence (chronic oral drug)"),
 "ARVN": dict(pool=2_200_000, pool_what="Parkinson's disease patients living, US ~0.93M (2020) + EU5 ~1.2M (judged)",
   pool_src=PM + "30003140/",
   elig=0.30, elig_what="early/mild PD suited to a disease-modifying LRRK2 drug (incl. idiopathic)",
   elig_src="judged: LRRK2 mutation carriers are only ~1-2% of PD; trials (BIIB122) enrol idiopathic early PD",
   share=0.09, share_why="if disease-modifying; competes with BIIB122 and other LRRK2 drugs; Ph1 only",
   price=30_000, per="year", price_what="US ~$38K net (Leqembi lists $26.5K, Kisunla $32K for AD); EU ~55%; blended",
   price_src="judged: comparator Leqembi WAC $26,500/yr (https://www.eisai.com/news/2023/news202302.html)",
   region="US+EU5", note="treated prevalence; ARV-102 is the lead; vepdegestrant royalty valued separately"),
 "BHVN": dict(pool=1_650_000, pool_what="Graves' disease patients living, US (~1 in 200 people)",
   pool_src="https://www.niddk.nih.gov/health-information/endocrine-diseases/graves-disease",
   elig=0.30, elig_what="relapsed/persistent on antithyroid drugs, avoiding radioiodine/surgery",
   elig_src="judged: ~40% relapse after a course of antithyroid drugs (pool table note); some choose RAI/surgery",
   share=0.07, share_why="first IgG degrader; vs cheap ATDs, RAI, surgery and FcRn drugs in trials",
   price=60_000, per="year", price_what="specialty immunology biologic; below FcRn gMG pricing given the larger pool",
   price_src="judged: comparator FcRn class Vyvgart ~$225K/yr in gMG (https://icer.org/assessment/myasthenia-gravis-2021/), discounted for a large-pool indication",
   region="US", note="treated prevalence; EU upside not counted; IgAN (BHV-1400) valued separately"),
 "COGT": dict(pool=60_000, pool_what="systemic mastocytosis patients living, US+EU5 (~10 per 100K)",
   pool_src=PM + "24761987/ (Denmark: SM prevalence 9.6/100K; Sweden 23.9/100K all mastocytosis, PMID 38380845)",
   elig=0.70, elig_what="symptomatic non-advanced SM needing therapy + advanced SM",
   elig_src="judged: most diagnosed SM is indolent with mediator symptoms; smoldering/advanced add the rest",
   share=0.25, share_why="cleaner KIT D816V inhibitor vs incumbent Ayvakit and elenestinib",
   price=220_000, per="year", price_what="Ayvakit WAC $42.8K/30 tabs (~$514K/yr); US net ~$300K, EU ~55%; blended",
   price_src="https://www.blueprintmedicines.com/wp-content/uploads/2026/02/AYVAKIT-CO-CT-Pricing-Transparency-January-2026.pdf",
   region="US+EU5", note="treated prevalence; GIST not counted"),
 "DSGN": dict(pool=11_000, pool_what="Friedreich ataxia patients living, US ~5K + EU5 ~6K (~1 in 50,000)",
   pool_src="https://rarediseases.info.nih.gov/diseases/6468/friedreich-ataxia",
   share=0.33, share_why="frataxin-restoring vs Skyclarys (symptomatic) and nomlabofusp (protein replacement)",
   price=240_000, per="year", price_what="Skyclarys WAC ~$370K/yr; US net ~$300K, EU ~55%; blended",
   price_src="judged: comparator Skyclarys WAC ~$370K/yr (https://www.drugs.com/price-guide/skyclarys)",
   region="US+EU5", note="treated prevalence"),
 "GENB": dict(pool=2_000_000, pool_what="severe asthma patients, US (~8% of ~25M with current asthma)",
   pool_src="https://www.cdc.gov/asthma/most_recent_data.htm",
   elig=0.50, elig_what="uncontrolled on high-dose ICS/LABA, biologic-eligible",
   elig_src="judged: about half of severe asthma stays uncontrolled on maximal inhaled therapy",
   share=0.055, share_why="2x-yearly anti-TSLP vs Tezspire (leader), Dupixent, IL-5s; late entrant",
   price=36_000, per="year", price_what="Tezspire list ~$48K/yr; ~25% net off; priced at parity",
   price_src="judged: comparator Tezspire list ~$4K per monthly dose (https://www.drugs.com/price-guide/tezspire)",
   region="US", note="treated prevalence; COPD and ex-US not counted"),
 "IMTX": dict(pool=18_000, pool_what="post-PD-1 metastatic cutaneous melanoma patients a year, US ~8K (melanoma deaths) + EU5 ~10K",
   pool_src="https://seer.cancer.gov/statfacts/html/melan.html",
   elig=0.42, elig_what="PRAME+ (~95%) x HLA-A*02:01 (~44% of white patients)",
   elig_src="judged: anzu-cel is HLA-A*02:01-restricted; PRAME expressed in ~95% of cutaneous melanoma (company)",
   share=0.30, share_why="vs Amtagvi (TIL) and trials; limited to fit patients at cell-therapy centers",
   price=450_000, per="course", price_what="Amtagvi WAC $515K (one-time); US ~$515K, EU ~$350K; blended",
   price_src="judged: comparator Amtagvi WAC $515K (https://www.drugs.com/history/amtagvi.html)",
   region="US+EU5", note="yearly incidence (one-time cell therapy)"),
 "KRSA": dict(pool=7_200_000, pool_what="Americans 65+ living with Alzheimer's dementia (2025)",
   pool_src="https://www.alz.org/alzheimers-dementia/facts-figures",
   elig=0.30, elig_what="early AD (MCI/mild, amyloid+), anti-amyloid-eligible (~2M US)",
   elig_src="judged: early AD ~2M US (pool table alz_early); mild stage plus MCI-due-to-AD",
   share=0.07, share_why="if it works; vs Leqembi and Kisunla; preclinical, no human data",
   price=25_000, per="year", price_what="Leqembi WAC $26.5K, Kisunla $32K; Medicare-heavy, small net discount",
   price_src="judged: comparator Leqembi WAC $26,500/yr (https://www.eisai.com/news/2023/news202302.html)",
   region="US", note="treated prevalence"),
 "MESO": dict(pool=400, pool_what="pediatric steroid-refractory aGvHD cases a year, US",
   pool_src="judged: ~2,000 US pediatric allo-HCT/yr (CIBMTR https://cibmtr.org/CIBMTR/Resources/Summary-Slides-HCT-Trends) x ~40% grade II-IV aGvHD x ~50% steroid-refractory (PMID 16619229: about half respond to steroids)",
   share=0.45, share_why="only approved pediatric SR-aGvHD therapy; ruxolitinib off-label; FY26 ~100 courses = 25%",
   price=1_150_000, per="course", price_what="Ryoncil WAC $194K/infusion x 8 = $1.55M; ~25% net off",
   price_src="judged: Ryoncil WAC $1.55M per course (https://www.drugs.com/history/ryoncil.html); FY26 $115M ~ 100 courses",
   region="US", note="yearly incidence; adult SR-aGvHD valued separately"),
 "NTRB": dict(pool=310_000, pool_what="US patients on transdermal fentanyl (~0.6% of 51.6M adults with chronic pain)",
   pool_src="judged: 51.6M US adults with chronic pain in 2021 (" + PM + "37053114/); fentanyl patches a small, shrinking share of long-term opioid use",
   share=0.15, share_why="abuse-deterrent 505(b)(2); formulary preference, but generics are cheap",
   price=3_300, per="year", price_what="generic fentanyl patch ~$2.75K/yr cash; company plans ~20% premium",
   price_src="https://benzinga.com/z/45096218 (20% premium vs generics); generic price judged",
   region="US", note="treated prevalence; company-cited Health Advances peak $80-200M (10-K)"),
 "PLX": dict(pool=9_200_000, pool_what="US adults with gout (3.9%, NHANES 2015-16)",
   pool_src=PM + "30618180/",
   elig=0.02, elig_what="uncontrolled on oral urate-lowering therapy (~185K)",
   elig_src="judged: ~200K uncontrolled gout US (Krystexxa market; pool table gout_refr)",
   share=0.07, share_why="less frequent dosing vs Krystexxa (~9% implied); Ph2 only",
   price=150_000, per="year", price_what="Krystexxa ~$5.2-6K/infusion q2w (~$135-156K/yr); parity",
   price_src="https://www.careroute.ai/costs/krystexxa-cost",
   compliance=0.5, region="US", note="treated prevalence; a course runs ~6 months; Elfabrio/Elelyso valued separately"),
 "RNAC": dict(pool=124_000, pool_what="diagnosed myasthenia gravis patients, US (37 per 100K, 2021)",
   pool_src=PM + "38040629/",
   elig=0.13, elig_what="refractory/inadequately controlled despite >=2 therapies, CAR-T-willing",
   elig_src="judged: ~10-15% of MG is refractory; treatment-pattern claims data PMID 36721910",
   share=0.12, share_why="courses a year incl. retreatment; vs FcRn, C5 and CD19 CAR-Ts",
   price=500_000, per="course", price_what="autologous CAR-T course; no lymphodepletion, outpatient",
   price_src="judged: comparator autologous cell therapy Amtagvi WAC $515K (https://www.drugs.com/history/amtagvi.html)",
   region="US", note="treated prevalence; courses per year"),
 "STOK": dict(pool=15_000, pool_what="Dravet syndrome patients living, US ~7K (1 in 15,700 births) + EU5 ~8K",
   pool_src=PM + "26438699/",
   elig=0.85, elig_what="SCN1A haploinsufficiency (target of zorevunersen)",
   elig_src="judged: ~85% of Dravet carries a pathogenic SCN1A variant",
   share=0.38, share_why="first disease-modifying ASO; 40% US, ~35% EU (intrathecal q4 months)",
   price=200_000, per="year", price_what="US ~$250K net (intrathecal ASO); EU ~50%; blended",
   price_src="judged: comparator Spinraza list $125K per intrathecal dose, ~3/yr maintenance (https://www.drugs.com/price-guide/spinraza)",
   region="US+EU5", note="product sales; Biogen sells ex-US (royalty to Stoke)"),
 "VANI": dict(pool=100_000_000, pool_what="US adults with obesity (40.3%)",
   pool_src="https://www.cdc.gov/obesity/adult-obesity-facts/index.html",
   elig=0.10, elig_what="on or seeking GLP-1 therapy",
   elig_src="judged: ~10% of obese adults on GLP-1s by 2026",
   share=0.02, share_why="6-month implant for adherence vs weekly pens and oral GLP-1s",
   price=7_000, per="year", price_what="Wegovy list $1,349/mo; cash ~$349/mo; implant premium",
   price_src="judged: comparator Wegovy (https://www.drugs.com/price-guide/wegovy)",
   region="US", note="treated prevalence"),
 "ZLAB": dict(pool=60_000, pool_what="SCLC new cases a year, US ~30K (~13% of lung) + EU5 ~30K",
   pool_src="https://www.cancer.gov/types/lung/hp/small-cell-lung-treatment-pdq",
   elig=0.65, elig_what="extensive-stage at diagnosis or relapsed after 1L",
   elig_src="judged: ~2/3 of SCLC is extensive-stage at diagnosis",
   share=0.20, share_why="DLL3 ADC vs tarlatamab (DLL3 BiTE) and chemo; 1L/2L",
   price=170_000, per="course", price_what="US ~$200K per course, EU ~55%; blended",
   price_src="judged: comparator tarlatamab and TOPO1 ADCs ~$150-250K per course US",
   region="US+EU5", note="yearly incidence; China not counted (low price)"),
}

UPD = {
 "BHVN": dict(net_price=60_000, peak_basis="Graves' ~1.65M US x 30% ATD-failing x 7% x $60K = $2.1B; IgAN valued separately"),
 "COGT": dict(net_price=220_000, peak_basis="SM 60K US+EU5 x 70% needing therapy x 25% x $220K blended = $2.3B; GIST not counted"),
 "DSGN": dict(net_price=240_000, peak_basis="FA ~11K US+EU5 x 33% x $240K blended (Skyclarys $370K WAC) = $0.87B"),
 "GENB": dict(net_price=36_000, peak_basis="Severe asthma 2M US x 50% uncontrolled x 5.5% x $36K = $2.0B; COPD not counted"),
 "IMTX": dict(peak_sales=1_000_000_000.0, net_price=450_000,
              peak_basis="18K post-PD-1 melanoma/yr US+EU5 x 42% PRAME+/A*02:01 x 30% x $450K = $1.0B"),
 "MESO": dict(net_price=1_150_000, peak_basis="~400 ped SR-aGvHD/yr US x 45% x $1.15M/course net = $0.2B; FY26 $115M"),
 "NTRB": dict(net_price=3_300, peak_basis="~0.3M US fentanyl-patch pts x 15% x $3.3K (generic +20%) = $0.15B"),
 "PLX": dict(net_price=150_000, peak_basis="185K US uncontrolled gout x 7% x $150K x 50% on drug = $1.0B; Elfabrio separate"),
 "RNAC": dict(peak_basis="124K US MG x 13% refractory x 12% courses/yr x $500K = $1.0B"),
 "STOK": dict(net_price=200_000, peak_basis="Dravet 15K US+EU5 x 85% SCN1A x 38% x $200K blended = $1.0B"),
 "VANI": dict(peak_sales=1_400_000_000.0, net_price=7_000, peak_basis="100M US obese x 10% on GLP-1 x 2% x $7K = $1.4B"),
 "ZLAB": dict(peak_sales=1_330_000_000.0, net_price=170_000, peak_basis="SCLC 60K/yr US+EU5 x 65% ES x 20% x $170K = $1.3B; China not counted"),
 "AGMB": dict(net_price=50_000, peak_basis="Crohn's 1.6M US+EU5 x 25% stricturing x 10% x $50K blended = $2.0B"),
 "ARVN": dict(peak_basis="PD 2.2M US+EU5 x 30% early x 9% x $30K blended = $1.8B"),
 "KRSA": dict(peak_basis="7.2M US AD x 30% early AD x 7% x $25K = $3.8B (if it works)"),
}

for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    for k, v in UPD.get(t, {}).items(): r[k] = v
    r["inputs_reviewed"] = REV

def sub(t, k, old, new):
    v = R[t].get(k) or ""
    if old in v: R[t][k] = v.replace(old, new)
sub("AGMB", "val_note", "~33K treated US+EU x $60K net", "~1.6M Crohn's US+EU5 x 25% stricturing x 10% x $50K blended net")
sub("DSGN", "val_note", "~15K US+EU FA x ~33% x $175K", "~11K US+EU5 FA x ~33% x $240K blended (Skyclarys ~$370K WAC)")
sub("RNAC", "val_note", "gMG ~80K US; the refractory / CAR-T-willing slice is ~15K; ~2,000 courses a year at ~$450K",
    "MG ~124K US (37/100K); the refractory / CAR-T-willing slice is ~16K; ~1,900 courses a year at ~$500K")

json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g19 peak_build:", len(B))
