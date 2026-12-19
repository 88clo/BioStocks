"""Dec 19 2026, peak arithmetic group pk-g16: ADRX ARMP BDTX CMPX DNTH FHTX IMMX KOD MDGL NRXP PHAR RLAY SRPT URGN XNCR.
Sets r.peak_build (pool x eligible x share x net price [x compliance], each number sourced or marked 'judged') for the lead.
Where the sourced arithmetic differs materially from the stored peak, peak_sales / net_price / peak_basis follow the arithmetic
(ADRX ARMP BDTX DNTH IMMX PHAR RLAY XNCR). NRXP is skipped (generic hospital injectable, no patient pool). Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

PM = "https://pubmed.ncbi.nlm.nih.gov/"
SEER_LUNG = "https://seer.cancer.gov/statfacts/html/lungb.html"
B = {
 "ADRX": {"pool": 9900, "pool_what": "living HAE patients, US+EU5 (~1.5 per 100K x ~660M)", "pool_src": PM + "29728119/",
          "elig": 0.7, "elig_what": "on long-term prophylaxis at peak", "elig_src": "judged: LTP use rising with sc/oral options (Takhzyro, Orladeyo, Andembry)",
          "share": 0.25, "share_why": "q3-6 month siRNA vs Takhzyro/Orladeyo/garadacimab/donidalorsen/navenibart; 6th+ entrant",
          "price": 350000, "per": "year", "price_what": "Takhzyro lists ~$600K+/yr US; net ~$450K US, EU5 ~55% => ~$350K blended",
          "price_src": "judged: comparator Takhzyro (https://www.drugs.com/price-guide/takhzyro)", "region": "US+EU5"},
 "ARMP": {"pool": 119247, "pool_what": "S. aureus bloodstream infections a year, US (CDC 2017)", "pool_src": PM + "30845118/",
          "elig": 0.4, "elig_what": "complicated/persistent SAB (endocarditis, bone/joint, persistent bacteremia)", "elig_src": "judged: ~30-50% of SAB is complicated",
          "share": 0.15, "share_why": "adjunct to antibiotics; hospital DRG budget; needs Ph3 win and phage logistics",
          "price": 20000, "per": "course", "price_what": "hospital acute adjunct; above Zevtera/dalbavancin courses, NTAP-type price",
          "price_src": "judged: comparators Zinplava ~$3.8K/dose, Vowst ~$17.5K/course; $75K was not credible in a DRG",
          "region": "US", "note": "Peak cut from $191M: old $75K/course price had no comparator"},
 "BDTX": {"pool": 460000, "pool_what": "new lung cancer cases a year, US+EU5 (SEER 226,650 US 2025; EU5 ~235K GLOBOCAN)", "pool_src": SEER_LUNG,
          "elig": 0.009, "elig_what": "NSCLC 85% x advanced 65% x EGFRm ~13.5% x non-classical ~12%",
          "elig_src": "judged: uncommon EGFR = 9.1% of EGFRm in a Korean series (" + PM + "35220259/), ~12% incl. compound",
          "share": 0.4, "share_why": "1L NCM label vs afatinib/osimertinib, CNS data; needs the Ph3 vs SoC",
          "price": 180000, "per": "course", "price_what": "~15 mo PFS; osimertinib-class ~$190K/yr US net, EU ~55% => ~$180K blended",
          "price_src": "judged: comparator Tagrisso (https://www.drugs.com/price-guide/tagrisso)", "region": "US+EU5",
          "note": "Old basis implied ~64% share of all NCM patient-years; ~4.1K new 1L NCM pts/yr"},
 "CMPX": {"pool": 40000, "pool_what": "biliary tract cancer new cases a year, US+EU5 (~20K US: GB/EHCC + iCCA; EU5 similar)",
          "pool_src": "https://seer.cancer.gov/statfacts/html/gallb.html",
          "elig": 0.3, "elig_what": "advanced and fit for 2L systemic therapy", "elig_src": "judged: ~65% advanced x ~45% reach 2L",
          "share": 0.3, "share_why": "2L BTC chemo-combo vs FOLFOX/targeted (FGFR2, IDH1, HER2) subsets",
          "price": 75000, "per": "course", "price_what": "~5 mo on drug; bispecific ~$20K/mo US, EU ~55% => ~$75K blended",
          "price_src": "judged: 2L BTC targeted comparators (zanidatamab, ivosidenib) list ~$20K+/month US", "region": "US+EU5"},
 "DNTH": {"pool": 180000, "pool_what": "living gMG + CIDP patients, US+EU5 (MG 37/100K US; CIDP 2.8/100K)", "pool_src": PM + "38040629/",
          "elig": 0.4, "elig_what": "on advanced biologic therapy at peak (FcRn/complement/IVIg-refractory)",
          "elig_src": "judged: only 2% on biologics in 2010-19 (" + PM + "36721910/), FcRn era expanding fast; CIDP " + PM + "30669140/",
          "share": 0.2, "share_why": "sc q2w C1s vs Vyvgart, Rystiggo, Zilbrysq, Ultomiris, Imaavy, riliprubart (CIDP)",
          "price": 250000, "per": "year", "price_what": "Vyvgart ~$400K+/yr list; net ~$300K US, EU ~60% => ~$250K blended",
          "price_src": "judged: comparator Vyvgart (https://www.drugs.com/price-guide/vyvgart)", "region": "US+EU5",
          "note": "gMG + CIDP; MMN valued separately as a program"},
 "FHTX": {"pool": 125000, "pool_what": "new MM + DLBCL cases a year, US+EU5 (US MM 36K, DLBCL ~28K; EU5 similar)",
          "pool_src": "https://seer.cancer.gov/statfacts/html/mulmy.html",
          "elig": 0.35, "elig_what": "relapsed/refractory, later line", "elig_src": "judged: preclinical; most patients relapse",
          "share": 0.1, "share_why": "preclinical oral EP300 degrader; crowded R/R MM (CAR-T, bispecifics) and DLBCL",
          "price": 140000, "per": "year", "price_what": "oral heme agent ~$200K/yr US, EU ~55% => ~$140K blended",
          "price_src": "judged: comparator oral myeloma agents (https://www.drugs.com/price-guide/xpovio)",
          "compliance": 0.8, "region": "US+EU5", "note": "Preclinical: judged arithmetic"},
 "IMMX": {"pool": 7900, "pool_what": "new AL amyloidosis cases a year, US+EU5 (~12 per million x ~660M)", "pool_src": PM + "29748430/",
          "elig": 0.35, "elig_what": "relapsed/refractory and fit for CAR-T", "elig_src": "judged: ~20% die within a year; most relapse after dara-CyBorD",
          "share": 0.35, "share_why": "first CAR-T in AL; cardiac frailty and CAR-T logistics limit uptake",
          "price": 420000, "per": "course", "price_what": "one-time CAR-T; Carvykti/Abecma list ~$465-560K, EU lower => ~$420K blended",
          "price_src": "judged: comparator Carvykti (https://www.drugs.com/price-guide/carvykti)", "region": "US+EU5",
          "note": "One-time therapy: plus a backlog of >12K living US AL patients at launch"},
 "KOD":  {"pool": 3000000, "pool_what": "patients on intravitreal anti-VEGF (wAMD, DME, DR, RVO), US+EU5",
          "pool_src": "judged: US ~1.5M (Part B anti-VEGF users) + EU5 similar; Eylea/Vabysmo ~$15B global sales",
          "share": 0.1, "share_why": "third long-acting entrant (6-month) after Eylea HD and Vabysmo; biosimilar Eylea",
          "price": 10000, "per": "year", "price_what": "~2-3 inj/yr; Eylea HD $2,625/inj x 5-6/yr ~$14K US; EU ~50% => ~$10K",
          "price_src": "judged: comparator Eylea HD (https://www.drugs.com/price-guide/eylea-hd)", "region": "US+EU5"},
 "MDGL": {"pool": 530000, "pool_what": "diagnosed MASH F2-F3 patients, US", "pool_src": "judged: Madrigal estimate of >500K diagnosed F2-F3 (10-K market section, not re-fetched)",
          "share": 0.25, "share_why": "only F2-F3 label at launch; GLP-1s (Wegovy) now also approved in MASH",
          "price": 40000, "per": "year", "price_what": "WAC $47,400/yr at launch; ~15% gross-to-net",
          "price_src": "judged: Rezdiffra launch WAC $47,400 (Madrigal approval PR Mar 14 2024); Q3 2026 sales $431M",
          "compliance": 0.9, "region": "US", "note": "Run-rate ~$1.7B (Q3 2026 $431M) ~ 45K patients; EU upside not in build"},
 "NRXP": {"skip": "Generic hospital ketamine (ANDA): volume x vial price, no patient-level epidemiology; $60M is a judged share of the US ketamine injection market. NRX-100 valued as a program."},
 "PHAR": {"pool": 1400, "pool_what": "living APDS patients, US+EU+JP (~1.5 per million x ~910M; incl. children)",
          "pool_src": "judged: ~1-2 per million; only 351 cases published (" + PM + "40319290/)",
          "share": 0.6, "share_why": "only targeted therapy; diagnosis (genetic testing) is the limit; 211 paid pts Q3 2026",
          "price": 380000, "per": "year", "price_what": "US ~$500K net/pt (Q3 Joenja $23.8M, 136 US paid pts); ex-US lower",
          "price_src": "https://www.rttnews.com/3703279/pharming-q3-revenue-jumps-21-cvid-data-due-in-november.aspx",
          "region": "US+EU+JP", "note": "Joenja run-rate ~$95M/yr; CVID expansion valued separately"},
 "RLAY": {"pool": 95000, "pool_what": "women newly metastatic BC a year, US+EU5 (US ~48K: 155K living / ~3.2 yr; EU5 similar)",
          "pool_src": PM + "28522448/",
          "elig": 0.224, "elig_what": "HR+/HER2- 70% x reach 2L post-CDK4/6 80% x PIK3CA-mut 40%",
          "elig_src": PM + "31091374/",
          "share": 0.35, "share_why": "2L vs capivasertib/alpelisib/elacestrant; mutant-selective, less hyperglycemia",
          "price": 165000, "per": "course", "price_what": "~11 mo on drug; ~$20K/mo US net, EU ~50% => ~$165K blended",
          "price_src": "judged: comparator Truqap (https://www.drugs.com/price-guide/truqap)", "region": "US+EU5",
          "note": "~21K 2L PIK3CA HR+ mBC pts/yr (old basis 45K had no source)"},
 "SRPT": {"pool": 12000, "pool_what": "living DMD patients, US (7.1 per 100K males x ~167M males)", "pool_src": PM + "32503598/",
          "elig": 0.29, "elig_what": "amenable to exon 51/53/45 skipping (~13% + 8% + 8%)", "elig_src": "judged: standard DMD mutation-class shares",
          "share": 0.65, "share_why": "PMOs (Exondys/Vyondys/Amondys) are SoC for amenable boys; Elevidys shrinking",
          "price": 400000, "per": "year", "price_what": "weight-based; Exondys launched ~$300K/yr avg (2016), raised since",
          "price_src": "https://finviz.com/news/418070/sarepta-misses-on-earnings-as-a-manufacturing-charge-crushes-margins-while-pmo-strength-lifts-the-revenue-floor-and-shifts-focus-to-imminent-dm1fshd-data",
          "region": "US", "note": "PMO line (Q3 2026 $240M; Elevidys $84M); company sales $1.25-1.3B 2026, shrinking"},
 "URGN": {"pool": 59000, "pool_what": "recurrent LG-IR-NMIBC patients a year, US", "pool_src": "judged: UroGen's ~59K recurrent LG-IR-NMIBC/yr estimate (company, not re-fetched)",
          "share": 0.17, "share_why": "first non-surgical option vs repeat TURBT; urologist adoption (662 prescribers Q3)",
          "price": 80000, "per": "course", "price_what": "6 weekly instillations; Jelmyto-class pricing net",
          "price_src": "https://finviz.com/news/415340/urogen-reports-680-million-of-zusduri-revenue-and-provides-third-quarter-2026-financial-results-and-highlights",
          "region": "US", "note": "Q3 2026 ZUSDURI $68.0M (+35% q/q) = ~3.4K courses/yr run-rate; company talks of a $1.2B peak"},
 "XNCR": {"pool": 146000, "pool_what": "kidney cancer new cases a year, US+EU5 (SEER ~81K US 2025; EU5 ~65K)",
          "pool_src": "https://seer.cancer.gov/statfacts/html/kidrp.html",
          "elig": 0.12, "elig_what": "RCC 90% x clear-cell 75% x advanced 30% x reach 2L+ 60%", "elig_src": "judged: standard RCC staging/line split",
          "share": 0.25, "share_why": "Ph1 bispecific in 2L+ ccRCC vs belzutifan, cabozantinib, TKI/IO rechallenge",
          "price": 135000, "per": "course", "price_what": "~8 mo on drug; bispecific ~$250K/yr US, EU ~55% => ~$135K blended",
          "price_src": "judged: comparator Welireg (https://www.drugs.com/price-guide/welireg)", "region": "US+EU5",
          "note": "Peak cut from $1.05B (judged, patients implied)"},
}

# Corrected peaks (sourced arithmetic differs materially from the stored peak)
FIX = {
 "ADRX": (600e6, 350000, "HAE ~9.9K US+EU5 x 70% on prophylaxis x 25% share x $350K blended net = $0.6B"),
 "ARMP": (143e6, 20000, "119K US SAB/yr x 40% complicated x 15% share x $20K/course = $143M"),
 "BDTX": (300e6, 180000, "~4.1K new 1L NCM EGFR NSCLC/yr US+EU5 x 40% x ~$180K course (15 mo) = $0.3B"),
 "DNTH": (3.6e9, 250000, "gMG+CIDP 180K US+EU5 x 40% on biologics x 20% share x $250K blended = $3.6B; MMN separate"),
 "IMMX": (410e6, 420000, "AL ~7.9K/yr US+EU5 x 35% R/R CAR-T fit x 35% x $420K one-time = $0.41B"),
 "PHAR": (320e6, 380000, "APDS ~1.4K US+EU+JP x 60% treated x $380K blended net = $0.32B"),
 "RLAY": (1.23e9, 165000, "~21K 2L PIK3CA HR+ mBC/yr US+EU5 x 35% x ~$165K course (11 mo) = $1.2B"),
 "XNCR": (590e6, 135000, "~17.5K 2L+ advanced ccRCC/yr US+EU5 x 25% x ~$135K course = $0.59B"),
}
NOTE = {"ADRX": ("HAE peak $0.8B", "HAE peak $0.6B"), "DNTH": ("Peak $5.1B across", "Peak $4.2B across")}

for t, b in B.items():
    r = R[t]; r["peak_build"] = b; r["inputs_reviewed"] = REV
    if t in FIX:
        pk, npx, basis = FIX[t]; r["peak_sales"] = pk; r["net_price"] = npx; r["peak_basis"] = basis
    if t in NOTE and r.get("val_note"):
        r["val_note"] = r["val_note"].replace(*NOTE[t])
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g16 peak_build set:", len(B))
