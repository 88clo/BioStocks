"""Dec 19 2026, peak arithmetic group g12: ACRV APMD BBTX CING DFTX FATE IDYA KARD MAIA NKTR PCVX RCUS SPRB TVTX XENE.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each number sourced or marked 'judged') for the lead
program, and moves peak_sales / net_price / peak_basis where the sourced arithmetic differs from our old number by >15%.
Epidemiology from PubMed (DOIs), SEER/CDC/NIMH reference pages and company releases; prices from the CDC vaccine price list
and Merck's Welireg WAC sheet (fetched Dec 19) or comparator list prices marked 'judged'. Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

AD_EPI = "https://doi.org/10.1016/j.jid.2018.08.028"   # Chiesa Fuxench 2019 (PMID 30389491): adult AD 7.3%, 39.9% moderate/severe
DUPI = "judged: comparator Dupixent WAC ~$50K/yr (https://www.drugs.com/price-guide/dupixent) less ~35% net"
SEER_LUNG = "https://seer.cancer.gov/statfacts/html/lungb.html"
SEER_UTER = "https://seer.cancer.gov/statfacts/html/corp.html"
SEER_KID = "https://seer.cancer.gov/statfacts/html/kidrp.html"

B = {
 "ACRV": dict(pool=69120, pool_what="new endometrial cancers a year, US (incidence)", pool_src=SEER_UTER,
   elig=0.08, elig_what="recurrent after platinum + anti-PD-1 and OncoSignature-positive (~half)",
   elig_src="judged: ~13.9K US endometrial deaths/yr (SEER) bound the post-IO pool; ~50% biomarker-positive",
   share=0.30, share_why="only biomarker-selected option post-IO vs chemo/ADCs",
   price=180000, per="year", price_what="oncology small molecule ~$15K/mo list, ~15% net discount",
   price_src="judged: comparator Lynparza ~$17K/mo list (https://www.drugs.com/price-guide/lynparza)",
   compliance=0.5, region="US", note="~6 months on drug (2L+ PFS); lead discontinued Dec 9, so this is moot for value"),
 "APMD": dict(pool=29_400_000, pool_what="US adults with obstructive sleep apnea (living)",
   pool_src="https://aasm.org/resources/pdf/sleep-apnea-economic-crisis.pdf",
   elig=0.20, elig_what="diagnosed (AASM: ~80% undiagnosed)", elig_src="https://aasm.org/resources/pdf/sleep-apnea-economic-crisis.pdf",
   share=0.025, share_why="first OSA pill; CPAP/GLP-1/Inspire alternatives; primary-care payer step edits",
   price=4000, per="year", price_what="oral pill ~$500/mo list less ~35% net; Zepbound (OSA) ~$1,060/mo list",
   price_src="judged: comparator Zepbound (first approved OSA drug, Dec 2024) list ~$1,060/mo per Lilly; Sunosi list (https://www.drugs.com/price-guide/sunosi)",
   compliance=0.8, region="US", note="nightly chronic pill; ~80% of a year on drug"),
 "BBTX": dict(pool=16_500_000, pool_what="US adults with atopic dermatitis (living; 7.3% prevalence)", pool_src=AD_EPI,
   elig=0.40, elig_what="moderate-to-severe (28.9% moderate + 11% severe)", elig_src=AD_EPI,
   share=0.01, share_why="long-acting IL-4Ra x IL-31 (itch) vs Dupixent, IL-13s, OX40s; Ph1 today",
   price=32000, per="year", price_what="Dupixent-class biologic ~$50K/yr WAC less ~35% net", price_src=DUPI,
   region="US", note="US only; ex-US and CSU/prurigo add-ons not in the peak"),
 "CING": dict(pool=22_600_000, pool_what="US people with ADHD (7.1M children diagnosed + 15.5M adults)",
   pool_src="https://www.cdc.gov/adhd/data/index.html ; adults https://doi.org/10.15585/mmwr.mm7340a1",
   elig=0.35, elig_what="taking ADHD medication (~half of children, ~1/3 of adults)", elig_src="https://doi.org/10.15585/mmwr.mm7340a1",
   share=0.003, share_why="another once-daily dexmethylphenidate; generic stimulants dominate",
   price=3500, per="year", price_what="branded ER stimulant ~$450/mo list less ~35%; generics <$100/mo",
   price_src="judged: comparator Azstarys list (https://www.goodrx.com/azstarys)",
   compliance=0.85, region="US", note="net price cut from $8K (above branded stimulant list prices)"),
 "DFTX": dict(pool=6_800_000, pool_what="US adults with GAD in the past year (2.7%)",
   pool_src="https://www.nimh.nih.gov/health/statistics/generalized-anxiety-disorder",
   elig=0.323, elig_what="serious impairment (NIMH: 32.3% of past-year GAD)",
   elig_src="https://www.nimh.nih.gov/health/statistics/generalized-anxiety-disorder",
   share=0.06, share_why="in-clinic dosing day (REMS sites cap volume); Spravato reaches ~2% of TRD",
   price=15000, per="year", price_what="~2 dosing sessions/yr at ~$7.5K net each incl. drug",
   price_src="judged: comparator Spravato (in-clinic esketamine) list (https://www.drugs.com/price-guide/spravato)",
   region="US", note="MDD not in the lead peak"),
 "FATE": dict(pool=204295, pool_what="US people living with SLE (CDC registries meta-analysis)",
   pool_src="https://doi.org/10.1002/art.41632",
   elig=0.08, elig_what="lupus nephritis (~40%) refractory to >=2 lines (~20%)",
   elig_src="judged: LN in ~40% of SLE; ~20% refractory after Benlysta/Lupkynis/obinutuzumab",
   share=0.20, share_why="one-time allogeneic CAR-T; peak year draws ~20% of the refractory backlog",
   price=350000, per="course", price_what="one-time off-the-shelf CAR-T below autologous ~$490K list",
   price_src="judged: comparator Breyanzi (CD19 CAR-T) list (https://www.drugs.com/price-guide/breyanzi)",
   region="US", note="one-time therapy: prevalent refractory backlog, not incidence; falls after the backlog clears"),
 "IDYA": dict(pool=3700, pool_what="new uveal melanomas a year, US+EU5 (US 5.1/M; EU5 ~6/M)",
   pool_src="https://doi.org/10.1016/j.ophtha.2011.01.040",
   elig=0.5, elig_what="go on to metastasize", elig_src="judged: ~50% of uveal melanoma metastasizes (NORD/Orphanet)",
   share=0.65, share_why="HLA-agnostic 1L oral combo; Kimmtrak only HLA-A*02:01+",
   price=250000, per="year", price_what="US ~$330K/yr net, EU5 at ~55%, patient-weighted",
   price_src="judged: crizotinib alone ~$20K/mo list (https://www.drugs.com/price-guide/xalkori); Kimmtrak far higher",
   compliance=0.85, region="US+EU5", note="product sales (Servier pays royalties ex-US); ~10 months on drug per patient"),
 "KARD": dict(pool=2_100_000, pool_what="adults with DCM, US+EU5 (~1 in 250 of ~525M adults)",
   pool_src="https://doi.org/10.1038/nrcardio.2013.105",
   elig=0.2, elig_what="genetic DCM (TTN truncations, MYH7 and other sarcomere variants)",
   elig_src="https://doi.org/10.1038/nrcardio.2013.105",
   share=0.08, share_why="first myosin activator in a genotype-defined subset; on top of HF GDMT",
   price=58000, per="year", price_what="US ~$75K net (Camzyos launched at $89.5K WAC), EU5 at ~55%",
   price_src="judged: comparator Camzyos list (https://www.drugs.com/price-guide/camzyos)",
   compliance=0.9, region="US+EU5", note="old $150K net was above the only myosin-modulator comparator's list price"),
 "MAIA": dict(pool=226650, pool_what="new lung cancers a year, US (incidence)", pool_src=SEER_LUNG,
   elig=0.12, elig_what="NSCLC without driver reaching 3L after ICI and platinum",
   elig_src="judged: ~85% NSCLC, ~60% advanced, ~25% of those reach 3L post-ICI/chemo",
   share=0.20, share_why="3L vs docetaxel and TROP2/other ADCs",
   price=150000, per="year", price_what="novel 3L agent priced with oncology peers (~$15-18K/mo list)",
   price_src="judged: comparator Libtayo (partner ICI) list (https://www.drugs.com/price-guide/libtayo)",
   compliance=0.5, region="US", note="~6 months on drug in 3L"),
 "NKTR": dict(pool=16_500_000, pool_what="US adults with atopic dermatitis (living; 7.3% prevalence)", pool_src=AD_EPI,
   elig=0.40, elig_what="moderate-to-severe (28.9% moderate + 11% severe)", elig_src=AD_EPI,
   share=0.007, share_why="Treg mechanism, q4-12w maintenance; 4th+ biologic after Dupixent/IL-13s/OX40",
   price=32000, per="year", price_what="Dupixent-class biologic ~$50K/yr WAC less ~35% net", price_src=DUPI,
   region="US", note="US only; alopecia areata upside not in the lead peak"),
 "PCVX": dict(pool=335_000_000, pool_what="adults >=50, US+EU5+JP (~120M US; ACIP >=50 since Oct 2024)",
   pool_src="https://www.cdc.gov/pneumococcal/hcp/vaccine-recommendations/index.html",
   elig=0.045, elig_what="vaccinated in a year (~8M US new 50s+catch-up; ~7M ex-US)",
   elig_src="judged: US cohort turning 50 ~4M/yr plus catch-up; ex-US adult uptake well below US",
   share=0.5, share_why="broadest serotype coverage (31) vs PCV20 and PCV21 (Capvaxive)",
   price=183, per="course", price_what="US ~$240 (CDC $174 / private $299-302); ex-US ~$110; dose-weighted",
   price_src="https://www.cdc.gov/vaccines-for-children/media/pdfs/2026/09/Adult-Vaccine-Price-List-10-01-26.pdf",
   region="US+EU5+JP", note="one dose per adult; infant valued as its own program"),
 "RCUS": dict(pool=145000, pool_what="new kidney cancers a year, US 81K (SEER) + EU5 ~64K", pool_src=SEER_KID,
   elig=0.2, elig_what="clear-cell RCC (~75% of RCC) that is advanced/metastatic and treated",
   elig_src="judged: ~90% RCC, ~75% clear cell, ~30% advanced at diagnosis or relapse; EU5 from GLOBOCAN",
   share=0.3, share_why="HIF-2 class 2L+ and 1L combos; Welireg incumbent",
   price=235000, per="year", price_what="Welireg $374K/yr WAC; US ~$300K net, EU5 ~55%, blended",
   price_src="https://www.merckconnect.com/wp-content/uploads/sites/110/2023/09/Colorado-Pricing-Sheets-WELIREG-belzutifan.pdf",
   region="US+EU5", note="~1 year on drug per treated patient; Welireg WAC $31,162.50 per 90 x 40mg (30 days at 120mg)"),
 "SPRB": dict(pool=1650, pool_what="US MPS IIIB upper bound (<1 in 200,000; company)",
   pool_src="https://www.businesswire.com/news/home/20250814678929/en",
   elig=0.25, elig_what="alive, diagnosed, in the treatable window",
   elig_src="judged: ~18 US births/yr at 1:200K x ~15-20y survival = ~300-400 living",
   share=0.6, share_why="first disease-modifying therapy; ICV ERT needs specialist centers",
   price=750000, per="year", price_what="ultra-rare ICV ERT; small net discount",
   price_src="judged: comparator Brineura (ICV ERT, CLN2) list (https://www.drugs.com/price-guide/brineura)",
   region="US", note="BLA submitted Dec 2026; US launch 2H27 targeted"),
 "TVTX": dict(pool=190000, pool_what="US people with IgAN (~150K) or FSGS (~40K), living",
   pool_src="https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001438533&type=10-K",
   elig=0.5, elig_what="persistent proteinuria >=0.5-1 g/day (at risk of progression)",
   elig_src="judged: Travere 10-K market section; ~half of diagnosed IgAN above KDIGO proteinuria targets",
   share=0.2, share_why="only FSGS label; full IgAN approval; competes with Vanrafia/Fabhalta/APRIL mAbs",
   price=115000, per="year", price_what="launched at $9,900/mo WAC (~$119K/yr), modest net discount",
   price_src="judged: FILSPARI launch WAC $9,900/mo (Travere, Feb 2023); Q3 2026 net sales $200.2M (8-K)",
   region="US", note="Q3 2026 $200.2M (+120% YoY) = ~7K patient-years at run-rate; peak ~19K"),
 "XENE": dict(pool=4_700_000, pool_what="adults with active epilepsy, US 3.0M + EU5 ~1.7M (6.4/1,000)",
   pool_src="https://doi.org/10.15585/mmwr.mm6631a1 ; EU5 https://doi.org/10.1212/WNL.0000000000003509",
   elig=0.25, elig_what="focal-onset and uncontrolled on >=1 ASM (adjunct candidates)",
   elig_src="judged: ~60% focal; ~40% of focal not seizure-free on monotherapy",
   share=0.1, share_why="best-in-class adjunct efficacy (X-TOLE); Xcopri and generics; no titration",
   price=11400, per="year", price_what="US $14K net (Xcopri ~$14.5K WAC), EU5 at ~50%, patient-weighted",
   price_src="judged: comparator Xcopri list (https://www.drugs.com/price-guide/xcopri)",
   compliance=0.85, region="US+EU5", note="old $18K net was above Xcopri's list price"),
}

# Peaks moved to the sourced arithmetic (>15% off the old number); others reproduce within 15% and are kept.
NEW = {
 "ACRV": (150e6, 180000, "69K US endometrial/yr x 8% post-IO biomarker+ x 30% x $180K x 0.5 yr = $150M"),
 "BBTX": (2.1e9, 32000, "6.6M US mod-severe AD adults x 1% x $32K net = $2.1B (US only)"),
 "CING": (None, 3500, None),
 "DFTX": (2.0e9, None, "2.2M US seriously impaired GAD x 6% x $15K/yr = $2.0B"),
 "IDYA": (260e6, 250000, "1.85K mUM/yr US+EU5 x 65% x $250K blended x 0.85 yr = $260M product"),
 "KARD": (1.75e9, 58000, "420K genetic DCM US+EU5 x 8% x $58K blended x 0.9 = $1.75B"),
 "MAIA": (410e6, 150000, "27K US 3L NSCLC/yr x 20% x $150K/yr x 0.5 yr = $410M"),
 "NKTR": (None, 32000, None),
 "PCVX": (1.4e9, 183, "15M adult PCV doses/yr US+EU5+JP x 50% x $183 blended = $1.4B"),
 "RCUS": (2.0e9, 235000, "29K advanced ccRCC/yr US+EU5 x 30% x $235K blended = $2.0B"),
 "XENE": (1.15e9, 11400, "1.2M adjunct focal epilepsy US+EU5 x 10% x $11.4K x 0.85 = $1.15B"),
}

for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    pk, np_, basis = NEW.get(t, (None, None, None))
    if pk: r["peak_sales"] = pk
    if np_: r["net_price"] = np_
    if basis: r["peak_basis"] = basis
    r["inputs_reviewed"] = REV

x = R["XENE"]
if "$1.6B peak at 90%" in (x.get("val_note") or ""):
    x["val_note"] = x["val_note"].replace(
        "Epilepsy lead: $1.6B peak at 90% (net price $18K, a premium to Xcopri's ~$14.5K WAC for best-in-class seizure reduction).",
        "Epilepsy lead: $1.15B peak at 90% (~$14K US net, below Xcopri's ~$14.5K WAC; EU5 at ~50%).")

json.dump(D, open(p, "w"), ensure_ascii=False)
print("peak_build set:", len(B))
