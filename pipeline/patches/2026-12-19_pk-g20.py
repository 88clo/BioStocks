"""Dec 19 2026, peak arithmetic group pk-g20: AKBA ARWR BIOA COLL DTIL GERN IMUX KRYS MGNX NUVB PLYX ROIV STRO VCEL ZNTL.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each with its source) for the lead program.
Peak changes: ROIV $720M -> $870M (LISRAYA list price is $35K/month = $420K/yr, not the $90K we carried);
ZNTL $700M -> $525M (PROC is a ~6-7 month course, not a full patient-year). COLL and VCEL skipped (multi-line
businesses; no single product reproduces the company peak). Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"
PM = "https://pubmed.ncbi.nlm.nih.gov/"

B = {
 "AKBA": {"pool": 550000, "pool_what": "US patients on dialysis (living)", "pool_src": "https://www.usrds.org/annual-data-report/",
          "elig": 0.85, "elig_what": "anemic and on an ESA (most dialysis patients)", "elig_src": "judged: ESA use is near-universal in US in-center dialysis (USRDS ADR anemia chapter)",
          "share": 0.17, "share_why": "oral HIF-PHI vs injectable ESAs inside the bundle; ~11.5K patients today",
          "price": 1250, "per": "year", "price_what": "post-TDAPA bundled price ~$1,000-1,500 per patient-year (company)",
          "price_src": "judged: management's post-TDAPA guide of ~$1,000-1,500/patient-year (Q3 2026 call, per our val_note); TDAPA ends Dec 31 2026",
          "region": "US", "note": "chronic: treated prevalence. Price collapses from TDAPA add-on to bundle in Jan 2027"},
 "ARWR": {"pool": 6400000, "pool_what": "adults with sHTG (TG 500-2,000), US 3.4M + EU5 ~3M, living",
          "pool_src": PM + "21247544/",
          "share": 0.022, "share_why": "~140K on an APOC3 drug; Ionis Tryngolza first in sHTG; quarterly dosing helps",
          "price": 25000, "per": "year", "price_what": "blend: US net ~$32K (well below FCS WAC $60K), EU ~55% of US",
          "price_src": "judged: Redemplo FCS WAC $60K/yr (Arrowhead launch, Nov 2025); sHTG price assumed ~half; EU at ~55% of US net",
          "region": "US+EU5", "note": "US 1.7% of adults = 3.4M (NHANES 2001-06, Christian 2011); EU5 pool judged at a similar adult prevalence"},
 "BIOA": {"pool": 30000000, "pool_what": "US adults with ASCVD (living)", "pool_src": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001303",
          "elig": 0.376, "elig_what": "hsCRP >= 2 mg/L despite statin (residual inflammatory risk)", "elig_src": PM + "40112036/",
          "share": 0.05, "share_why": "oral, once daily; colchicine cheap; needs a CV outcomes trial first",
          "price": 4000, "per": "year", "price_what": "comparator Leqvio list ~$6,500/yr (2 doses x $3,250), ~40% net discount",
          "price_src": "judged: comparator Leqvio (inclisiran) launched at $3,250/dose, 2 doses/yr (Novartis, Dec 2021); primary-care CV net ~40% below list",
          "region": "US", "note": "Ph2 asset; peak is 'if it works' and needs a CVOT; 37.6% = 31.9% inflammatory + 5.7% combined risk in statin-treated PCI patients"},
 "COLL": {"skip": "multi-product specialty pharma (JORNAY PM, AZSTARYS, Belbuca, Xtampza, Nucynta); peak = company revenue guide $825-855M, no single product dominates"},
 "DTIL": {"pool": 590000, "pool_what": "US adults with chronic hepatitis B (0.23% NHANES 2017-20), living",
          "pool_src": PM + "39879587/",
          "elig": 0.3, "elig_what": "diagnosed and linked to care (only ~19% diagnosed in privately insured)", "elig_src": PM + "32271388/",
          "share": 0.045, "share_why": "one-time functional cure drawn from the diagnosed backlog ~4-5%/yr; NUCs cheap",
          "price": 90000, "per": "course", "price_what": "one-time; ~5 yrs of branded NUC (Vemlidy) cost; HCV cures net ~$25-50K",
          "price_src": "judged: comparator Vemlidy (TAF) branded NUC ~$1.5K/month list (Gilead) -> ~5 years of therapy; no approved HBV cure",
          "region": "US", "note": "one-time: yearly courses from a prevalent backlog; ex-US (Asia) upside not in this build"},
 "GERN": {"pool": 13200, "pool_what": "US lower-risk MDS patients needing treatment for anemia (ICER), living",
          "pool_src": "https://pharmaphorum.com/news/icer-says-gerons-just-approved-rytelo-too-pricey",
          "elig": 0.5, "elig_what": "transfusion-dependent, ESA-relapsed/refractory/ineligible (label)", "elig_src": "judged: RYTELO label is post-ESA TD LR-MDS; ~half of the anemic pool",
          "share": 0.23, "share_why": "patient-years on drug; luspatercept 1L/2L leads; ~0.8K pt-yrs today",
          "price": 300000, "per": "year", "price_what": "US list ~$365K/yr, ~18% net (Medicare/340B)",
          "price_src": "https://icer.org/news-insights/press-releases/institute-for-clinical-and-economic-review-publishes-final-evidence-report-on-treatment-for-anemia-in-myelodysplastic-syndrome/",
          "region": "US", "note": "chronic; Germany launch small. 2026 guide $220-240M"},
 "IMUX": {"pool": 900000, "pool_what": "US adults with MS (~727K in 2010, ~0.9M extrapolated to 2017), living",
          "pool_src": PM + "30770430/",
          "elig": 0.3, "elig_what": "progressive MS (PPMS + SPMS)", "elig_src": "judged: ~10-15% PPMS + ~15-20% SPMS of prevalent MS",
          "share": 0.03, "share_why": "few progressive options (Ocrevus PPMS); oral; both RMS Ph3s failed",
          "price": 65000, "per": "year", "price_what": "comparator Ocrevus launch list $65K/yr; oral DMT net similar",
          "price_src": "judged: comparator Ocrevus launched at $65,000/yr list (Genentech, Mar 2017), the only PPMS-approved DMT",
          "region": "US", "note": "option value only: PROTECT-MS fate depends on the strategic review"},
 "KRYS": {"pool": 3850, "pool_what": "US patients who could benefit from COL7A1 therapy (genetic modelling), living",
          "pool_src": PM + "31920360/",
          "share": 0.45, "share_why": "only topical redosable DEB therapy; Zevaskyn (one-time grafts) competes in RDEB",
          "price": 1135000, "per": "year", "price_what": "52 weekly vials x $24,250 WAC = $1.26M, ~10% net",
          "price_src": "judged: VYJUVEK WAC $24,250/vial at launch (Krystal, May 2023), weekly dosing per label",
          "compliance": 0.62, "region": "US",
          "note": "chronic; ~62% of weekly doses used (wound-driven). Q3 2026 $127M = ~$510M run-rate. EU/Japan launches are upside"},
 "MGNX": {"pool": 50000, "pool_what": "R/M head & neck SCC starting systemic therapy a year, US+EU5", "pool_src": "https://seer.cancer.gov/statfacts/html/oralcav.html",
          "elig": 0.6, "elig_what": "reach 2L+ after pembrolizumab +/- chemo", "elig_src": "judged: ~60% of 1L R/M HNSCC patients get a 2L",
          "share": 0.12, "share_why": "4th+ ADC in 2L SCCHN behind ifinatamab deruxtecan and others",
          "price": 85000, "per": "course", "price_what": "blend: US ~$100K/course (~$22K/mo x ~4.5 mo), EU ~55%",
          "price_src": "judged: late-line ADC list ~$20-25K/month (Padcev/Tivdak class) x ~4-5 months median duration, ~15% net",
          "region": "US+EU5", "note": "acute course: yearly incidence. Ph1 asset"},
 "NUVB": {"pool": 11000, "pool_what": "ROS1+ advanced NSCLC on TKI therapy, US ~6K + EU5 ~5K, living",
          "pool_src": PM + "22215748/",
          "share": 0.3, "share_why": "best-in-class ROS1 TKI vs repotrectinib, entrectinib, crizotinib, lorlatinib",
          "price": 260000, "per": "year", "price_what": "US WAC $31,257/30 days (~$380K/yr), ~13% net -> $330K; EU ~55%",
          "price_src": "https://nuvationbio.com/wp-content/uploads/2026/03/WAC-Price-Letter-CT-CO-MAT-IBT-0113-Jan-2026.pdf",
          "region": "US+EU5", "note": "ROS1 = 1.7% of NSCLC; US NSCLC ~190K/yr -> ~3.3K ROS1/yr, ~2.3K advanced x ~2.5 yrs on TKI. Ex-US is Eisai product sales"},
 "PLYX": {"pool": 1500, "pool_what": "living CLN2/CLN3 Batten patients, US+EU5", "pool_src": PM + "12025857/",
          "share": 0.3, "share_why": "oral; Brineura (CLN2 ERT) entrenched; no CLN3 therapy; no efficacy data yet",
          "price": 250000, "per": "year", "price_what": "judged ultra-rare oral, well below Brineura ~$700K/yr; EU blended",
          "price_src": "judged: comparator Brineura (cerliponase alfa) ~$702K/yr list at 2017 launch (BioMarin); oral repurposed small molecule priced far lower",
          "region": "US+EU5", "note": "NCL up to 1/12,500 births (Nordic), ~1-4/100K elsewhere; ~6M births/yr US+EU5 x ~10-15 yr survival -> ~1.5K living"},
 "ROIV": {"pool": 34000, "pool_what": "US people with dermatomyositis, living (product sales)",
          "pool_src": "https://www.biopharmadive.com/news/fda-priovant-pfizer-lisraya-brepocitinib-approved/829021/",
          "elig": 0.3, "elig_what": "adult, active disease needing an advanced therapy after steroids", "elig_src": "judged: ~30% refractory/steroid-dependent, IVIG-type candidates",
          "share": 0.25, "share_why": "first oral DM drug; IVIG (Octagam) the only approved alternative",
          "price": 340000, "per": "year", "price_what": "US list $35K/month = $420K/yr, ~20% net",
          "price_src": "https://medcitynews.com/2026/08/roivant-sciences-priovant-brepocitinib-lisraya-dermatomyositis-jak1-tyk2-inhibitor-fda-approval-inflammation-immunology-rare-disease-roiv/",
          "region": "US", "note": "product sales; Roivant's 65% FD Priovant stake and Pfizer royalty applied elsewhere. Roivant cites ~70K US DM; we use 34K"},
 "STRO": {"pool": 100000, "pool_what": "2L+ advanced patients a year in TF-expressing tumor types (cervical, HNSCC, pancreatic, NSCLC...), US",
          "pool_src": "https://seer.cancer.gov/statfacts/",
          "elig": 0.4, "elig_what": "TF-high by IHC", "elig_src": "judged: TF overexpression common in cervical, HNSCC, pancreatic; ~40% across the basket",
          "share": 0.1, "share_why": "Tivdak shows a small TF market; DAR8 exatecan must beat it and Topo-I ADCs",
          "price": 150000, "per": "course", "price_what": "US ADC list ~$25K/month x ~6 months; Part B, small net discount",
          "price_src": "judged: comparator Tivdak (TF-ADC) / Padcev list ~$20-25K/month x ~6 months median duration",
          "region": "US", "note": "Ph1 dose escalation; no tumor type chosen yet"},
 "VCEL": {"skip": "two lines: MACI ~15K implants/yr x ~$45K = ~$675M plus burn care (Epicel/NexoBrid) ~$175M; one product cannot reproduce the $850M company peak"},
 "ZNTL": {"pool": 27000, "pool_what": "platinum-resistant ovarian cancer a year, US ~12K + EU5 ~15K",
          "pool_src": "https://seer.cancer.gov/statfacts/html/ovary.html",
          "elig": 0.5, "elig_what": "Cyclin E1-positive by IHC", "elig_src": "judged: company states ~50% of PROC overexpress Cyclin E1",
          "share": 0.3, "share_why": "biomarker-selected oral monotherapy vs Elahere (FRa), relacorilant, chemo",
          "price": 130000, "per": "course", "price_what": "blend: US ~$170K/course (~$28K/mo x ~7 mo, ~15% net), EU ~55%",
          "price_src": "judged: comparator Elahere WAC $6,355/100mg vial at launch (ImmunoGen, Nov 2022), ~$25K+/3-week cycle",
          "region": "US+EU5", "note": "acute course: yearly incidence. Was $700M = 4K patients x a full year at $175K; PROC median duration is ~6-7 months"},
}

FIX = {
 "ROIV": {"peak_sales": 870e6, "net_price": 340000, "peak_basis": "DM 34K US x 30% advanced x 25% x $340K net ($420K list) = $870M"},
 "ZNTL": {"peak_sales": 525e6, "net_price": 130000, "peak_basis": "27K PROC/yr US+EU5 x 50% CycE1+ x 30% x $130K/course = $525M"},
}
for t, b in B.items():
    r = R[t]; r["peak_build"] = b; r["inputs_reviewed"] = REV
    for k, v in FIX.get(t, {}).items(): r[k] = v
z = R["ZNTL"]
if "Peak $700M" in (z.get("val_note") or ""):
    z["val_note"] = z["val_note"].replace("Peak $700M: ~4K Cyclin E1+ PROC patients a year in the US/EU at ~$180K.",
        "Peak $525M: 27K PROC a year in the US/EU5 x 50% Cyclin E1+ x 30% share x ~$130K per course.")
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g20: peak_build on", len(B), "tickers")
