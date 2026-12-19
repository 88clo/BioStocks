"""Peak arithmetic (r.peak_build) for group pk-g9, Dec 19 2026. ANNX first: rebuilt from CDC/PubMed GBS epidemiology.
peak = pool x elig x share x price [x compliance]; where the sourced arithmetic differs from the stored peak by >15%,
peak_sales / net_price / peak_basis are set to the arithmetic. Also fixes data/indication-pools.json 'gbs'.
Idempotent: sets values, never scales them; text replacements are exact-string and no-op once applied."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data" / "data.json"
D = json.loads(p.read_text(encoding="utf-8"))
R = {r["ticker"]: r for r in (D if isinstance(D, list) else D.get("rows"))}

CDC_GBS = "https://www.cdc.gov/vaccine-safety/about/guillain-barre.html"
SEJVAR = "https://doi.org/10.1159/000324710"
NEA = "https://nationaleczema.org/research/eczema-facts/"
J = "judged: "

B = {
 "ANNX": {"pool": 8900, "pool_what": "new GBS cases a year, US+EU5 (incidence)",
          "pool_src": CDC_GBS + " (CDC: 3,000-6,000 US cases/yr, midpoint 4.5K) + EU5 ~4.4K = 328M x ~1.35/100K (Sejvar 2011 meta-analysis " + SEJVAR + ")",
          "elig": 0.6, "elig_what": "classic GBS, GBS-DS>=3 (non-ambulatory), treated <=10 days of onset",
          "elig_src": J + "Ph3 NCT04701164 required GBS-DS 3-5, onset <=10d, excluded Miller Fisher/overlap (~11% in Europe/Americas, IGOS https://doi.org/10.1093/brain/awy232) and mild ambulatory cases",
          "share": 0.45, "share_why": "first approved GBS drug, one infusion; IVIg (~$10-25K) entrenched, Asian-only pivotal",
          "price": 72000, "per": "course",
          "price_what": "blend: US ~$95K net (~5x IVIg course) on ~half the pool, EU5 ~$50K; no Annexon price",
          "price_src": J + "IVIg 2 g/kg course ~$10.3K direct cost in US 2010 (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3121582/), ~$15-25K today; Vyvgart ~$225K/yr chronic; Annexon cites ICU/IVIg savings, no price",
          "region": "US+EU5",
          "note": "Acute, one course per episode: no backlog. Japan (~1.4K/yr) excluded: no JP filing. Annexon cites ~8K US + ~15K Europe (22K) - above CDC's 3-6K US. Pivotal ran only in Bangladesh/Philippines; EU MAA under review (CHMP Jan 2027); US BLA 1Q27 with US/EU FORWARD (n=18) + IGOS data, so US launch lags EU."},
 "ACIU": {"pool": 2200000, "pool_what": "people living with Parkinson's, US (~1.0M) + EU5 (~1.2M judged)",
          "pool_src": "https://www.parkinson.org/understanding-parkinsons/statistics (nearly 1M US); EU5 judged ~0.35% of 328M",
          "elig": 0.4, "elig_what": "early-stage PD (H&Y 1-2), where a vaccine would be used", "elig_src": J + "roughly 40% of prevalent PD is early-stage",
          "share": 0.08, "share_why": "first disease-modifying PD therapy if it works; vaccine adherence, few doses",
          "price": 18000, "per": "year", "price_what": "blend: US ~$24K net (below Leqembi $26.5K WAC), EU5 ~55% of US",
          "price_src": J + "comparator Leqembi WAC $26,500/yr (Eisai launch price, Jan 2023)", "region": "US+EU5"},
 "AXSM": {"pool": 21000000, "pool_what": "US adults with a major depressive episode in a year",
          "pool_src": "https://www.nimh.nih.gov/health/statistics/major-depression",
          "elig": 0.6, "elig_what": "received treatment (NIMH ~61%)", "elig_src": "https://www.nimh.nih.gov/health/statistics/major-depression",
          "share": 0.04, "share_why": "franchise patient-years: Auvelity MDD + AD agitation, Sunosi, Symbravo",
          "price": 8000, "per": "year", "price_what": "Auvelity WAC ~$15-16K/yr, ~50% gross-to-net (primary-care CNS)",
          "price_src": J + "Auvelity WAC ~$1,300/month (https://www.drugs.com/price-guide/auvelity), ~50% net", "region": "US",
          "note": "Run-rate ~$1.0B (Q3 2026 $260M); AD agitation patients are carried in the 4% franchise share rather than a separate pool."},
 "CGON": {"pool": 84000, "pool_what": "new US bladder cancer cases a year",
          "pool_src": "https://seer.cancer.gov/statfacts/html/urinb.html",
          "elig": 0.26, "elig_what": "NMIBC (~75%) that is intermediate-risk or BCG-unresponsive high-risk (~35%)",
          "elig_src": J + "~75% of bladder cancer is non-muscle-invasive; IR + BCG-unresponsive ~1/3 of NMIBC",
          "share": 0.45, "share_why": "PIVOT-006 HR 0.32 in IR; behind Inlexzo in BCG-unresponsive",
          "price": 180000, "per": "year", "price_what": "first-year intravesical course; vs Adstiladrin ~$60K/dose quarterly",
          "price_src": J + "comparator Adstiladrin (nadofaragene) ~$60K/dose x 4/yr ~$240K WAC, ~25% net", "region": "US",
          "note": "US only; EU upside not counted."},
 "CYTK": {"pool": 670000, "pool_what": "US people with HCM at 1 in 500 (most undiagnosed)",
          "pool_src": "https://doi.org/10.1016/j.jacc.2015.01.019 (Semsarian 2015: 1 in 500) x 335M",
          "elig": 0.3, "elig_what": "diagnosed, symptomatic oHCM + nHCM", "elig_src": J + "only a minority of HCM is clinically diagnosed",
          "share": 0.2, "share_why": "vs Camzyos (oHCM); nHCM label (ACACIA) mavacamten lacks",
          "price": 75000, "per": "year", "price_what": "Camzyos WAC ~$90-100K/yr; ~20-25% net discount",
          "price_src": J + "comparator Camzyos WAC $89,500/yr at 2022 launch (BMS), since raised", "region": "US"},
 "EVMN": {"pool": 16500000, "pool_what": "US adults with atopic dermatitis (living)", "pool_src": NEA,
          "elig": 0.4, "elig_what": "moderate-to-severe AD (~6.6M)", "elig_src": NEA,
          "share": 0.0024, "share_why": "late biologic entrant; EASI-75 29% below dupilumab-class depth",
          "price": 35000, "per": "year", "price_what": "Dupixent WAC ~$49K/yr; ~25-30% rebates",
          "price_src": J + "comparator Dupixent WAC (https://www.drugs.com/price-guide/dupixent)", "region": "US"},
 "HURA": {"pool": 4300, "pool_what": "new Merkel cell carcinoma cases a year, US (~3K) + EU5 (~1.3K)",
          "pool_src": "https://www.cancer.gov/types/skin/hp/merkel-cell-treatment-pdq (~3,000 US/yr); EU5 judged ~0.4/100K x 328M",
          "elig": 0.5, "elig_what": "advanced/metastatic MCC getting front-line checkpoint", "elig_src": J + "~1/2 of MCC is or becomes advanced",
          "share": 0.4, "share_why": "add-on to Keytruda; must beat Keytruda's ~56% response",
          "price": 85000, "per": "course", "price_what": "blend: US ~$100K/course (T-VEC-like intratumoral), EU ~60%",
          "price_src": J + "comparator Imlygic (T-VEC) ~$65K/course at launch, adjusted for inflation", "region": "US+EU5"},
 "JANX": {"pool": 35000, "pool_what": "US prostate cancer deaths a year (proxy for mCRPC reaching later lines)",
          "pool_src": "https://seer.cancer.gov/statfacts/html/prost.html",
          "elig": 0.85, "elig_what": "PSMA-positive", "elig_src": J + "~85% of mCRPC screened PSMA+ in VISION (Pluvicto)",
          "share": 0.24, "share_why": "T-cell engager vs Pluvicto/chemo in post-ARPI mCRPC",
          "price": 150000, "per": "course", "price_what": "vs Pluvicto ~$43K/dose x 6 ~$260K WAC course",
          "price_src": J + "comparator Pluvicto WAC ~$42.5K/dose (Novartis 2022)", "region": "US"},
 "LXRX": {"pool": 6700000, "pool_what": "US adults with heart failure (living)",
          "pool_src": "https://www.cdc.gov/heart-disease/about/heart-failure.html",
          "elig": 0.15, "elig_what": "recently worsened / hospitalized HF (INPEFA label setting)", "elig_src": J + "worsening-HF subset",
          "share": 0.005, "share_why": "no sales force; Jardiance/Farxiga own SGLT2 in HF",
          "price": 4000, "per": "year", "price_what": "SGLT2 WAC ~$600/month, ~45% net",
          "price_src": J + "comparator Jardiance/Farxiga WAC ~$600/month (https://www.drugs.com/price-guide/jardiance)", "region": "US",
          "note": "INPEFA $1.2M in Q3 2026; HCM/T1D/LX9851 valued as programs."},
 "NERV": {"pool": 1200000, "pool_what": "US adults with schizophrenia (0.25-0.64%, midpoint)",
          "pool_src": "https://www.nimh.nih.gov/health/statistics/schizophrenia",
          "elig": 0.35, "elig_what": "persistent/predominant negative symptoms", "elig_src": J + "~1/3 of schizophrenia has persistent negative symptoms",
          "share": 0.1, "share_why": "only drug for negative symptoms; add-on to antipsychotic",
          "price": 18000, "per": "year", "price_what": "vs Cobenfy WAC ~$22.5K/yr; ~20% net",
          "price_src": J + "comparator Cobenfy WAC $1,850/month (BMS launch 2024)", "compliance": 0.8, "region": "US"},
 "PALI": {"pool": 2200000, "pool_what": "people living with UC, US (~1.4M) + EU5 (~0.8M judged)",
          "pool_src": "https://www.cdc.gov/inflammatory-bowel-disease/php/facts-stats/index.html (2.4-3.1M US IBD, ~half UC)",
          "elig": 0.3, "elig_what": "moderate-to-severe UC", "elig_src": J + "~30% of UC is moderate-to-severe",
          "share": 0.04, "share_why": "oral PDE4; vs S1Ps, JAKs, biologics in a crowded UC market",
          "price": 50000, "per": "year", "price_what": "blend: US ~$60K net (Velsipity/Zeposia ~$85-90K WAC), EU5 ~55%",
          "price_src": J + "comparator Velsipity WAC ~$84K/yr (https://www.drugs.com/price-guide/velsipity)", "region": "US+EU5"},
 "RAPP": {"pool": 6200000, "pool_what": "people living with epilepsy, US (3.4M) + EU5 (~2.8M judged)",
          "pool_src": "https://www.cdc.gov/epilepsy/data-research/facts-stats/index.html (2.9M adults + 456K children)",
          "elig": 0.2, "elig_what": "focal-onset (~60%) and drug-resistant (~1/3)", "elig_src": J + "~60% focal x ~1/3 drug-resistant (Kwan & Brodie)",
          "share": 0.12, "share_why": "strong seizure cuts; adjunct ASM market is crowded and generic",
          "price": 9500, "per": "year", "price_what": "blend: US ~$12.5K net (Xcopri WAC ~$16K), EU5 ~50%",
          "price_src": J + "comparator Xcopri WAC ~$1,300/month (https://www.drugs.com/price-guide/xcopri)", "region": "US+EU5"},
 "SLS": {"pool": 33000, "pool_what": "new AML cases a year, US (~21K) + EU5 (~12K judged)",
         "pool_src": "https://seer.cancer.gov/statfacts/html/amyl.html; EU5 judged ~3.7/100K x 328M",
         "elig": 0.1, "elig_what": "reach CR2 after salvage and not transplanted (REGAL setting)", "elig_src": J + "relapse, CR2 and transplant attrition leave ~10%",
         "share": 0.5, "share_why": "only maintenance with OS benefit in CR2 (REGAL HR 0.59, n=126)",
         "price": 100000, "per": "year", "price_what": "blend: US ~$120K/yr, EU ~60%",
         "price_src": J + "comparator Onureg (oral azacitidine) maintenance WAC ~$200K/yr, vaccine priced below", "region": "US+EU5"},
 "TRXB": {"pool": 16500000, "pool_what": "US adults with atopic dermatitis (living)", "pool_src": NEA,
          "elig": 0.4, "elig_what": "moderate-to-severe AD (~6.6M)", "elig_src": NEA,
          "share": 0.0065, "share_why": "late entrant behind many biologics and orals; Treg mechanism unproven",
          "price": 35000, "per": "year", "price_what": "Dupixent WAC ~$49K/yr; ~25-30% rebates",
          "price_src": J + "comparator Dupixent WAC (https://www.drugs.com/price-guide/dupixent)", "region": "US"},
 "WVE": {"pool": 25000, "pool_what": "living DMD patients, US+EU5",
         "pool_src": J + "~1 in 3,500-5,000 male births (https://rarediseases.org/rare-diseases/duchenne-muscular-dystrophy/)",
         "elig": 0.08, "elig_what": "exon-53 skip amenable", "elig_src": "https://doi.org/10.1002/humu.20918 (Aartsma-Rus 2009: ~8% exon 53)",
         "share": 0.4, "share_why": "higher dystrophin (7.8%) than Vyondys 53/Viltepso; partner needed",
         "price": 650000, "per": "year", "price_what": "blend: US ~$800K (Viltepso/Vyondys weight-based), EU ~50%",
         "price_src": J + "comparator Viltepso/Vyondys 53 ~$750K-1M/yr by weight", "region": "US+EU5",
         "note": "Product sales (DMD to be partnered)."},
}

# (peak, net_price, basis <=90 chars) where the sourced arithmetic moved the peak >15%
FIX = {
 "ANNX": (1.73e8, 72000, "GBS 8.9K/yr US+EU5 (CDC 3-6K US); 60% GBS-DS>=3; 45% x $72K/course"),
 "ACIU": (1.27e9, 18000, "PD 2.2M US+EU5; 40% early; 8% x $18K blended (Leqembi comparator)"),
 "CGON": (1.77e9, 180000, "US bladder 84K/yr; 26% IR/BCG-unresp NMIBC; 45% x $180K"),
 "HURA": (7.3e7, 85000, "MCC 4.3K/yr US+EU5; 50% advanced; 40% x $85K/course"),
 "NERV": (6.05e8, 18000, "SCZ 1.2M US; 35% neg. symptoms; 10% x $18K x 80% compliance"),
 "PALI": (1.32e9, 50000, "UC 2.2M US+EU5; 30% mod-sev; 4% x $50K blended"),
 "RAPP": (1.41e9, 9500, "Epilepsy 6.2M US+EU5; 20% DR focal; 12% x $9.5K blended"),
 "SLS": (1.65e8, 100000, "AML 33K/yr US+EU5; ~10% CR2 non-transplant; 50% x $100K"),
}
NET = {"EVMN": 35000, "TRXB": 35000, "LXRX": 4000}

for t, b in B.items():
    r = R.get(t)
    if not r: print("missing", t); continue
    r["peak_build"] = b
    if t in FIX:
        pk, price, basis = FIX[t]
        r["peak_sales"] = pk; r["net_price"] = price; r["peak_basis"] = basis
    if t in NET: r["net_price"] = NET[t]
    pts = round(b["pool"] * b.get("elig", 1) * b["share"] * b.get("compliance", 1))
    for k in ("treated", "peak_pts"):
        if r.get(k) is not None: r[k] = pts
    r["inputs_reviewed"] = "2026-12-19"
R["ANNX"]["prevalence"] = 8900

# free text that quoted the old peaks
REP = {
 "NERV": [("Peak $1.0B (~40K patients x $25K)", "Peak $0.6B (~34K patient-years x $18K)")],
 "CGON": [("Peak $2.2B (was $2.7B)", "Peak $1.8B (was $2.7B)")],
 "SLS": [("~$500M", "~$165M"), ("our $500M peak", "our $165M peak")],
}
for t, pairs in REP.items():
    r = R[t]
    for k, v in list(r.items()):
        if isinstance(v, str):
            for a, b2 in pairs: v = v.replace(a, b2)
            r[k] = v
p.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

tp = root / "data" / "theses.json"
TH = json.loads(tp.read_text(encoding="utf-8"))
s = TH["theses"].get("SLS")
if s:
    for k, v in list(s.items()):
        if isinstance(v, str): s[k] = v.replace("~$500M", "~$165M").replace("our $500M peak", "our $165M peak")
    tp.write_text(json.dumps(TH, ensure_ascii=False, indent=1), encoding="utf-8")

pp = root / "data" / "indication-pools.json"
PT = json.loads(pp.read_text(encoding="utf-8"))
g = PT["indications"].get("gbs")
if g is not None:
    g.update({"us_prevalence": 4500, "us_incidence": 4500, "eu5_prevalence": 4400, "kind": "yearly",
              "src": CDC_GBS,
              "src2": SEJVAR,
              "date": "2026-12-19",
              "eligible_note": "Yearly incidence, not prevalence. CDC: 3,000-6,000 US cases/yr (midpoint 4.5K); EU5 ~4.4K at ~1.35/100K (Sejvar 2011 meta-analysis, 1.1-1.8/100K). ~60% classic GBS-DS>=3 (Annexon Ph3 population). One course per episode."})
    pp.write_text(json.dumps(PT, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"pk-g9: peak_build set for {len(B)} names; {len(FIX)} peaks changed")
