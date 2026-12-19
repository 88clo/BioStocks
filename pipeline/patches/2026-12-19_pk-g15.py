"""Dec 19 2026, peak arithmetic group g15: ADMA ARDX BCYC CLYM DNLI FENC IMCR KNSA MBX NRIX PGEN RIGL SPTX UPB XLO.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each number sourced or marked 'judged') for the
lead program, and corrects peak_sales / net_price / peak_basis where the sourced arithmetic differs. Idempotent.
Peak changes: ARDX 1.3->1.15B (IBSRELA at the company's own $1B view + XPHOZAH), BCYC 0.855->0.72B, CLYM 0.63->0.5B,
NRIX 2.2->1.9B, PGEN 1.2->1.0B (list $460K/course), SPTX 3.15->1.5B (chronic-MDD net price + persistence),
XLO 1.36->1.08B (US price on a US+EU5 pool, no duration). RIGL skipped (base business of four products + early R289)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

S = {
 "ADMA_10K": "https://www.sec.gov/Archives/edgar/data/1368514/000114036126006815/ef20059416_10-k.htm",
 "ARDX_10K": "https://www.sec.gov/Archives/edgar/data/1437402/000143740226000013/ardx-20251231.htm",
 "ARDX_Q3": "https://www.sec.gov/Archives/edgar/data/1437402/000143740226000058/ardx-20260930xexhibit992.htm",
 "SEER_BLADDER": "https://seer.cancer.gov/statfacts/html/urinb.html",
 "SEER_LUNG": "https://seer.cancer.gov/statfacts/html/lungb.html",
 "CLYM_10K": "https://www.sec.gov/Archives/edgar/data/1768446/000119312526092546/clym-20251231.htm",
 "DNLI_10K": "https://www.sec.gov/Archives/edgar/data/1714899/000171489926000021/dnli-20251231.htm",
 "DNLI_WAC": "https://www.denalitherapeutics.com/wp-content/uploads/2026/03/CT_HCP-WAC-disclosure_20260325.pdf",
 "FENC_10K": "https://www.sec.gov/Archives/edgar/data/1211583/000110465926036182/fencf-20251231x10k.htm",
 "UM_EPI": "https://pubmed.ncbi.nlm.nih.gov/21704381/",
 "ICER": "https://icer.org/wp-content/uploads/2025/10/ICER_2025_Launch-Price-and-Access-Final-Report_For-Publication.pdf",
 "KNSA_10K": "https://www.sec.gov/Archives/edgar/data/1730430/000110465926019168/knsa-20251231x10k.htm",
 "KNSA_Q3": "https://www.sec.gov/Archives/edgar/data/1730430/000173043026000037/knsa-ex99d1.htm",
 "MBX_10K": "https://www.sec.gov/Archives/edgar/data/1776111/000119312526103121/mbx-20251231.htm",
 "NRIX_10K": "https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm",
 "PGEN_10K": "https://www.sec.gov/Archives/edgar/data/1356090/000135609026000009/pgen-20251231.htm",
 "PGEN_PRICE": "https://medcitynews.com/2025/08/precigen-papzimeos-rare-disease-recurrent-respiratory-papillomatosis-fda-approval-pgen",
 "NIMH_MDD": "https://www.nimh.nih.gov/health/statistics/major-depression",
 "UPB_10K": "https://www.sec.gov/Archives/edgar/data/2022626/000119312526126188/upb-20251231.htm",
}

B = {
 "ADMA": {"pool": 250000, "pool_what": "diagnosed PIDD patients, US (living; 10-K range 150-250K)", "pool_src": S["ADMA_10K"],
          "elig": 0.5, "elig_what": "treated with IVIG regularly (10-K: about half)", "elig_src": S["ADMA_10K"],
          "share": 0.16, "share_why": "ASCENIV+BIVIGAM patient-equivalents; ~8% of a $13B US IG market at peak",
          "price": 60000, "per": "year", "price_what": "~450 g/yr IVIG; blend of ASCENIV (premium) and BIVIGAM net per patient-year",
          "price_src": "judged: PI dosing 0.4-0.6 g/kg q3-4w (~450 g/yr) at ~$100/g IVIG, ASCENIV priced at a premium; US IG sales ~$13B (10-K)",
          "region": "US", "note": "Franchise product sales; BIVIGAM also used outside PI, so the share is patient-equivalents"},
 "ARDX": {"pool": 13000000, "pool_what": "Americans with IBS-C symptoms (living)", "pool_src": S["ARDX_10K"],
          "elig": 0.15, "elig_what": "on an Rx IBS-C drug (~7M Rx/yr written, IQVIA, ≈2M patients)", "elig_src": S["ARDX_Q3"],
          "share": 0.157, "share_why": "IBSRELA ~3x today's ~5% of Rx-treated patients; secretagogue failures, DTC",
          "price": 7000, "per": "year", "compliance": 0.5,
          "price_what": "net ~$580 per 30-day Rx after heavy commercial/Part D rebates; ~6 fills a year",
          "price_src": "judged: 2026 IBSRELA guide $350-370M (Q3 deck) ≈ 100K patient-years at ~$3.5K effective; WAC not fetched",
          "region": "US", "note": "IBSRELA only (~$1.0B, the company's own long-term view); XPHOZAH adds ~$150M outside the build"},
 "BCYC": {"pool": 40000, "pool_what": "1L locally advanced/metastatic UC patients a year, US+EU5", "pool_src": S["SEER_BLADDER"],
          "elig_src": "judged: Nectin-4 expressed in most UC (EV is used without testing)",
          "share": 0.12, "share_why": "late entrant vs entrenched EV+pembrolizumab 1L; less neuropathy/skin toxicity",
          "price": 150000, "per": "course", "price_what": "~8-month course, US+EU5 blended net (EU ~55% of US)",
          "price_src": "judged: comparator Padcev (EV) US list ~$30K per 3-week cycle; ~8 months on drug, ~35% blended discount",
          "region": "US+EU5", "note": "SEER: ~85K US bladder cancers a year; ~18K US + ~22K EU5 reach 1L systemic therapy (judged)"},
 "CLYM": {"pool": 70000, "pool_what": "people living with pMN, US", "pool_src": S["CLYM_10K"],
          "elig": 0.4, "elig_what": "moderate/high-risk pMN needing immunosuppression (~1/3 remit spontaneously)",
          "elig_src": "judged: KDIGO risk-based treatment; incidence ~1.2/100K/yr (https://pubmed.ncbi.nlm.nih.gov/21068142/)",
          "share": 0.15, "share_why": "first approved pMN drug vs cheap off-label rituximab and obinutuzumab",
          "price": 120000, "per": "year", "price_what": "orphan B-cell depleter pricing, ~2 infusions a year; net",
          "price_src": "judged: no approved pMN drug; orphan anti-CD20/CD19 biologics net ~$100-150K/yr",
          "region": "US"},
 "DNLI": {"pool": 2000, "pool_what": "MPS II patients in commercially accessible geographies (living)", "pool_src": S["DNLI_10K"],
          "share": 0.65, "share_why": "only brain-penetrant ERT; switches from Elaprase, mostly neuronopathic",
          "price": 540000, "per": "year", "price_what": "WAC $5,200/150mg vial; ~2-3 vials weekly in a 20-30 kg child; blended ex-US",
          "price_src": S["DNLI_WAC"], "region": "US+EU5+JP",
          "note": "Annual cost judged from the vial WAC and weekly weight-based dosing"},
 "FENC": {"pool": 23015, "pool_what": "US cisplatin-treated localized solid-tumor pts a year (2,157 peds + 20,858 AYA)", "pool_src": S["FENC_10K"],
          "share": 0.35, "share_why": "standard in pediatric (COG); AYA germ-cell/testicular adoption still early",
          "price": 25000, "per": "course", "price_what": "per cisplatin course (dose before each cisplatin day); net, peds lower/AYA higher",
          "price_src": "judged: FY25 PEDMARK sales $44.6M (10-K) and Q3 2026 run-rate ~$78M imply ~$20-30K per course",
          "region": "US"},
 "IMCR": {"pool": 1800, "pool_what": "new metastatic uveal melanoma pts a year, US+EU5 (~5/M incidence, ~50% metastasize)", "pool_src": S["UM_EPI"],
          "elig": 0.45, "elig_what": "HLA-A*02:01-positive (label)", "elig_src": "judged: HLA-A*02:01 in ~45% of white patients",
          "share": 0.85, "share_why": "only approved mUM therapy with an OS benefit",
          "price": 1000000, "per": "year", "compliance": 0.7,
          "price_what": "US list $1.29M/yr (net ≈ ASP); EU ~60% of US; ~8 months on drug",
          "price_src": S["ICER"], "region": "US+EU5", "note": "Rest-of-world sales outside the build"},
 "KNSA": {"pool": 40000, "pool_what": "US recurrent pericarditis pts seeking treatment (prevalent)", "pool_src": S["KNSA_10K"],
          "elig": 0.35, "elig_what": "~14K with multiple recurrences / inadequate response (10-K)", "elig_src": S["KNSA_10K"],
          "share": 0.37, "share_why": "23% on drug at Q3 2026 and still rising; KPL-387 is the successor",
          "price": 350000, "per": "year", "price_what": "Q3 net $286M x4 / (23% x 14K) ≈ $355K per patient-year",
          "price_src": S["KNSA_Q3"], "region": "US",
          "note": "Product sales (Kiniksa books them; 50/50 profit split with Regeneron applied elsewhere)"},
 "MBX": {"pool": 250000, "pool_what": "people with chronic hypoparathyroidism, US+Europe (living)", "pool_src": S["MBX_10K"],
         "elig": 0.5, "elig_what": "inadequately controlled on calcium/active vitamin D, PTH candidates",
         "elig_src": "judged: roughly half of chronic HP is poorly controlled on conventional therapy",
         "share": 0.08, "share_why": "weekly dosing vs daily Yorvipath; eneboparatide and oral encaleret also coming",
         "price": 160000, "per": "year", "price_what": "Yorvipath US net ~$243K/yr; EU ~55% of US; third-entrant discount",
         "price_src": S["ICER"], "region": "US+EU5"},
 "NRIX": {"pool": 55000, "pool_what": "r/r CLL pts treated a year, US ~25K + EU5 ~30K (US ~20K new CLL a year)", "pool_src": S["NRIX_10K"],
          "elig": 0.7, "elig_what": "previously treated with a covalent BTK inhibitor",
          "elig_src": "judged: covalent BTKi is the dominant 1L/2L CLL therapy",
          "share": 0.35, "share_why": "oral degrader active past BTK mutations vs pirtobrutinib and venetoclax",
          "price": 140000, "per": "year", "price_what": "Jaypirca US net ~$190K/yr; EU ~55% of US; blended",
          "price_src": S["ICER"], "region": "US+EU5",
          "note": "Product sales (Roche shares US 50/50, pays royalties ex-US); other B-cell lymphomas are upside outside the build"},
 "PGEN": {"pool": 27000, "pool_what": "US adults living with RRP (treatment backlog)", "pool_src": S["PGEN_10K"],
          "elig": 0.6, "elig_what": "adults needing repeated debulking surgery",
          "elig_src": "judged: label requires active disease; ~60% of adults have recurrent surgery",
          "share": 0.15, "share_why": "peak-year uptake of the eligible backlog; no competitor; redosing optional",
          "price": 410000, "per": "course", "price_what": "list $115K/vial, $460K for the 4-dose course; ~11% net discount",
          "price_src": S["PGEN_PRICE"], "region": "US",
          "note": "One-time course: the peak is backlog-driven and then falls toward incident cases"},
 "RIGL": {"skip": "base business of four approved products (TAVALISSE, REZLIDHIA, GAVRETO, VEPPANU; ~$290M) plus Ph1b R289 upside; no single product line dominates"},
 "SPTX": {"pool": 21000000, "pool_what": "US adults with a major depressive episode in the past year", "pool_src": S["NIMH_MDD"],
          "elig": 0.6, "elig_what": "received treatment (NIMH ~61%)", "elig_src": S["NIMH_MDD"],
          "share": 0.03, "share_why": "novel oral GABA-A mechanism, adjunct/2L after SSRIs; primary-care psych",
          "price": 8000, "per": "year", "compliance": 0.5,
          "price_what": "branded chronic MDD oral (Auvelity-like ~$13K WAC/yr) ~40% net discount; ~6 months on drug",
          "price_src": "judged: comparator Zurzuvae lists $15,900 per 14-day course (" + S["ICER"] + "); chronic oral MDD brands list ~$13K/yr",
          "region": "US"},
 "UPB": {"pool": 25000000, "pool_what": "Americans living with asthma", "pool_src": S["UPB_10K"],
         "elig": 0.075, "elig_what": "severe asthma (10-K: 5-10%)", "elig_src": S["UPB_10K"],
         "share": 0.016, "share_why": "later TSLP-receptor entrant vs Tezspire/Dupixent; q12-24w dosing",
         "price": 40000, "per": "year", "price_what": "Tezspire-class biologic, ~$50K list, ~20% net discount",
         "price_src": "judged: comparator Tezspire (tezepelumab) US list ~$4K per monthly dose (~$50K/yr)",
         "region": "US", "note": "~30K patients; ex-US and CRSwNP/COPD upside outside the build"},
 "XLO": {"pool": 390000, "pool_what": "new NSCLC cases a year, US ~193K (85% of SEER lung) + EU5 ~197K", "pool_src": S["SEER_LUNG"],
         "elig": 0.55, "elig_what": "advanced/metastatic, PD-(L)1-eligible", "elig_src": "judged: ~55% present advanced or relapse",
         "share": 0.06, "share_why": "if it works: niche among many PD-1 combos and bispecifics",
         "price": 120000, "per": "year", "compliance": 0.7,
         "price_what": "US ~$170K net (PD-1 class), EU ~55% of US; blended; ~8 months on drug",
         "price_src": "judged: comparator Keytruda US list ~$190K/yr; EU5 net ~55% of US",
         "region": "US+EU5", "note": "Earlier $1.36B used a US price on a US+EU5 pool with no treatment duration"},
}

FIX = {  # ticker: (peak_sales, net_price, peak_basis)
 "ARDX": (1.15e9, 7000, "IBSRELA ~$1.0B (company's LT view; ~15% of Rx-treated IBS-C) + XPHOZAH ~$150M = $1.15B"),
 "BCYC": (7.2e8, 150000, "40K 1L la/mUC/yr US+EU5 x 12% share x $150K blended course = $0.72B"),
 "CLYM": (5.0e8, 120000, "70K US pMN x 40% high-risk x 15% share x $120K net = $0.5B"),
 "NRIX": (1.9e9, 140000, "55K r/r CLL/yr US+EU5 x 70% post-BTKi x 35% x $140K blended = $1.9B"),
 "PGEN": (1.0e9, 410000, "27K US adult RRP x 60% eligible x 15%/yr peak uptake x $410K course = $1.0B"),
 "SPTX": (1.5e9, 8000, "21M US MDE x 60% treated x 3% share x $8K net x 50% persistence = $1.5B"),
 "XLO": (1.08e9, 120000, "390K NSCLC/yr US+EU5 x 55% advanced x 6% x $120K blended x 0.7 yr = $1.08B"),
 "IMCR": (None, 1000000, "1.8K mUM/yr US+EU5 x 45% HLA-A*02:01 x 85% x $1.0M/yr x 0.7 yr = $0.48B; run-rate ~$430M"),
}

for t, b in B.items():
    r = R[t]; r["peak_build"] = b; r["inputs_reviewed"] = REV
    if t in FIX:
        pk, npx, basis = FIX[t]
        if pk: r["peak_sales"] = pk
        r["net_price"] = npx; r["peak_basis"] = basis
    if "pool" in b:
        pts = round(b["pool"] * (b.get("elig") or 1) * b["share"])
        if "peak_pts" in r or t in FIX: r["peak_pts"] = pts

json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g15 peak builds:", len(B))
