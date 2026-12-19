"""Dec 19 2026, peak arithmetic group pk-g13: ADAG AQST BCAX CLDX DMAC FBIO IFRX KLRA MANE NKTX PDSB REPL SPRO TYRA XERS.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each with its source) for each lead, and where the
sourced arithmetic differs from our stored peak by >15% resets peak_sales / net_price / peak_basis to that arithmetic.
treated is reset to pool x elig x share (x compliance) so consistency_check agrees. FBIO is a holding company: skipped.
Idempotent: sets values, never accumulates."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

SEER_CRC = "https://seer.cancer.gov/statfacts/html/colorect.html"
SEER_BLAD = "https://seer.cancer.gov/statfacts/html/urinb.html"
SEER_HN = "https://seer.cancer.gov/statfacts/html/oralcav.html"
SEER_MEL = "https://seer.cancer.gov/statfacts/html/melan.html"
CDC_STROKE = "https://www.cdc.gov/stroke/data-research/facts-stats/index.html"
CDC_OB = "https://www.cdc.gov/nchs/products/databriefs/db508.htm"
NIDDK_HYPO = "https://www.niddk.nih.gov/health-information/endocrine-diseases/hypothyroidism"
AAD = "https://www.aad.org/media/stats-numbers"
AAAAI = "https://www.aaaai.org/about/news/for-media/allergy-statistics"
NORD = "https://rarediseases.org/rare-diseases/"
AAV_OLM = "https://doi.org/10.1002/art.40313"          # Berti 2017, Olmsted County AAV prevalence 42.1/100K, incidence 3.3/100K
IGG4_US = "https://doi.org/10.1136/ard-2023-223950"    # Wallace 2023 ARD, US IgG4-RD prevalence 5.3/100K (2019)
CU_US = "https://doi.org/10.1016/j.jaad.2019.02.064"   # Wertenteil 2019 JAAD, US chronic urticaria 0.23% of adults (>500K)
TSH_ES = "https://doi.org/10.1055/a-2014-4589"         # Spain BDCAP: 29.75% of LT4-treated have TSH > 4.0
NEFFY = "https://www.thepricer.org/how-much-does-neffy-nasal-spray-cost/"
UPLIZNA = "https://www.managedhealthcareexecutive.com/view/fda-approves-uplizna-for-chronic-inflammatory-condition-igg4-rd"
TUDRIQEV = "https://www.drugs.com/price-guide/tudriqev"
REPL_MKT = "https://biotechdistilled.substack.com/p/update-replimune-repl-the-launch"

B = {
 "ADAG": dict(pool=154270, pool_what="new colorectal cancers a year, US (SEER 2025 est.)", pool_src=SEER_CRC,
   elig=0.097, elig_what="reach 3L+ (~34%, ≈53K CRC deaths/yr) × MSS 95% × no liver mets ~30%",
   elig_src="judged: SEER deaths as 3L+ proxy; MSS ~95% of mCRC; ~30% of mCRC without liver mets",
   share=0.25, share_why="first IO combo active in MSS no-liver-met CRC; botensilimab (Agenus) competes",
   price=120000, per="course", price_what="masked CTLA-4 (+pembro, billed separately) ~6 months; ~$150K list, ~20% net",
   price_src="judged: comparator Keytruda list ~$11.9K per 3-week dose (drugs.com price guide); CTLA-4 priced similarly",
   region="US", note="EU/JP excluded; muzastotug product sales only"),
 "AQST": dict(pool=3400000, pool_what="US people with an epinephrine prescription filled a year (pool table)", pool_src=AAAAI,
   share=0.05, share_why="2nd needle-free option behind neffy; autoinjector generics ~$300 dominate",
   price=600, per="year", price_what="~1.3 two-packs/yr at neffy parity ($710 WAC) ≈ $920 list; ~35% net (copay cards)",
   price_src=NEFFY, region="US", note="Anaphylm US product sales; ex-US via partners not included"),
 "BCAX": dict(pool=72310, pool_what="new head & neck cancers a year, US (oral cavity/pharynx 59,660 + larynx 12,650)", pool_src=SEER_HN,
   elig=0.30, elig_what="recurrent/metastatic reaching 1L systemic (~45%) × HPV-negative (~70%)",
   elig_src="judged: pool table ~20K US 1L R/M HNSCC; HPV+ mostly oropharynx",
   share=0.30, share_why="1L HPV-neg R/M standard if FORTIFI wins; petosemtamab+pembro competes",
   price=180000, per="course", price_what="~9 months of weekly bispecific; ~$225K list, ~20% net (pembro billed separately)",
   price_src="judged: comparator Keytruda list ~$11.9K per 3 weeks ≈ $200K/yr (drugs.com price guide)",
   region="US", note="EU upside excluded"),
 "CLDX": dict(pool=1200000, pool_what="adults with diagnosed chronic urticaria, US (0.23%, ~600K) + EU5 assumed equal", pool_src=CU_US,
   elig=0.35, elig_what="CSU (~70% of CU) × inadequately controlled on H1 antihistamines (~50%)",
   elig_src="judged: CSU ~2/3 of CU; ~half antihistamine-refractory (guideline literature)",
   share=0.12, share_why="crowded: Xolair, Dupixent, remibrutinib oral; barzo deepest responses, q8w",
   price=31000, per="year", price_what="US ~$40K net (Dupixent/Xolair-class), EU ~55% of US; blended by pool",
   price_src="judged: comparators Dupixent/Xolair US list ~$45-50K/yr (drugs.com price guides)",
   region="US+EU5", note="CIndU and other indications not included"),
 "DMAC": dict(pool=690000, pool_what="ischemic strokes a year, US (795K strokes × 87% ischemic)", pool_src=CDC_STROKE,
   elig=0.30, elig_what="moderate AIS (NIHSS 5-24) not getting reperfusion, treatable ≤24h (ReMEDy2-like)",
   elig_src="judged: ~20-30% get tPA/thrombectomy; moderate severity and timing cut further",
   share=0.15, share_why="first adjunct for non-reperfused AIS; hospital formulary uptake is slow",
   price=20000, per="course", price_what="3-week IV+SC biologic course; ~2x thrombolytic (TNKase/Activase ~$8-10K list)",
   price_src="judged: comparator thrombolytics TNKase/Activase list ~$8-10K per dose (drugs.com price guides)",
   region="US", note="Peak cut from $900M: $60K/course was ~6x a thrombolytic; preeclampsia excluded"),
 "FBIO": {"skip": "holding company: value is sum-of-parts (cash, Journey Medical stake, royalties, milestones), no single lead peak"},
 "IFRX": dict(pool=220000, pool_what="people living with AAV: US ~141K (42.1/100K) + EU5 ~80K (judged ~25/100K)", pool_src=AAV_OLM,
   elig=0.18, elig_what="active disease needing induction/remission therapy in a year (new ~3.3/100K + relapses)",
   elig_src="judged: incidence 3.3/100K (Berti 2017) ≈ 11K US/yr + ~10%/yr relapse of prevalent",
   share=0.30, share_why="oral C5aR1 vs Tavneos (avacopan); once-daily, cleaner liver profile if shown",
   price=100000, per="year", price_what="US ~$120K net (avacopan-class), EU ~55% of US; blended by pool (64/36)",
   price_src="judged: comparator Tavneos (avacopan) US list well above $100K/yr (drugs.com price guide)",
   region="US+EU5", note="HS and other indications excluded; Olmsted prevalence is at the high end of published rates"),
 "KLRA": dict(pool=104000000, pool_what="US adults with obesity (40.3% of adults, NHANES 2021-23)", pool_src=CDC_OB,
   elig=0.15, elig_what="on an anti-obesity medication at peak (~2032)",
   elig_src="judged: ~8-10% of obese adults on GLP-1s for weight today, rising with oral options and Medicare",
   share=0.04, share_why="6th+ incretin, ~2030 launch; competes on price and oral/monthly convenience",
   price=4000, per="year", price_what="~$330/mo net; Zepbound self-pay vials $349-499/mo, Medicare/TrumpRx ~$245/mo",
   price_src="judged: comparator Zepbound LillyDirect self-pay vials $349-499/month (Lilly)",
   region="US", note="Peak cut from $3.0B: 2030s US net price ~$4K not $6K; ex-US (licensed ex-China) excluded"),
 "MANE": dict(pool=50000000, pool_what="US men with androgenetic alopecia (living)", pool_src=AAD,
   elig=0.10, elig_what="seek prescription treatment (finasteride / minoxidil users)",
   elig_src="judged: ~5M US men on finasteride or minoxidil",
   share=0.10, share_why="first approved oral minoxidil; vs ~$15/mo generic off-label oral minoxidil",
   price=1500, per="year", price_what="cash/telehealth ~$125/mo net; generic oral minoxidil ~$15/mo, finasteride ~$10-30/mo",
   price_src="judged: comparator generic minoxidil/finasteride cash prices (GoodRx); branded premium assumed",
   region="US", note="Peak cut from $1.0B: $2K/yr cash price unlikely against ~$15/mo generic"),
 "NKTX": dict(pool=70000, pool_what="people living with myositis (IIM), US (pool table / NORD)", pool_src=NORD,
   elig=0.20, elig_what="refractory to steroids + IVIg/rituximab",
   elig_src="judged: ~20% refractory in IIM cohorts",
   share=0.15, share_why="off-the-shelf CAR-NK vs autologous CD19 CAR-T and T-cell engagers",
   price=250000, per="course", price_what="one course; ~half of autologous CD19 CAR-T list (~$450-500K)",
   price_src="judged: comparator Breyanzi/Kymriah list ~$450-500K per infusion (BMS/Novartis)",
   region="US", note="2.1K courses/yr = 15% of refractory pool a year (backlog draw); SSc and other indications excluded"),
 "PDSB": dict(pool=154270, pool_what="new colorectal cancers a year, US (SEER 2025 est.)", pool_src=SEER_CRC,
   elig=0.10, elig_what="unresectable liver-dominant MSS mets (~50%×70%×95%), HAI-pump eligible (~30%)",
   elig_src="judged: HAI pump available at few centres; NCI trial uses pump + floxuridine",
   share=0.25, share_why="2L/3L add-on to HAI; limited by pump centres and surgery",
   price=90000, per="course", price_what="~4-6 months; 3L mCRC comparator Fruzaqla ~$25K/28 days list, ~20% net",
   price_src="judged: comparator Fruzaqla (fruquintinib) list ~$25K per 28 days (drugs.com price guide)",
   region="US", note="Peak cut from $720M: HAI-pump eligibility cuts the pool; EU (few HAI centres) excluded"),
 "REPL": dict(pool=10000, pool_what="US advanced melanoma progressing on PD-1 a year (company ~10K; ~8.4K deaths/yr)", pool_src=REPL_MKT,
   elig=0.85, elig_what="has injectable lesions", elig_src="judged: most advanced melanoma has injectable cutaneous/nodal disease",
   share=0.35, share_why="first approved oncolytic post-PD-1 (NCCN 2A); vs Amtagvi TIL, Opdualag, trials",
   price=250000, per="course", price_what="$30,045/mL list (10^7 PFU/mL); ~9-10 mL a course ≈ $280K, ~10% net",
   price_src=TUDRIQEV, region="US", note="Launched Oct 6 2026; no revenue disclosed yet; course volume is our estimate"),
 "SPRO": dict(pool=17800, pool_what="people living with IgG4-RD, US (5.3/100K, 2019; rising)", pool_src=IGG4_US,
   elig=0.60, elig_what="relapsing / steroid-dependent, needing steroid-sparing therapy",
   elig_src="judged: most IgG4-RD relapses on steroid taper",
   share=0.25, share_why="monthly SC CD40L vs Uplizna (approved), rituximab off-label, obexelimab",
   price=195000, per="year", price_what="Uplizna WAC $140,248/dose, 2 doses/yr ≈ $280K list; ~30% lower net",
   price_src=UPLIZNA, region="US", note="EU/JP excluded; prevalence rising with recognition"),
 "TYRA": dict(pool=84870, pool_what="new bladder cancers a year, US (SEER 2025 est.)", pool_src=SEER_BLAD,
   elig=0.32, elig_what="NMIBC 75% × LG intermediate-risk ~40% × FGFR3+ ~70%, ×1.5 for recurrences",
   elig_src="judged: FGFR3 mutated in most low-grade papillary tumours; IR recurs often",
   share=0.25, share_why="oral adjuvant vs TURBT + intravesical chemo; J&J TAR-210 competes",
   price=150000, per="year", price_what="oral FGFR3-selective; Balversa list well above $200K/yr, earlier-line discount",
   price_src="judged: comparator Balversa (erdafitinib) list (drugs.com price guide)",
   compliance=0.75, region="US", note="~9 months on drug per episode; achondroplasia and UTUC valued separately"),
 "XERS": dict(pool=14000000, pool_what="Americans with hypothyroidism (~5% of age 12+)", pool_src=NIDDK_HYPO,
   elig=0.30, elig_what="TSH above goal on oral levothyroxine",
   elig_src=TSH_ES,
   share=0.03, share_why="weekly SC injection for poor oral control; payers step through generic and Tirosint",
   price=5000, per="year", price_what="premium over Tirosint (~$1.5-2K/yr list), far above generic LT4",
   price_src="judged: comparator Tirosint list ~$1.5-2K/yr (GoodRx); weekly device premium",
   region="US", note="Peak cut from $1.2B: $8K/yr for levothyroxine is not credible; base business valued separately"),
}

def calc(b): return b["pool"] * b.get("elig", 1) * b["share"] * b["price"] * b.get("compliance", 1)

BASIS = {
 "ADAG": "154K US CRC/yr x ~10% 3L+ MSS no-liver-met x 25% x ~$120K per course",
 "BCAX": "72K US head & neck/yr x 30% 1L R/M HPV-neg x 30% x ~$180K per course",
 "CLDX": "1.2M US+EU5 diagnosed CU x 35% refractory CSU x 12% x ~$31K blended net/yr",
 "NKTX": "70K US myositis x 20% refractory x 15% x ~$250K per CAR-NK course",
 "REPL": "10K US post-PD-1 melanoma/yr x 85% injectable x 35% x ~$250K per course",
 "SPRO": "17.8K US IgG4-RD x 60% relapsing x 25% x ~$195K net/yr (Uplizna ~$280K list)",
 "AQST": "3.4M US epinephrine-Rx x 5% x ~$600 net/yr (neffy-parity WAC $710/2-pack, ~35% off)",
 "DMAC": "690K US ischemic strokes x 30% non-reperfused moderate x 15% x ~$20K per course",
 "IFRX": "220K US+EU5 AAV x 18% active/yr x 30% x ~$100K blended net (US $120K, EU ~55%)",
 "KLRA": "104M US obese x 15% on AOM x 4% share x ~$4K net/yr (2030s incretin pricing)",
 "MANE": "50M US men AGA x 10% treated x 10% share x ~$1.5K/yr cash net",
 "PDSB": "154K US CRC/yr x 10% liver-dominant MSS, HAI-eligible x 25% x ~$90K per course",
 "TYRA": "85K US bladder/yr x 32% FGFR3+ LG IR episodes x 25% x $150K/yr x 75% on drug",
 "XERS": "14M US hypothyroid x 30% TSH above goal x 3% x ~$5K net/yr (weekly SC LT4)",
}
for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    r["inputs_reviewed"] = REV
    if "skip" in b: continue
    c = calc(b)
    r["treated"] = round(b["pool"] * b.get("elig", 1) * b["share"] * b.get("compliance", 1))
    r["net_price"] = b["price"]
    r["peak_basis"] = BASIS[t]
    if abs(c / r["peak_sales"] - 1) > 0.15:
        r["peak_sales"] = round(c, -6)
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g13 peak builds:", {t: (round(calc(b) / 1e6) if "skip" not in b else "skip") for t, b in B.items()})
