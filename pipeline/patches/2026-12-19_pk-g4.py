"""Dec 19 2026, peak arithmetic group pk-g4: ABSI AMRN AVBP CBIO CTNM EOLS HELP IRD LNTH MSLE OMER PYPD SIGA TNGX VSTM.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each number sourced or marked 'judged:') for the lead,
and corrects peak_sales / net_price / peak_basis / treated where the sourced arithmetic differs materially from the old peak.
LNTH is skipped (multi-product base business; the $2.0B peak is a franchise figure, not one lead). Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

SEER_LUNG = "https://seer.cancer.gov/statfacts/html/lungb.html"
SEER_PANC = "https://seer.cancer.gov/statfacts/html/pancreas.html"
SEER_CRC = "https://seer.cancer.gov/statfacts/html/colorect.html"
MTAP = "https://doi.org/10.1016/j.esmoop.2025.104535"           # Ikushima 2025: MTAP-del 18.4% pancreatic, 14.3% lung
KEYTRUDA = "judged: comparator Keytruda list ~$11.9K per 3-wk dose (~$200K/yr), ~15% net discount"

B = {}
# ---------------- ABSI: ABS-201 androgenetic alopecia (cash-pay)
B["ABSI"] = dict(pool=80e6, pool_what="US adults with androgenetic alopecia (50M men + 30M women), living",
    pool_src="https://medlineplus.gov/genetics/condition/androgenetic-alopecia/",
    elig=0.10, elig_what="actively seeking Rx treatment (vs cosmetic/OTC only)", elig_src="judged: most AGA is untreated or OTC minoxidil; ~1 in 10 pursue prescription care",
    share=0.01875, share_why="cash-pay injectable vs cheap oral minoxidil/finasteride; ~150K patients", price=8000, per="year",
    price_what="cash-pay ~$8K/yr (2-3 injections); well below JAK/biologic list prices", price_src="judged: no AGA biologic exists; cash-pay aesthetic ceiling (Rx hair-loss programs, toxin/filler spend)",
    region="US", note="~150K US patients x $8K = $1.2B; EU cash-pay upside not modeled; endometriosis is a separate program")
# ---------------- AMRN: VASCEPA/VAZKEPA (genericized, declining)
B["AMRN"] = dict(pool=4.6e6, pool_what="US adults eligible for icosapent ethyl under the FDA label (NHANES), living",
    pool_src="https://doi.org/10.1016/j.amjcard.2020.08.015",
    share=0.021, share_why="branded share after US generics + low IPE uptake; ~97K pt-yr equivalent", price=1675, per="year",
    price_what="$4.59/day IPE treatment cost used in the US population model; branded net now near this", price_src="https://doi.org/10.1016/j.ajpc.2022.100345",
    region="US", note="product sales; ex-US VAZKEPA and partner supply (~small) folded into the US-equivalent share; peak = today's ~$160M run-rate")
# ---------------- AVBP: firmonertinib 1L EGFR PACC NSCLC
B["AVBP"] = dict(pool=25000, pool_what="US advanced EGFR-mutant NSCLC a year (~15% of NSCLC; SEER lung ~227K)", pool_src=SEER_LUNG,
    elig=0.14, elig_what="PACC (P-loop/aC-helix compressing) EGFR mutations, ~12-14% of EGFR+", elig_src="https://doi.org/10.1038/s41586-021-03732-x",
    share=0.5, share_why="first PACC-specific 1L label vs afatinib/osimertinib off-label", price=200000, per="year",
    price_what="Tagrisso list ~$21K/month (~$255K/yr), ~20% net discount", price_src="judged: comparator Tagrisso (osimertinib) list ~$21K per 30 tablets",
    compliance=1.0, region="US", note="~1 yr on drug per patient; ex-US (EU/JP, Allist keeps China) ~$50M on top gives the $400M peak")
# ---------------- CBIO: CR-001 PD-1xVEGF bispecific
B["CBIO"] = dict(pool=193000, pool_what="US NSCLC new cases a year (85% of ~227K lung, SEER)", pool_src=SEER_LUNG,
    elig=0.5, elig_what="advanced/metastatic, no actionable driver: 1L PD-(L)1 candidates", elig_src="judged: ~55% stage IV at diagnosis plus recurrences, less ~25% driver-positive",
    share=0.045, share_why="late PD-1xVEGF entrant (Summit/Akeso, BMS/BioNTech, Merck, Pfizer ahead)", price=170000, per="year",
    price_what="Keytruda-class pricing ~$200K/yr list, ~15% net", price_src=KEYTRUDA,
    compliance=0.85, region="US", note="GI/gyn tumors (ASCEND) are upside not in this lead build")
# ---------------- CTNM: PIPE-791 IPF
B["CTNM"] = dict(pool=300000, pool_what="US IPF patients 65+ (494.5/100K Medicare prevalence x ~61M), living",
    pool_src="https://doi.org/10.1016/S2213-2600(14)70101-8",
    elig=0.3, elig_what="diagnosed and on antifibrotic therapy (US uptake ~25-35%)", elig_src="judged: US claims show a minority of IPF patients on nintedanib/pirfenidone",
    share=0.2, share_why="4th/5th mechanism (nintedanib, generic pirfenidone, nerandomilast, admilparant); add-on use", price=100000, per="year",
    price_what="Ofev list ~$13K/month (~$155K/yr), ~35% net", price_src="judged: comparator Ofev (nintedanib) WAC ~$13K per 60 capsules",
    compliance=0.75, region="US", note="EU5 upside not modeled; claims-based prevalence is broad (narrow definitions ~half)")
# ---------------- EOLS: Jeuveau + Evolysse franchise
B["EOLS"] = dict(pool=14.8e6, pool_what="US aesthetic injectable procedures a year (9.5M neuromodulator + 5.3M HA filler, ASPS 2023)",
    pool_src="https://www.plasticsurgery.org/news/plastic-surgery-statistics",
    share=0.105, share_why="Jeuveau ~13% of US toxin; Evolysse fillers still small", price=305, per="course",
    price_what="blended net product revenue per procedure: toxin ~$250 (~50U), HA syringe ~$400", price_src="judged: Evolus FY26 guide $330-337M / ~1.1M procedures ~$300 per procedure",
    region="US", note="product revenue per procedure, not patient price; EU/intl (Estyme, Evolus EU) small; = company 2028 outlook $450-500M")
# ---------------- HELP: HLP003 (CYB003) adjunctive MDD
B["HELP"] = dict(pool=21e6, pool_what="US adults with a major depressive episode in the past year (NIMH, 2021), living",
    pool_src="https://www.nimh.nih.gov/health/statistics/major-depression",
    elig=0.3, elig_what="inadequate response to >=1 antidepressant (adjunctive candidates)", elig_src="judged: STAR*D, ~half not remitted on the first SSRI; ~1/3 of MDE patients treated and inadequate responders",
    share=0.016, share_why="supervised-session capacity limits volume (~100K courses/yr, Spravato-like)", price=10000, per="year",
    price_what="~$10K drug per year (two-dose course + retreatment); Spravato ~$600-900/session", price_src="judged: comparator Spravato (esketamine) list ~$600-900 per session; psilocybin-class drug ~$10K per course",
    region="US", note="~100K courses/yr x $10K = $1.0B")
# ---------------- IRD: OPGx-LCA5 one-time gene therapy
B["IRD"] = dict(pool=420, pool_what="living LCA5 patients, US ~170 (company 10-K) + EU ~250 (judged); one-time backlog",
    pool_src="https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=1228627&type=10-K",
    elig=0.8, elig_what="retained photoreceptors suitable for subretinal AAV", elig_src="judged: LCA5 keeps outer-retina structure in most; some too advanced",
    share=0.18, share_why="backlog treated over ~5-6 yrs at peak (~60 a year); incidence only ~5 US births/yr", price=650000, per="course",
    price_what="Luxturna $425K/eye ($850K) US; EU at ~55-60%; blended ~$650K", price_src="judged: comparator Luxturna $425K per eye (Spark pricing, Jan 2018)",
    region="US+EU", note="peak-year sales during backlog; steady-state incidence-driven sales are a few $M; a PRV is not valued")
# ---------------- LNTH: skipped
B["LNTH"] = {"skip": "multi-product base business (PYLARIFY ~2/3 of sales, DEFINITY, Neuraceq, PNT2002); the $2.0B peak is a franchise figure, not one lead"}
# ---------------- MSLE: forazapadin DMD
B["MSLE"] = dict(pool=23000, pool_what="living DMD patients US+EU5 (7.1 per 100K males x ~325M males)",
    pool_src="https://doi.org/10.1186/s13023-020-01430-8",
    elig=0.85, elig_what="ages ~4+ ambulatory and non-ambulatory, mutation-agnostic", elig_src="judged: oral add-on, no exon restriction; excludes infants/end-stage",
    share=0.25, share_why="oral add-on to steroids, vs givinostat/vamorolone and gene therapy", price=230000, per="year",
    price_what="US ~$300K/yr (DMD orals), EU at ~55%; blended ~$230K", price_src="judged: comparator oral DMD add-ons (Duvyzat givinostat, Agamree vamorolone) weight-based ~$200-400K/yr US",
    region="US+EU5", note="was $1.5B on ~5K treated x $300K (US price on a US+EU pool); blended price gives ~$1.1B")
# ---------------- OMER: narsoplimab (YARTEMLEA) TA-TMA
B["OMER"] = dict(pool=9500, pool_what="US allogeneic HCT a year (CIBMTR)", pool_src="https://cibmtr.org/CIBMTR/Resources/Summary-Slides-HCT-Trends",
    elig=0.18, elig_what="develop TA-TMA (adults ~8% adjudicated, children ~20-40% screened)", elig_src="https://doi.org/10.1016/j.bbmt.2018.10.015",
    share=0.6, share_why="only approved TA-TMA drug; eculizumab off-label is the alternative", price=330000, per="course",
    price_what="~$36K/vial x median 8-10 vials (+twice-weekly shift) ~$360K list, ~8% net", price_src="https://www.fool.com/earnings/call-transcripts/2026/06/01/omeros-omer-q4-2025-earnings-transcript/",
    region="US", note="EU MAA refused; Q3 2026 sales $35.9M already ~$144M annualized")
# ---------------- PYPD: D-PLEX100 (Kynatrix), Azurity sells
B["PYPD"] = dict(pool=127000, pool_what="US elective colectomies a year (NIS 2009-12: 509K over 4 yrs; product sales)",
    pool_src="https://doi.org/10.1097/DCR.0000000000000580",
    elig=0.45, elig_what="open/large-incision (>20 cm) cases per label (52% open in 2009-12, lower now)", elig_src="https://doi.org/10.1097/DCR.0000000000000580",
    share=0.4, share_why="hospital add-on implant; formulary/DRG resistance", price=2000, per="course",
    price_what="one implant per surgery ~$2K net (an SSI costs ~$20K+)", price_src="judged: no comparator; hospital DRG-absorbable add-on price",
    region="US", note="product sales by Azurity (PolyPid gets supply + royalties); old $120M assumed ~60K implants, larger than the narrowed label pool")
# ---------------- SIGA: TPOXX stockpile
B["SIGA"] = dict(pool=1.7e6, pool_what="US SNS smallpox antiviral stockpile target, courses (BARDA 19C contract)",
    pool_src="https://sec.gov/Archives/edgar/data/1010086/000114036118038195/0001140361-18-038195.txt",
    share=0.25, share_why="~one 363K-course BARDA option a year at peak + IV, DoD and ~60K intl courses", price=350, per="course",
    price_what="US oral option $112.55M/363,070 courses = $310; IV + intl (~$930) lift it", price_src="https://sec.gov/Archives/edgar/data/1010086/000114036118038195/0001140361-18-038195.txt",
    region="US+allies", note="procurement, not patients; 19C options total ~1.45M oral courses over up to 10 yrs, so $150M/yr is an at-peak cadence")
# ---------------- TNGX: vopimetostat MTAP-del PDAC + lung
B["TNGX"] = dict(pool=520000, pool_what="new PDAC (67K) + NSCLC (193K) cases a year, US (SEER) and EU5 (~equal)", pool_src=SEER_PANC,
    elig=0.10, elig_what="advanced and MTAP-deleted (PDAC 18%, lung 14%)", elig_src=MTAP,
    share=0.35, share_why="leads MTA-PRMT5 class in PDAC; AMG 193, BMS-986504, IDE397 compete", price=155000, per="year",
    price_what="US ~$200K/yr (targeted onc), EU5 at ~55%; blended", price_src="judged: comparator Krazati/Lumakras list ~$20K/month (~$240K/yr), ~15% net",
    compliance=0.65, region="US+EU5", note="was $2.5B on 12.5K US pt-yrs; MTAP-del advanced pool x class share x ~8 months on drug gives ~$1.85B")
# ---------------- VSTM: VS-7375 KRAS G12D
B["VSTM"] = dict(pool=830000, pool_what="new PDAC (67K) + NSCLC (193K) + CRC (154K) cases a year, US (SEER) and EU5 (~equal)", pool_src=SEER_PANC,
    elig=0.081, elig_what="advanced and KRAS G12D (PDAC ~37%, CRC ~12%, NSCLC ~4%)", elig_src="judged: published KRAS allele frequencies (e.g. doi 10.1002/mco2.71050), x advanced share",
    share=0.25, share_why="behind daraxonrasib (pan-RAS, approved) and zoldonrasib (G12D)", price=170000, per="year",
    price_what="US ~$220K/yr, EU5 at ~55%; blended", price_src="judged: comparator Krazati (adagrasib) list ~$20K/month (~$240K/yr)",
    compliance=0.55, region="US+EU5", note="GenFleet keeps Greater China; AVMAPKI valued as a separate marketed program")

# corrected peaks (sourced arithmetic differs >15% from the old number)
FIX = {
 "CTNM": (1.35e9, None, "US IPF ~300K x 30% on antifibrotics x 20% share x $100K net x 75% = $1.35B"),
 "IRD": (40e6, 650000, "LCA5 backlog ~420 US+EU x 80% eligible, ~18%/yr at peak x ~$650K blended = $40M"),
 "MSLE": (1.1e9, 230000, "DMD ~23K US+EU5 x 85% x 25% share x ~$230K blended net = $1.1B"),
 "PYPD": (46e6, None, "~127K US elective colectomies x 45% large-incision x 40% x $2K = $46M (product sales)"),
 "SIGA": (150e6, 350, "1.7M-course US stockpile x ~25%/yr replaced x ~$350/course blended = $150M"),
 "TNGX": (1.85e9, 155000, "PDAC+NSCLC US+EU5 520K/yr x 10% MTAP-del adv x 35% x $155K x 65% = $1.85B"),
 "VSTM": (1.55e9, 170000, "PDAC/CRC/NSCLC US+EU5 830K/yr x 8.1% G12D adv x 25% x $170K x 55% = $1.55B"),
}
BASIS = {  # peak_basis for unchanged peaks that lacked or contradicted the arithmetic
 "ABSI": "AGA cash-pay: 80M US x 10% seeking Rx x ~1.9% = 150K x $8K net = $1.2B",
 "OMER": "~9.5K US allo-HCT x 18% TA-TMA x 60% x ~$330K per course = $375M",
 "CBIO": "US NSCLC 193K x 50% advanced 1L x 4.5% share x $170K x 85% = ~$630M; GI/gyn upside",
 "CTNM": None,
}
for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    if t in FIX:
        pk, npz, basis = FIX[t]
        r["peak_sales"] = pk
        if npz: r["net_price"] = npz
        r["peak_basis"] = basis
    elif BASIS.get(t): r["peak_basis"] = BASIS[t]
    if "pool" in b:   # keep the legacy treated x net_price check consistent with the build
        tr = b["pool"] * (b.get("elig") or 1) * b["share"] * (b.get("compliance") or 1)
        r["treated"] = round(tr)
        if not (t in FIX and FIX[t][1]): r["net_price"] = b["price"]
    r["inputs_reviewed"] = REV
# notes that quoted the old peaks
TXT = {
 "CTNM": ("peak $1.75B assumes third-to-market behind nintedanib/pirfenidone and admilparant.",
          "peak $1.35B (US: ~300K IPF x 30% on antifibrotics x 20% share x $100K x 75%) assumes a late entrant behind nintedanib, pirfenidone, nerandomilast and admilparant."),
 "IRD": ("LCA5 peak cut $420M -> $60M: ~170 US patients per the company.",
         "LCA5 peak $40M: ~170 US (company) + ~250 EU patients, ~60 a year treated at ~$650K blended during the backlog."),
 "PYPD": ("Peak $120M assumes a minority share of that open-colorectal pool",
          "Peak $46M (~127K US elective colectomies x 45% large-incision x 40% x $2K) assumes a minority share of that open-colorectal pool"),
}
for t, (a, b) in TXT.items():
    R[t]["val_note"] = str(R[t].get("val_note") or "").replace(a, b)
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g4 peak builds applied")
