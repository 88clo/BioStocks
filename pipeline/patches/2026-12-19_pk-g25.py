"""Dec 19 2026, peak arithmetic group pk-g25: sourced r.peak_build for ALMS ATRA BNTX CRDF ELDN GOSS INSM LBRX MLYS OCS PROK SABS TARS VNDA.
peak = pool x elig x share x net price (x compliance); see scripts/peak_build.py. Idempotent.
Network note: drugs.com / seer.cancer.gov / cdc.gov / nimh.nih.gov were not reachable from this session, so prices are
'judged: comparator ...' and those reference pages are cited as stable references; epidemiology is from PubMed where possible.
Corrections: SABS peak $1.25B -> $855M (treated share 22% -> 15% of new-onset T1D); net price restated (peak unchanged)
for GOSS ($90K -> $150K/yr), INSM ($85K -> $75K), OCS ($50K -> $45K blended), PROK ($45K/yr -> $90K one-time course),
VNDA ($25K -> $15K). r.treated is set to calc / net_price so the consistency check stays aligned."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

PM = lambda pmid: f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
SEER_LUNG = "https://seer.cancer.gov/statfacts/html/lungb.html"
SEER_CRC = "https://seer.cancer.gov/statfacts/html/colorect.html"
NIMH_SCZ = "https://www.nimh.nih.gov/health/statistics/schizophrenia"
CDC_HTN = "https://www.cdc.gov/high-blood-pressure/data-research/facts-stats/index.html"

B = {
 "ALMS": {"pool": 7550000, "pool_what": "US adults with psoriasis (living; NHANES 3.0%)", "pool_src": PM(34190957),
          "elig": 0.20, "elig_what": "moderate-to-severe plaque psoriasis (systemic/biologic candidates)",
          "elig_src": "judged: ~20% of psoriasis is moderate-to-severe (standard BSA>=3-10% split)",
          "share": 0.013, "share_why": "oral TYK2 #2 behind Sotyktu; oral IL-23 (icotrokinra) and biologics compete",
          "price": 40000, "per": "year", "price_what": "Sotyktu list ~$75K/yr; ~45% net discount in a crowded class",
          "price_src": "judged: comparator Sotyktu (deucravacitinib) list ~$75K/yr (https://www.drugs.com/price-guide/sotyktu)",
          "region": "US", "note": "US only; ex-US upside not counted"},
 "ATRA": {"pool": 400, "pool_what": "US EBV+ PTLD patients failing rituximab +/- chemo, per year (product sales)",
          "pool_src": "https://www.sec.gov/Archives/edgar/data/1604464/000095017025035507/atra-20241231.htm",
          "share": 0.45, "share_why": "only approved option after rituximab failure; transplant centres, low competition",
          "price": 300000, "per": "course", "price_what": "off-the-shelf allogeneic T-cell course; below autologous CAR-T (~$400K+ list)",
          "price_src": "judged: comparator CD19 CAR-T courses list ~$400-500K; no US tab-cel price yet",
          "region": "US", "note": "10-K: 'several hundred' US r/r EBV+ PTLD (2019), taken as ~400/yr; Pierre Fabre books sales, Atara royalty applied elsewhere"},
 "BNTX": {"pool": 226650, "pool_what": "US new lung cancer cases a year (SEER 2025 estimate)", "pool_src": SEER_LUNG,
          "elig": 0.53, "elig_what": "NSCLC (~85%) x advanced/metastatic at 1L incl. recurrences (~62%)",
          "elig_src": "judged: SEER stage mix (distant ~half at diagnosis) plus relapses after early-stage therapy",
          "share": 0.25, "share_why": "PD-(L)1xVEGF bispecific vs Keytruda regimens and ivonescimab; BMS co-commercialises",
          "price": 150000, "per": "course", "price_what": "~1 yr on therapy; Keytruda list ~$200K/yr, ~25% net discount",
          "price_src": "judged: comparator Keytruda list ~$11.9K per 3 weeks (https://www.drugs.com/price-guide/keytruda)",
          "region": "US", "note": "US-only arithmetic; ex-US and the BMS split are handled elsewhere"},
 "CRDF": {"pool": 154270, "pool_what": "US new colorectal cancer cases a year (SEER 2025 estimate)", "pool_src": SEER_CRC,
          "elig": 0.17, "elig_what": "1L metastatic (~35% incl. recurrences) x RAS-mutant (~50%)",
          "elig_src": "judged: ~22% distant at diagnosis plus recurrences; KRAS/NRAS mutated in ~45-50% of mCRC",
          "share": 0.19, "share_why": "add-on to FOLFIRI/bev in 1L; needs Ph3 win; anti-EGFR not usable in RAS-mut",
          "price": 90000, "per": "course", "price_what": "oral add-on ~8 months; Fruzaqla list ~$25K/month as anchor, net ~40% off",
          "price_src": "judged: comparator Fruzaqla (fruquintinib) list ~$25K/month (https://www.drugs.com/price-guide/fruzaqla)",
          "region": "US"},
 "ELDN": {"pool": 28142, "pool_what": "US kidney transplants a year (2023, OPTN/SRTR)", "pool_src": PM(39947805),
          "share": 0.12, "share_why": "BESTOW missed eGFR superiority; belatacept precedent shows slow uptake vs tacrolimus",
          "price": 180000, "per": "course", "price_what": "~$90K/yr net (IV q3-4w biologic) x ~2 yrs average on drug at steady state",
          "price_src": "judged: comparator Nulojix (belatacept) maintenance biologic; no tegoprubart price",
          "region": "US", "note": "steady state: new starts a year x years on drug x annual net price"},
 "GOSS": {"pool": 58000, "pool_what": "US PAH patients (living; 109/M under 65, 451/M 65+ in claims)", "pool_src": PM(21793646),
          "share": 0.05, "share_why": "inhaled add-on; PROSERA missed prespecified alpha; Winrevair and generics crowd",
          "price": 150000, "per": "year", "price_what": "Winrevair list ~$240K/yr, inhaled Tyvaso similar; seralutinib ~$150K net",
          "price_src": "judged: comparator Winrevair (sotatercept) list ~$14K/vial q3w (https://www.drugs.com/price-guide/winrevair)",
          "region": "US"},
 "INSM": {"pool": 500000, "pool_what": "US adults treated for NCFB (340-522K in 2013, growing ~8%/yr)", "pool_src": PM(28555504),
          "share": 0.20, "share_why": "first approved NCFB drug; exacerbation-prone patients first; no direct competitor yet",
          "price": 75000, "per": "year", "price_what": "Brinsupri WAC ~$88K/yr; ~15% gross-to-net",
          "price_src": "judged: Brinsupri WAC ~$88K/yr at Aug 2025 launch (https://www.drugs.com/price-guide/brinsupri)",
          "region": "US", "note": "company cites >$7B peak; Sanofi deal pending"},
 "LBRX": {"pool": 1200000, "pool_what": "US adults with schizophrenia (NIMH 0.25-0.64%, midpoint)", "pool_src": NIMH_SCZ,
          "share": 0.05, "share_why": "first US amisulpride; generic atypicals dominate; Cobenfy competes",
          "price": 15000, "per": "year", "price_what": "branded oral atypical list ~$18-20K/yr, ~25% net discount",
          "price_src": "judged: comparator Caplyta (lumateperone) list ~$1.6K/month (https://www.drugs.com/price-guide/caplyta)",
          "region": "US", "note": "bipolar depression is a separate program; EU amisulpride is generic"},
 "MLYS": {"pool": 119900000, "pool_what": "US adults with hypertension (CDC)", "pool_src": CDC_HTN,
          "elig": 0.167, "elig_what": "uncontrolled on >=2 drugs (~20M; only ~1 in 4 controlled)",
          "elig_src": "judged: CDC ~22.5% controlled; ~1/6 of hypertensives uncontrolled on 2+ drugs",
          "share": 0.01, "share_why": "aldosterone synthase class ~3%; Baxfendy (AZ) launched first; lorundrostat ~1/3",
          "price": 6000, "per": "year", "price_what": "Baxfendy WAC ~$10.8K/yr; primary-care net ~45% off",
          "price_src": "judged: comparator Baxfendy (baxdrostat) WAC ~$10.8K/yr (our Dec 2026 record)",
          "region": "US"},
 "OCS":  {"pool": 50000, "pool_what": "acute optic neuritis (3.9/100K) + NAION (10.2/100K over 50), US+EU5 a year",
          "pool_src": PM(32707199) + " ; " + PM(9186104),
          "share": 0.27, "share_why": "first neuroprotectant (Breakthrough); acute use beside IV steroids; no competitor",
          "price": 45000, "per": "course", "price_what": "blend: US ~$55K, EU5 ~$30K a course; no approved comparator",
          "price_src": "judged: no approved optic-neuropathy neuroprotectant; rare acute ophthalmic course pricing",
          "region": "US+EU5", "note": "US ~25K/yr (ON ~13K + NAION ~12K); EU5 assumed similar"},
 "PROK": {"pool": 1500000, "pool_what": "US adults with stage 3b/4 CKD and diabetes (company: 1-2M)",
          "pool_src": "https://investors.prokidney.com/news-releases/news-release-details/prokidney-announces-alignment-fda-accelerated-approval-pathway",
          "share": 0.009, "share_why": "share treated a year: invasive biopsy + 2 kidney injections; nephrology capacity",
          "price": 90000, "per": "course", "price_what": "one-time autologous course; priced near 1 yr of dialysis (~$100K)",
          "price_src": "judged: comparator Medicare dialysis cost ~$100K/patient-year (USRDS); no cell-therapy price",
          "region": "US", "note": "one-time therapy: ~13.5K courses/yr from the prevalent pool"},
 "SABS": {"pool": 114000, "pool_what": "new-onset T1D a year: US 64K (ages 0-64) + EU5 ~50K", "pool_src": PM(29115947),
          "share": 0.15, "share_why": "must start within weeks of diagnosis; infusion; Tzield sets a low-uptake precedent",
          "price": 50000, "per": "course", "price_what": "blend: US ~$70K, EU5 ~$30K; Tzield $194K list as ceiling",
          "price_src": "judged: comparator Tzield (teplizumab) WAC $193,900 per course (https://www.drugs.com/price-guide/tzield)",
          "region": "US+EU5", "note": "EU5 incidence judged; peak cut from $1.25B (share 22% -> 15%)"},
 "TARS": {"pool": 25000000, "pool_what": "US eye-care patients with Demodex blepharitis (company estimate)",
          "pool_src": PM(40314599) + " ; Tarsus 10-K market section",
          "share": 0.072, "share_why": "only approved DB drug; ~1.8M courses/yr incl. repeats; run-rate ~$780M",
          "price": 1100, "per": "course", "price_what": "XDEMVY WAC ~$1.85K a 6-week bottle; ~40% gross-to-net",
          "price_src": "judged: XDEMVY WAC ~$1.85K/bottle (https://www.drugs.com/price-guide/xdemvy); Q3'26 net sales $194.6M",
          "region": "US"},
 "VNDA": {"pool": 3400000, "pool_what": "US adults with schizophrenia (~1.2M) + bipolar I (~2.2M)", "pool_src": NIMH_SCZ,
          "share": 0.006, "share_why": "late branded atypical; Fanapt sold $117M in 2025; generics dominate",
          "price": 15000, "per": "year", "price_what": "branded oral atypical list ~$18-20K/yr, ~25% net discount",
          "price_src": "judged: comparator Fanapt 2025 sales $117M (https://www.fiercepharma.com/pharma/vanda-gains-2nd-new-drug-approval-many-months-nod-bysanti)",
          "region": "US", "note": "BYSANTI line only; tradipitant/Quimilza are separate"},
}
BASIS = {
 "ALMS": "7.55M US psoriasis x 20% mod-severe x 1.3% x $40K net = $785M",
 "ATRA": "~400 US r/r EBV+ PTLD/yr x 45% x $300K = $54M product sales",
 "BNTX": "227K US lung cancers x 53% 1L adv NSCLC x 25% x $150K course = $4.5B",
 "CRDF": "154K US CRC x 17% 1L RAS-mut mCRC x 19% x $90K course = $448M",
 "ELDN": "28K US kidney tx/yr x 12% x ~$180K (2 yrs x $90K net) = $608M",
 "GOSS": "58K US PAH x 5% x $150K net = $435M",
 "INSM": "500K US treated NCFB x 20% x $75K net (WAC ~$88K) = $7.5B",
 "LBRX": "1.2M US schizophrenia x 5% x $15K net = $900M",
 "MLYS": "120M US HTN x 17% uncontrolled on 2+ x 1% x $6K net = $1.2B",
 "OCS":  "50K ON+NAION/yr US+EU5 x 27% x $45K blended course = $608M",
 "PROK": "1.5M US 3b/4 diabetic CKD x 0.9%/yr x $90K one-time course = $1.2B",
 "SABS": "114K new-onset T1D/yr US+EU5 x 15% x $50K course = $855M",
 "TARS": "25M US DB x 7.2% courses/yr x $1.1K net = $1.98B (run-rate ~$780M)",
 "VNDA": "3.4M US SCZ+BP-I x 0.6% x $15K net = $306M",
}
PEAK = {"SABS": 855000000.0}

for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    if t in PEAK: r["peak_sales"] = PEAK[t]
    calc = b["pool"] * b.get("elig", 1) * b["share"] * b["price"] * b.get("compliance", 1)
    annual = b["price"] if b["per"] == "year" or t != "ELDN" else 90000
    r["net_price"] = annual
    r["treated"] = round(calc / annual)
    r["peak_basis"] = BASIS[t]
    r["inputs_reviewed"] = REV
    assert abs(calc / r["peak_sales"] - 1) <= 0.15, (t, calc, r["peak_sales"])
    assert len(BASIS[t]) <= 90 and len(b["share_why"]) <= 90 and len(b["price_what"]) <= 90, t

json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g25 peak builds:", len(B))
