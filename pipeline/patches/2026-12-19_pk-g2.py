"""Dec 19 2026, peak arithmetic group pk-g2: ABCL AMLX AURA CAMP CRVS ENTA HALO IPHA LGVN MOLN OKYO PTGX SGMT TLSA VRDN.
Writes r.peak_build (pool x eligible x share x net price [x compliance], each number sourced or marked 'judged') for each lead.
Peaks re-based on the sourced arithmetic: ABCL $1.5B -> $0.81B, SGMT $1.5B -> $0.6B, OKYO $225M -> $135M, AMLX $1.68B -> $1.43B.
HALO and PTGX skipped (royalty platform / royalty annuity stored as a sales-equivalent, no single patient pool). Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

PB = {
 "ABCL": {"pool": 36000000, "pool_what": "US women 40-65 with menopausal VMS (living)", "pool_src": "https://pubmed.ncbi.nlm.nih.gov/18202963/",
          "elig": 0.25, "elig_what": "moderate-to-severe, seeking Rx", "elig_src": "judged: Williams 2008 (PMID 18202963) severity split; REALISE (PMID 39208496) shows low Rx uptake",
          "share": 0.025, "share_why": "monthly injection third behind oral Veozah and Lynkuet; HT still first line",
          "price": 6000, "per": "year", "price_what": "Veozah WAC ~$550/month (~$6.6K/yr); antibody at ~$7.5K list less ~20%",
          "price_src": "judged: comparator Veozah list ~$550/30 tablets (https://www.drugs.com/price-guide/veozah)",
          "compliance": 0.6, "region": "US", "note": "Veozah's slow uptake caps the NK3 class; EU not included"},
 "AMLX": {"pool": 160000, "pool_what": "people living with PBH, US (company estimate)", "pool_src": "https://www.fool.com/earnings/call-transcripts/2026/03/03/amylyx-amlx-q4-2025-earnings-call-transcript/",
          "elig": 0.3, "elig_what": "recurrent symptomatic despite diet", "elig_src": "judged: Q4 2025 call cites ~30K critical PBH (Stanford); PBH common on CGM (PMID 34802853)",
          "share": 0.35, "share_why": "first and only PBH drug; twice-daily SC injection; diet/acarbose alternatives",
          "price": 100000, "per": "year", "price_what": "orphan chronic SC peptide, no PBH comparator; ~$120K list less ~15-20%",
          "price_src": "judged: no approved PBH therapy; orphan endocrine pricing", "compliance": 0.85, "region": "US",
          "note": "US only; avexitide Ph3 LUCIDITY positive, NDA prep"},
 "AURA": {"pool": 11000, "pool_what": "choroidal melanoma diagnoses a year, US + Europe", "pool_src": "https://www.nasdaq.com/articles/aura-completes-enrollment-phase-3-compass-study-bel-sar-treating-choroidal-melanoma",
          "elig": 0.6, "elig_what": "early stage: indeterminate lesions + small choroidal melanoma", "elig_src": "judged: COMPASS enrolls IL/small CM (https://classic.clinicaltrials.gov/show/NCT06007690); most new tumors small-medium",
          "share": 0.4, "share_why": "only vision-sparing first-line option vs plaque radiotherapy or watchful waiting",
          "price": 100000, "per": "course", "price_what": "judged $150K US, Europe ~55% of US; ~1/3 of pool in US -> ~$100K blended",
          "price_src": "judged: no direct comparator; rare ocular oncology one-time course", "region": "US+EU",
          "note": "incidence basis; a backlog of watched indeterminate lesions is upside not included"},
 "CAMP": {"pool": 20000, "pool_what": "living SYNGAP1-related disorder patients, US+EU5", "pool_src": "judged: SYNGAP1 ~0.5-1% of ID/DEE; data/indication-pools.json syngap1 (~10K US + 10K EU5)",
          "elig": 0.35, "elig_what": "genetically diagnosed and treatable age", "elig_src": "judged: most cases undiagnosed; registries hold a few thousand",
          "share": 0.35, "share_why": "first disease-modifying therapy; intrathecal dosing limits uptake",
          "price": 250000, "per": "year", "price_what": "IT ASO ~$350K US (Spinraza $127.5K/vial x 3/yr), EU ~55%; ~40% US -> $250K",
          "price_src": "judged: comparator Spinraza list $127,500/vial (https://www.drugs.com/price-guide/spinraza)", "region": "US+EU5"},
 "CRVS": {"pool": 7500, "pool_what": "relapsed/refractory PTCL a year, US (~3.5K) + EU5 (~4K)", "pool_src": "https://seer.cancer.gov/statfacts/html/nhl.html",
          "elig_src": "judged: PTCL ~10% of NHL, about half relapse",
          "share": 0.4, "share_why": "oral, vs belinostat/pralatrexate/romidepsin and chemo; Ph3 vs investigator choice",
          "price": 95000, "per": "course", "price_what": "~6-mo oral course ~$130K US (oral onc ~$22K/mo), EU ~55%; 40% US -> $95K",
          "price_src": "judged: oral oncology ~$20-25K/month list; comparator Beleodaq (https://www.drugs.com/price-guide/beleodaq)", "region": "US+EU5",
          "note": "incidence basis, one course per relapsed patient"},
 "ENTA": {"pool": 3000000, "pool_what": "medically attended RSV episodes/yr, US children <5 + adults 60+", "pool_src": "https://www.cdc.gov/rsv/older-adults/index.html",
          "elig": 0.4, "elig_what": "tested-positive, high-risk, treated early", "elig_src": "judged: RSV testing is low outside hospital; ~2.1M pediatric outpatient visits/yr (CDC)",
          "share": 0.3, "share_why": "first oral RSV antiviral; vaccines and nirsevimab shrink the pool",
          "price": 1200, "per": "course", "price_what": "Paxlovid WAC $1,390/course as comparator, ~15% net discount",
          "price_src": "judged: comparator Paxlovid $1,390 course WAC (https://www.drugs.com/price-guide/paxlovid)", "region": "US"},
 "HALO": {"skip": "royalty platform (ENHANZE across many partner drugs); peak is Halozyme's revenue run-rate (~$1.4B 2025 -> >$2B guide), not one indication's patients"},
 "IPHA": {"pool": 50000, "pool_what": "living CTCL patients, US+EU5 (product sales; Sobi books, Innate royalty)", "pool_src": "https://rarediseases.org/rare-diseases/",
          "elig": 0.1, "elig_what": "Sezary syndrome + advanced MF on 2L+ systemic therapy", "elig_src": "judged: Sezary ~5% of CTCL; advanced MF ~20-25%",
          "share": 0.17, "share_why": "post-mogamulizumab niche; KIR3DL2 broadly expressed; TELLOMAK-3 confirmatory",
          "price": 180000, "per": "year", "price_what": "Poteligeo-class biologic ~$250K+/yr US, EU ~55%; ~45% US -> ~$180K",
          "price_src": "judged: comparator Poteligeo (https://www.drugs.com/price-guide/poteligeo)", "region": "US+EU5"},
 "LGVN": {"pool": 1025, "pool_what": "babies born with HLHS a year, US", "pool_src": "https://www.cdc.gov/heart-defects/about/hypoplastic-left-heart-syndrome.html",
          "elig": 0.75, "elig_what": "survive to stage-2 Glenn surgery (dosed intramyocardially at surgery)", "elig_src": "judged: ~25% die or transplant before stage 2",
          "share": 0.55, "share_why": "no alternative; adoption hinges on data after ELPIS II missed its primary",
          "price": 250000, "per": "course", "price_what": "one-time allogeneic MSC dose; Ryoncil lists $194K/infusion",
          "price_src": "judged: comparator Ryoncil (remestemcel-L) $194K/infusion WAC (https://www.drugs.com/price-guide/ryoncil)", "region": "US",
          "note": "incidence basis, one-time treatment"},
 "MOLN": {"pool": 65000, "pool_what": "new SCLC cases a year, US (~30K) + EU5 (~35K)", "pool_src": "https://seer.cancer.gov/statfacts/html/lungb.html",
          "elig": 0.35, "elig_what": "reach 2L+ and DLL3-positive (~85%)", "elig_src": "judged: ~40-45% get 2L; DLL3 on ~85% of SCLC",
          "share": 0.11, "share_why": "behind tarlatamab and DLL3 ADCs/TCEs; radioligand logistics",
          "price": 175000, "per": "course", "price_what": "Pluvicto $42.5K/dose x6 = $255K US list, ~$230K net; EU ~55%; 46% US",
          "price_src": "judged: comparator Pluvicto $42,500/dose (https://www.drugs.com/price-guide/pluvicto)", "region": "US+EU5"},
 "OKYO": {"pool": 250000, "pool_what": "US neuropathic corneal pain patients (living)", "pool_src": "judged: no population study; data/indication-pools.json corneal_pain (company estimate)",
          "share": 0.06, "share_why": "first NCP drug; diagnosis is rare outside cornea specialists",
          "price": 12000, "per": "year", "price_what": "specialty eye drop; Xiidra ~$8.5K/yr list, Oxervate far higher per course",
          "price_src": "judged: comparators Xiidra (https://www.drugs.com/price-guide/xiidra), Oxervate (https://www.drugs.com/price-guide/oxervate)",
          "compliance": 0.75, "region": "US", "note": "pool unsourced; price above dry-eye drops for an orphan-like niche"},
 "PTGX": {"skip": "royalty annuity (icotrokinra J&J, rusfertide Takeda) stored as a 5x sales-equivalent; no partners.json terms yet, so a product build would double-count"},
 "SGMT": {"pool": 50000000, "pool_what": "Americans with acne a year", "pool_src": "https://www.aad.org/media/stats-numbers",
          "elig": 0.2, "elig_what": "moderate-to-severe (~10M)", "elig_src": "judged: ~20% of acne is moderate-severe",
          "share": 0.02, "share_why": "oral non-antibiotic; vs doxy/minocycline generics, isotretinoin, spironolactone",
          "price": 5000, "per": "year", "price_what": "Seysara WAC ~$1K+/month; branded derm nets ~50%+ off -> ~$5K/yr",
          "price_src": "judged: comparator Seysara (https://www.drugs.com/price-guide/seysara)", "compliance": 0.6, "region": "US",
          "note": "acne is treated in courses (~7 months a year on drug)"},
 "TLSA": {"pool": 900000, "pool_what": "US adults living with MS", "pool_src": "https://pubmed.ncbi.nlm.nih.gov/30770430/",
          "elig": 0.18, "elig_what": "non-active SPMS (~25% SPMS x ~70% non-active)", "elig_src": "judged: SPMS share of prevalent MS ~25%",
          "share": 0.04, "share_why": "no approved na-SPMS drug; intranasal and safe, but Ph2 only",
          "price": 90000, "per": "year", "price_what": "Mayzent WAC ~$9.7K/month (~$116K/yr) less ~25%",
          "price_src": "judged: comparator Mayzent (https://www.drugs.com/price-guide/mayzent)", "region": "US", "note": "EU5 upside not included"},
 "VRDN": {"pool": 32000, "pool_what": "new TED cases a year, US (16/100K women, 2.9/100K men)", "pool_src": "https://pubmed.ncbi.nlm.nih.gov/7573310/",
          "elig": 0.35, "elig_what": "moderate-to-severe needing systemic therapy (active + chronic label)", "elig_src": "judged: Tepezza ~$1.9B/yr implies ~5K courses",
          "share": 0.4, "share_why": "5 infusions vs Tepezza's 8 at parity price; SC elegrobart next",
          "price": 360000, "per": "course", "price_what": "Lumvoa WAC $450K/course (75 kg), parity with Tepezza; ~20% net discount",
          "price_src": "https://www.fiercepharma.com/pharma/look-out-amgen-here-comes-viridian-fda-nod-ted-med-lumvoa", "region": "US"},
}

FIX = {
 "ABCL": dict(peak_sales=810_000_000, net_price=6000, peak_pts=135000,
              peak_basis="36M US VMS x 25% mod-severe x 2.5% x $6K net x 60% on drug = $0.81B"),
 "AMLX": dict(peak_sales=1_430_000_000, net_price=100000, peak_pts=16800,
              peak_basis="160K US PBH x 30% severe x 35% x $100K net x 85% = $1.43B"),
 "OKYO": dict(peak_sales=135_000_000, net_price=12000, peak_pts=15000,
              peak_basis="~250K US NCP (judged) x 6% x $12K/yr net x 75% on drug = $135M"),
 "SGMT": dict(peak_sales=600_000_000, net_price=5000, peak_pts=200000,
              peak_basis="50M US acne x 20% mod-severe x 2% x $5K/yr net x 60% on drug = $0.6B"),
}
VN = {
 "ABCL": ("peak $1.5B judged", "peak $0.81B from sourced arithmetic"),
 "OKYO": ("peak $225M.", "peak $135M (sourced arithmetic, Dec 19)."),
}

for t, b in PB.items():
    r = R[t]
    r["peak_build"] = b
    for k, v in FIX.get(t, {}).items():
        r[k] = v
    if t in VN and isinstance(r.get("val_note"), str):
        r["val_note"] = r["val_note"].replace(*VN[t])
    r["inputs_reviewed"] = REV
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g2 peak builds:", len(PB))
