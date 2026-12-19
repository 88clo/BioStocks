"""Dec 19 2026, peak arithmetic group pk-g17: AGEN ARQT BEAM CNXU DRTS FTH IMNM KROS MDWD NTHI PHAT RLMD SRRK UTHR YARW.
Sets r.peak_build (pool x elig x share x net price [x compliance], each number sourced or marked 'judged'), and where our
sourced arithmetic differs materially from the stored peak, rewrites peak_sales / net_price / peak_basis / peak_pts to match it.
Epidemiology from PubMed (peer-reviewed) and SEC filings; prices from manufacturer price disclosures, drugs.com, ICER. Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"
PM = "https://pubmed.ncbi.nlm.nih.gov/{}/".format
ACS25 = PM(39817679)  # Siegel, Cancer statistics 2025 (CA Cancer J Clin): colon 107,320; uterine corpus 69,120 new US cases
VLU = PM(24625244)    # Rice 2014: VLU annual incidence 2.2% Medicare, 0.5% privately insured

B = {
 "AGEN": {"pool": 107320, "pool_what": "new US colon cancer cases a year (incidence; ACS 2025)", "pool_src": ACS25,
          "elig": 0.35, "elig_what": "stage II/III (~55%) x MSS (~85%) x fit for neoadjuvant (~75%) = ~38K, as company cites",
          "elig_src": "https://www.sec.gov/Archives/edgar/data/1098972/000119312526301414/",
          "share": 0.33, "share_why": "first neoadjuvant IO for MSS colon if ROBBIN wins; surgery-alone SOC, no rival",
          "price": 120000, "per": "course", "price_what": "short neoadjuvant BOT+BAL course; net below 1-yr adjuvant Keytruda (~$190K list)",
          "price_src": "judged: curative-intent short course; company's >$7B/38K implies ~$184K gross, we take ~$120K net",
          "region": "US", "note": "ex-US not counted"},
 "ARQT": {"pool": 24050000, "pool_what": "US adults with psoriasis (7.55M) or atopic dermatitis (16.5M), living",
          "pool_src": PM(34190957) + " ; " + PM(30389491),
          "elig": 0.5, "elig_what": "under Rx topical care (judged); SebD and pediatric AD are upside",
          "elig_src": "judged: roughly half of prevalent PsO/AD patients seek Rx topical treatment",
          "share": 0.06, "share_why": "steroid-free once-daily topical; vs generic steroids, Vtama, ruxolitinib cream",
          "price": 1500, "per": "year", "price_what": "~3-4 fills/yr; WAC ~$900/tube less ~55-60% gross-to-net",
          "price_src": "judged: FY26 ZORYVE guide $535-545M (https://www.sec.gov/Archives/edgar/data/1787306/000178730626000056/pressreleaseex991q32026.htm)",
          "region": "US", "note": "approved; FY26 run-rate ~$540M, +45% y/y"},
 "BEAM": {"pool": 87000, "pool_what": "PI*ZZ AATD with COPD, Americas (37% of ~235K worldwide), living", "pool_src": PM(37045725),
          "elig": 0.25, "elig_what": "diagnosed and fit for one-time edit by peak (~10% diagnosed today)",
          "elig_src": "judged: diagnosis rate rising with genetic testing; liver/lung disease eligible",
          "share": 0.08, "share_why": "one-time: ~8% of eligible backlog edited per year at peak vs lifelong augmentation",
          "price": 1500000, "per": "course", "price_what": "one-time edit; below Casgevy ~$2.2M WAC; augmentation ~$100K+/yr",
          "price_src": "judged: comparator Casgevy gene therapy pricing (https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease)",
          "region": "US", "note": "one-time therapy: backlog-driven; Europe (50% of PI*ZZ) excluded"},
 "CNXU": {"pool": 1700000, "pool_what": "new US venous leg ulcers a year (2.2% Medicare, 0.5% private; judged extrapolation)", "pool_src": VLU,
          "share": 0.03, "share_why": "one of many collagen/ECM wound matrices; 510(k) device",
          "price": 2000, "per": "course", "price_what": "per wound course; in line with collagen matrix products",
          "price_src": "judged: collagen/ECM skin substitutes reimburse ~$1-3K per wound course",
          "region": "US", "note": "VLU used as proxy for chronic wounds; aesthetics not counted"},
 "DRTS": {"pool": 1660000, "pool_what": "US persons treated for cSCC a year (half of 3.3M NMSC patients; BCC:SCC 1:1)", "pool_src": PM(25928283),
          "elig": 0.02, "elig_what": "recurrent / not ideal for surgery, radiation candidates (~33K)",
          "elig_src": "judged: ~2-5% of cSCC recur locally; DRTS cites recurrent cSCC unmet need",
          "share": 0.25, "share_why": "single-session implant vs re-excision, EBRT, cemiplimab",
          "price": 40000, "per": "course", "price_what": "device + procedure; near brachytherapy course reimbursement",
          "price_src": "judged: brachytherapy/EBRT courses reimburse ~$20-50K",
          "region": "US", "note": "EU not counted"},
 "FTH":  {"pool": 114000, "pool_what": "uterine cancer cases a year, US (69K, ACS 2025) + EU5 (~45K judged)", "pool_src": ACS25,
          "elig": 0.13, "elig_what": "advanced/recurrent reaching 2L (~20%) x PI3K/AKT/mTOR-altered (~65%)",
          "elig_src": "judged: ~13K US deaths/yr; PAM alterations common in endometrioid EC",
          "share": 0.3, "share_why": "2L after chemo-IO; vs lenvatinib+pembro, single-agent chemo",
          "price": 82000, "per": "course", "price_what": "US ~$100K (~8 mo on drug) blended with EU5 at ~55% of US",
          "price_src": "judged: oral targeted oncology ~$12-15K/month list in US",
          "region": "US+EU5"},
 "IMNM": {"pool": 27000, "pool_what": "US living with desmoid tumors (5.36/M/yr incidence x ~15-yr duration, judged)", "pool_src": PM(26045393),
          "elig": 0.35, "elig_what": "progressing/symptomatic needing systemic therapy",
          "elig_src": "judged: active surveillance first-line for most; systemic for progression",
          "share": 0.25, "share_why": "2nd gamma-secretase inhibitor after Ogsiveo; ~45% class share",
          "price": 300000, "per": "year", "price_what": "Ogsiveo WAC $7,747 per 14-tab week (~$404K/yr) less ~25%",
          "price_src": "judged: comparator Ogsiveo WAC (https://springworkstx.com/wp-content/uploads/2024/06/CT-Price-Disclosure-Form-2024-v2.pdf)",
          "compliance": 0.85, "region": "US"},
 "KROS": {"pool": 12000, "pool_what": "US living with DMD (7.1 per 100K males)", "pool_src": PM(32503598),
          "elig": 0.6, "elig_what": "age-eligible on steroids, ambulatory + early non-ambulatory",
          "elig_src": "judged: label likely ages ~4+ on background corticosteroids",
          "share": 0.2, "share_why": "add-on muscle/bone agent; vs givinostat, vamorolone, gene therapy",
          "price": 300000, "per": "year", "price_what": "chronic orphan add-on; ~$350K list less ~15%",
          "price_src": "judged: chronic DMD add-ons (givinostat) priced in orphan range",
          "compliance": 0.9, "region": "US"},
 "MDWD": {"pool": 1700000, "pool_what": "new US venous leg ulcers a year (2.2% Medicare, 0.5% private; judged extrapolation)", "pool_src": VLU,
          "elig": 0.6, "elig_what": "with non-viable tissue needing debridement",
          "elig_src": "judged: most VLUs need debridement at some point",
          "share": 0.1, "share_why": "vs Santyl (collagenase) and sharp debridement in clinic",
          "price": 3000, "per": "course", "price_what": "~2-wk enzymatic course; premium to Santyl (~$1-2K/course)",
          "price_src": "judged: Santyl collagenase ~$300-700 per tube, several tubes per course",
          "region": "US", "note": "old $12K/course had no comparator; DFU and EU are upside"},
 "NTHI": {"pool": 45000, "pool_what": "malignant brain tumors a year, US (~23K; CBTRUS 6.89/100K) + EU5 (~22K judged)", "pool_src": PM(39371035),
          "elig": 0.1, "elig_what": "recurrent IDH1-mutant grade 3-4 glioma",
          "elig_src": "judged: IDH-mutant ~10% of malignant gliomas, most recur",
          "share": 0.3, "share_why": "salvage setting; vs vorasidenib (earlier line), lomustine, trials",
          "price": 50000, "per": "course", "price_what": "US ~$60K per 6-9 mo course blended with EU5 at ~55%",
          "price_src": "judged: reformulated natural compound; priced well below vorasidenib",
          "region": "US+EU5"},
 "PHAT": {"pool": 80000000, "pool_what": "US adults with GERD symptoms in the past week (30.9%), living", "pool_src": PM(31866243),
          "elig": 0.104, "elig_what": "on therapy (35%) x PPI (55%) x persistent symptoms on PPI (54%)",
          "elig_src": PM(31866243),
          "share": 0.12, "share_why": "P-CAB for PPI-refractory/severe EE; payer step-through generic PPIs",
          "price": 1500, "per": "year", "price_what": "list ~$695/30 tabs; ~55% gross-to-net, ~5 months a year on drug",
          "price_src": "https://drugs.com/price-guide/voquezna",
          "region": "US", "note": "approved; Q rev ~$85M"},
 "RLMD": {"pool": 600000, "pool_what": "US living with NMIBC (company: ~600K prevalent, ~62K new/yr)",
          "pool_src": "https://www.sec.gov/Archives/edgar/data/1553643/000101376225002786/",
          "elig": 0.12, "elig_what": "IR recurrent or BCG-unresponsive HR needing intravesical therapy a year",
          "elig_src": "judged: ~70K US patients/yr need non-BCG intravesical therapy",
          "share": 0.15, "share_why": "behind Inlexzo, cretostimogene, Zusduri; generic gem/doce instillations",
          "price": 30000, "per": "year", "price_what": "branded depot of generic gem/doce; below Anktiva/Inlexzo",
          "price_src": "judged: must undercut branded NMIBC agents; generic gem/doce costs little",
          "region": "US", "note": "old 19K pts x $35K overstated share against approved rivals"},
 "SRRK": {"pool": 18500, "pool_what": "living with SMA, US (9.4K) + EU5 (~9K judged per capita)", "pool_src": PM(29183396),
          "elig": 0.7, "elig_what": "age >=2 on Spinraza or Evrysdi (label)",
          "elig_src": "https://pharmaphorum.com/news/scholar-rock-gets-first-drug-approval-fda-okays-isembyld",
          "share": 0.33, "share_why": "first muscle-directed add-on; modest HFMSE gain, IV q4w",
          "price": 330000, "per": "year", "price_what": "US ~$425K net (~$0.5M list) blended with EU5 at ~55%; ICER placeholder $350K",
          "price_src": "https://icer.org/wp-content/uploads/2025/09/ICER_SMA_RAAG_September-2025.pdf",
          "compliance": 0.9, "region": "US+EU5", "note": "approved Sep 2026; consensus ~$1.3B by 2031"},
 "UTHR": {"pool": 300000, "pool_what": "US 65+ with IPF (claims prevalence 494.5/100K in 2011), living", "pool_src": PM(24875841),
          "elig": 0.5, "elig_what": "confirmed IPF (restrictive coding) under specialist care",
          "elig_src": "judged: broad claims definition roughly halves on restrictive algorithm",
          "share": 0.25, "share_why": "add-on to antifibrotics after TETON wins; 4x daily inhaler, cough",
          "price": 120000, "per": "year", "price_what": "Tyvaso DPI net per patient-year, as in PAH/PH-ILD",
          "price_src": "judged: our Tyvaso net/patient-yr; revenue in UTHR 10-Q (https://www.sec.gov/Archives/edgar/data/1082554/000108255426000035/uthr-20260930.htm)",
          "compliance": 0.8, "region": "US", "note": "IPF expansion only; PAH/PH-ILD base business separate"},
 "YARW": {"pool": 4200000, "pool_what": "US with Graves' disease (2% of women, 0.5% of men), living", "pool_src": PM(37847271),
          "elig": 0.06, "elig_what": "active hyperthyroid on ATDs (~20%) x uncontrolled (25-30%)",
          "elig_src": "https://www.sec.gov/Archives/edgar/data/1635088/000114036124040507/",
          "share": 0.1, "share_why": "first-in-class TSHR antibody; vs FcRn (IMVT-1402), RAI and surgery",
          "price": 45000, "per": "year", "price_what": "immunology biologic ~$60K list less ~25%",
          "price_src": "judged: chronic immunology biologics list ~$50-80K/yr",
          "compliance": 0.85, "region": "US"},
}

FIX = {  # tickers whose sourced arithmetic differs >15% from the stored peak: (net_price, peak_basis)
 "AGEN": (120000, "107K US colon/yr x 35% stage II/III MSS x 33% x $120K/course = $1.5B"),
 "FTH":  (82000, "114K uterine/yr US+EU5 x 13% 2L PAM-altered x 30% x $82K blended = $0.37B"),
 "MDWD": (3000, "1.7M US VLU/yr x 60% need debridement x 10% x $3K/course = $0.31B"),
 "NTHI": (50000, "45K malignant brain/yr US+EU5 x 10% rec IDH1-mut x 30% x $50K = $68M"),
 "RLMD": (30000, "600K US NMIBC x 12% need intravesical/yr x 15% x $30K = $0.32B"),
 "SRRK": (330000, "18.5K SMA US+EU5 x 70% on SMN tx x 33% x $330K blended x 90% = $1.27B"),
 "UTHR": (120000, "300K US 65+ IPF x 50% confirmed x 25% x $120K x 80% = $3.6B"),
 "YARW": (45000, "4.2M US Graves' x 6% uncontrolled on ATDs x 10% x $45K x 85% = $0.96B"),
}

for t, b in B.items():
    r = R[t]
    calc = b["pool"] * b.get("elig", 1) * b["share"] * b["price"] * b.get("compliance", 1)
    r["peak_build"] = b
    if t in FIX:
        r["peak_sales"] = float(round(calc, -6))
        r["net_price"], r["peak_basis"] = FIX[t]
        if "peak_pts" in r: r["peak_pts"] = int(round(b["pool"] * b.get("elig", 1) * b["share"] * b.get("compliance", 1), -2))
    r["inputs_reviewed"] = REV

json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g17 peak_build set:", len(B), "| peaks rewritten:", sorted(FIX))
