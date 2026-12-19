"""Dec 19 2026 peak arithmetic (group pk-g5): r.peak_build for 15 leads, each number sourced or marked 'judged'.
peak = pool x elig x share x price x compliance (scripts/peak_build.py). Where the sourced arithmetic differed
materially from the stored peak, peak_sales / net_price / peak_basis were changed to the arithmetic (CCCC, CTOR, VTVT, ORIC).
treated and net_price are set to match the build so treated x net_price = peak (consistency check).
Sources fetched this session: SEC 10-K/10-Q filings (sec.gov), PubMed abstracts (Hepatology 2025 HCV; Hepatology 2021 HBV;
CGH 2025 EoE; PLoS One 2015 mCRPC; JIMD 2013 EPP), drugs.com price guides for Lymphir, Tyvaso DPI and Scenesse.
drugs.com pages for Jemperli, Pomalyst, Trikafta, Vemlidy, Epclusa, Repatha, Jardiance, Padcev, Xtandi, Dupixent and Zolgensma
were not reachable this session: their list prices are stated as approximate from the standard reference page and marked judged."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p))

SEC = "https://www.sec.gov/Archives/edgar/data/"
DC = "https://www.drugs.com/price-guide/"
B = {
  "ABUS": dict(pool=2.9e6, pool_what="people living with chronic HBV, US+EU5",
      pool_src="US ~1.9M (1.47M foreign-born + 0.42M US-born), Hepatology 2021, https://doi.org/10.1002/hep.31782; EU5 ~1.0M judged from ECDC",
      elig=0.17, elig_what="diagnosed, in care, HBeAg-neg with low HBsAg (finite-course candidates)", elig_src="judged: ~1/3 diagnosed and in care x ~1/2 low HBsAg",
      share=0.05, share_why="courses a year among eligible; second to GSK's bepirovirsen",
      price=40000, per="course", price_what="finite siRNA course ~2 yrs of NA cost; US ~$50K, EU ~$25K blended",
      price_src="judged: comparator Vemlidy lists ~$1.6K/month (" + DC + "vemlidy); no functional-cure drug priced yet",
      region="US+EU5", note="product sales; Moderna/Genevant LNP payment valued separately"),
  "ANAB": dict(pool=115000, pool_what="new endometrial cancers a year, US+EU5 (Jemperli product sales)",
      pool_src="US ~69K/yr, https://seer.cancer.gov/statfacts/html/corp.html; EU5 ~46K judged (GLOBOCAN)",
      elig=0.27, elig_what="advanced (stage III-IV) or recurrent disease needing systemic therapy", elig_src="judged: ~20% advanced at diagnosis + recurrences",
      share=0.45, share_why="RUBY 1L all-comers standard; Keytruda and Imfinzi compete; rectal dMMR upside",
      price=190000, per="course", price_what="~14 months on drug; US ~$170K/yr net (WAC ~$207K), EU ~55%",
      price_src="judged: Jemperli lists ~$11.9K per 500 mg vial (" + DC + "jemperli); GSK Q3 2026 run-rate $1.46B (ANAB 10-Q " + SEC + "1370053/000119312526458494/anab-20260930.htm)",
      region="US+EU5", note="product sales; ANAB earns the tiered 8-25% royalty"),
  "AVIR": dict(pool=2.46e6, pool_what="US adults with current HCV infection (living)",
      pool_src="Hepatology 2025 NHANES+ estimate 2,463,700, https://doi.org/10.1097/HEP.0000000000000927",
      elig=0.04, elig_what="treated in a year (~100K DAA courses)", elig_src="judged: US DAA starts ~90-100K a year and falling",
      share=0.15, share_why="short 8-week pan-genotypic oral vs entrenched Epclusa/Mavyret generics",
      price=20000, per="course", price_what="Epclusa authorized generic ~$24K per 12-week course; ~15% net discount",
      price_src="judged: comparator sofosbuvir/velpatasvir authorized generic lists ~$24K/course (" + DC + "epclusa)",
      region="US"),
  "CCCC": dict(pool=65370, pool_what="new multiple myeloma cases a year, US+EU5",
      pool_src="C4T 10-K (Evaluate Pharma, 2024) " + SEC + "1662579/000162828026012000/cccc-20251231.htm",
      elig=0.30, elig_what="reach 4L+ (post-anti-CD38, BCMA/TCE)", elig_src="judged: ~30% of incident patients reach a 4th line",
      share=0.25, share_why="oral CELMoD niche behind BMS mezigdomide/iberdomide and TCEs; earlier lines excluded",
      price=150000, per="course", price_what="~8-month course; US ~$180K net, EU ~55% blended",
      price_src="judged: comparator Pomalyst lists ~$25K per 21-capsule cycle (" + DC + "pomalyst)",
      region="US+EU5", note="peak cut from $1.2B: sourced pool x 25% share gives ~$0.75B"),
  "CTOR": dict(pool=35000, pool_what="people living with CTCL, US",
      pool_src="Citius Oncology 10-K: 30,000-40,000 living with CTCL in the US " + SEC + "1851484/000121390025125331/ea0270097-10k_citius.htm",
      elig=0.25, elig_what="advanced or relapsed disease needing systemic therapy", elig_src="judged: most CTCL is early-stage, skin-directed",
      share=0.035, share_why="courses a year; mogamulizumab, romidepsin, brentuximab entrenched; slow launch",
      price=240000, per="course", price_what="~$53K list per 5-day cycle (~15 vials at 80 kg), ~5 cycles, ~10% net discount",
      price_src="Lymphir 300 mcg vial lists $3,553.68 (" + DC + "lymphir); dose 9 mcg/kg days 1-5 q21d (label)",
      region="US", note="run-rate ~$6M a year (Q3 2026 $1.49M); peak cut from $100M"),
  "EPRX": dict(pool=870000, pool_what="people living with EoE, US+EU5",
      pool_src="US 472,380 (CGH 2025, https://doi.org/10.1016/j.cgh.2024.09.031); EU5 ~400K judged",
      elig=0.40, elig_what="adults on active therapy suited to a local steroid", elig_src="judged: many are in remission, on PPI/diet, or pediatric",
      share=0.06, share_why="periodic endoscopic injection vs Dupixent, Eohilia and swallowed steroids",
      price=25000, per="year", price_what="US ~$30K net, EU ~$15K; well below Dupixent (~$100K/yr list in EoE)",
      price_src="judged: comparator Dupixent lists ~$4K per 2 pens (" + DC + "dupixent); EoE dose weekly",
      region="US+EU5"),
  "HRMY": dict(pool=219000, pool_what="diagnosed narcolepsy + IH + PWS with EDS, US (living)",
      pool_src="narcolepsy ~170K (NINDS 135-200K, https://www.ninds.nih.gov/health-information/disorders/narcolepsy); IH 40K diagnosed, PWS 15-20K (Harmony 10-K " + SEC + "1802665/000110465926018859/hrmy-20251231x10k.htm)",
      share=0.067, share_why="9,350 on WAKIX now (4.3%); growth needs PWS/IH labels before ~2030 generics",
      price=115000, per="year", price_what="actual net: Q3 2026 revenue $268.9M / 9,350 average patients, annualized",
      price_src="Harmony 10-Q Q3 2026 " + SEC + "1802665/000110465926122390/hrmy-20260930x10q.htm",
      region="US", note="pitolisant franchise (WAKIX + HD/GR)"),
  "IRON": dict(pool=17000, pool_what="diagnosed EPP/XLP, US+EU5 (living)",
      pool_src="US ~14,000 diagnosed (Disc 10-K claims analysis " + SEC + "1816736/000119312526073602/iron-20251231.htm); EU5 ~3K judged from JIMD 2013 https://doi.org/10.1007/s10545-012-9544-4",
      elig=0.75, elig_what="age 12+ with symptomatic phototoxicity", elig_src="judged: label population of APOLLO (12+)",
      share=0.30, share_why="first oral disease-modifying drug; Scenesse implant only alternative",
      price=210000, per="year", price_what="US ~$240K net (Scenesse ~$295K/yr at 6 implants), EU ~55%",
      price_src="judged: comparator Scenesse lists $49,247.57 per implant (" + DC + "scenesse)",
      region="US+EU5", note="bitopertin only; APOLLO positive Oct 2026, NDA resubmission YE2026"),
  "LQDA": dict(pool=45000, pool_what="diagnosed, treated PAH, US (living)",
      pool_src="Liquidia 10-K " + SEC + "1819576/000110465926023804/lqda-20251231x10k.htm",
      elig=0.40, elig_what="on or escalating to a prostacyclin-pathway drug", elig_src="judged: FC II-IV add-on; sotatercept delays escalation",
      share=0.35, share_why="inhaled DPI vs Tyvaso DPI; PAH only after the Oct 2026 UTHR settlement",
      price=200000, per="year", price_what="Tyvaso DPI ~$322K/yr list; ~38% gross-to-net judged",
      price_src="judged: comparator Tyvaso DPI lists $24,733 per 112 cartridges/28 days (https://drugs.com/price-guide/tyvaso-dpi)",
      region="US", note="Q3 2026 $222.7M (~4.5K patients incl. legacy PH-ILD at this net)"),
  "NAMS": dict(pool=5.5e7, pool_what="adults above LDL-C goal on lipid-lowering therapy, US+EU5",
      pool_src="US ~30M (13M ASCVD) per NewAmsterdam 10-K " + SEC + "1936258/000119312526056029/nams-20251231.htm; EU5 ~25M judged",
      share=0.015, share_why="oral add-on with PREVAIL CVOT pending; ezetimibe, bempedoic acid, PCSK9s compete",
      price=2700, per="year", price_what="US ~$3.5K net (Repatha ~$5.9K list, ~40% off), EU ~$1.5K; 60/40 mix",
      price_src="judged: comparator Repatha lists ~$5.85K/yr (" + DC + "repatha)",
      compliance=0.80, region="US+EU5", note="product sales; Menarini sells in Europe and pays royalties"),
  "ORIC": dict(pool=88000, pool_what="new mCRPC a year, US+EU5",
      pool_src="US 42,970 (PLoS One 2015 model, https://doi.org/10.1371/journal.pone.0139440); EU5 ~45K judged",
      elig=0.50, elig_what="progressed on abiraterone/ARPI, before or instead of taxane", elig_src="judged",
      share=0.20, share_why="vs Pluvicto, docetaxel, PARPi; combo with Bayer's darolutamide",
      price=95000, per="course", price_what="~9-month course; US ~$120K net (ARPI ~$14K/month list), EU ~55%",
      price_src="judged: comparator Xtandi lists ~$14K/month (" + DC + "xtandi)",
      region="US+EU5", note="rinzimetostat sales only (darolutamide sold by Bayer)"),
  "PYXS": dict(pool=115000, pool_what="new head & neck SCC a year, US+EU5",
      pool_src="US ~66K oral cavity/pharynx + larynx (https://seer.cancer.gov/statfacts/html/oralcav.html); EU5 ~50K judged (GLOBOCAN)",
      elig=0.30, elig_what="R/M disease after platinum + PD-1 (2L+)", elig_src="judged: ~half recur/metastasize, ~60% reach 2L",
      share=0.12, share_why="petosemtamab and other EGFR biologics ahead; ADC monotherapy 2L+",
      price=130000, per="course", price_what="~7-month course; ADCs ~$25K/month list, US ~$160K net, EU ~55%",
      price_src="judged: comparator Padcev lists ~$25K/month (" + DC + "padcev)",
      region="US+EU5"),
  "SION": dict(pool=75000, pool_what="people living with CF, US+EU5",
      pool_src="US ~40,000 (CFF via Sionna 10-K " + SEC + "2036042/000162828026012996/sionna-20251231.htm); EU5 ~35K judged (ECFS registry)",
      elig=0.90, elig_what="at least one F508del allele", elig_src="Sionna 10-K: ~90% carry F508del",
      share=0.08, share_why="switch from Trikafta/Alyftrek needs clearly better CFTR function",
      price=220000, per="year", price_what="Trikafta ~$370K/yr list; US ~$300K net, EU ~$170K, blended",
      price_src="judged: comparator Trikafta lists ~$28K per 28 days (" + DC + "trikafta)",
      region="US+EU5"),
  "TNYA": dict(pool=120000, pool_what="people with MYBPC3-associated HCM, US (living)",
      pool_src="Tenaya 10-K: ~20% of HCM, ~120,000 in the US " + SEC + "1858848/000119312526102252/tnya-20251231.htm",
      elig=0.25, elig_what="diagnosed, genotyped, symptomatic adults fit for high-dose AAV9", elig_src="judged: many undiagnosed or never genotyped",
      share=0.022, share_why="treated a year out of the backlog; one-time; cardiac myosin inhibitors compete",
      price=1500000, per="course", price_what="one-time; below SMA/DMD gene therapies ($2.1-3.2M) for a larger population",
      price_src="judged: comparator Zolgensma lists ~$2.1M (" + DC + "zolgensma)",
      region="US", note="one-time therapy: ~660 a year draws down a ~30K eligible backlog"),
  "VTVT": dict(pool=1.5e6, pool_what="people living with T1D, US",
      pool_src="vTv 10-K (T1D Index 2026) " + SEC + "1641489/000164148926000010/vtvt-20251231.htm",
      elig=0.85, elig_what="adults", elig_src="judged: T1D Index includes children",
      share=0.10, share_why="first oral adjunct with fewer hypoglycemia events; insulin-only today",
      price=4300, per="year", price_what="branded oral; SGLT2 lists ~$7.2K/yr, ~40% rebates",
      price_src="judged: comparator Jardiance lists ~$600/30 tablets (" + DC + "jardiance)",
      compliance=0.75, region="US"),
}
NEW = {  # peak / basis rewritten to the arithmetic (all within 15% of calc)
  "ABUS": (None, "2.9M US+EU5 cHBV x 17% finite-course candidates x 5%/yr x $40K course = $1.0B"),
  "ANAB": (None, "115K US+EU5 endometrial/yr x 27% advanced x 45% x $190K course = $2.7B product"),
  "AVIR": (None, "2.46M US HCV x 4% treated/yr x 15% share x $20K course = $300M"),
  "CCCC": (7.5e8, "65K US+EU5 MM/yr x 30% reach 4L+ x 25% share x $150K course = $0.75B"),
  "CTOR": (7.5e7, "35K US CTCL x 25% advanced x 3.5%/yr x $240K course = $75M; run-rate ~$6M"),
  "EPRX": (None, "870K US+EU5 EoE x 40% on therapy x 6% x $25K/yr = $500M"),
  "HRMY": (None, "219K US narcolepsy/IH/PWS x 6.7% on pitolisant x $115K/yr = $1.7B (9,350 today)"),
  "IRON": (None, "17K diagnosed EPP US+EU5 x 75% x 30% x $210K/yr = $0.8B"),
  "LQDA": (None, "45K US PAH x 40% prostacyclin-eligible x 35% x $200K/yr = $1.3B (PAH only)"),
  "NAMS": (None, "55M US+EU5 above LDL goal x 1.5% x $2.7K x 80% adherence = $1.8B product"),
  "ORIC": (8.4e8, "88K US+EU5 mCRPC/yr x 50% post-ARPI x 20% x $95K course = $0.84B"),
  "PYXS": (None, "115K US+EU5 HNSCC/yr x 30% 2L+ R/M x 12% x $130K course = $540M"),
  "SION": (None, "75K US+EU5 CF x 90% F508del x 8% switch x $220K/yr = $1.2B"),
  "TNYA": (None, "120K US MYBPC3-HCM x 25% eligible x 2.2%/yr x $1.5M one-time = $1.0B"),
  "VTVT": (4.1e8, "1.5M US T1D x 85% adults x 10% x $4.3K x 75% adherence = $410M"),
}
for r in D:
    t = r.get("ticker")
    if t not in B: continue
    b = B[t]; r["peak_build"] = b
    pk, basis = NEW[t]
    if pk: r["peak_sales"] = pk
    r["peak_basis"] = basis
    r["net_price"] = b["price"]
    r["treated"] = round(b["pool"] * b.get("elig", 1) * b["share"] * b.get("compliance", 1))
    if t == "VTVT" and r.get("val_note"): r["val_note"] = r["val_note"].replace("peak $500M", "peak $410M (1.5M US T1D, 10% share, ~$4.3K net)")
    if t == "SION" and r.get("val_note"): r["val_note"] = r["val_note"].replace("~$200K blended net", "~$220K blended net")
    r["inputs_reviewed"] = "2026-12-19"
json.dump(D, open(p, "w"), ensure_ascii=False); print("pk-g5 peak builds: %d names" % len(B))
