"""Peak validation, Dec 18 2026 (scripts/peak_check.py flags on book, near-book, long and short names).
Each change keeps peak = patients x net price and records a one-line basis. Pools and sources are in
data/indication-pools.json. Judgments, flagged for review; idempotent (sets values, never scales them)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data" / "data.json"
D = json.loads(p.read_text(encoding="utf-8"))
R = {r["ticker"]: r for r in (D if isinstance(D, list) else D.get("rows"))}

# ticker: (peak, treated patients a year, net price, basis, prevalence or None to keep)
FIX = {
    # one-time / acute pools
    "ANNX": (6.9e8, 6000, 115000, "GBS ~18K/yr US+EU+JP; ~11K GBS-DS 3-5; ~55% share x $115K one infusion", 18000),
    "NTLA": (1.5e9, 600, 2500000, "HAE ~15K US+EU; ~600 one-time edits/yr (4% of pool) x ~$2.5M", 15000),
    "BNTC": (4.0e8, 400, 1000000, "OPMD ~8K US+EU; ~400 one-time AAV treatments/yr x ~$1M", 8000),
    # peaks above any supported basis
    "TARS": (2.0e9, 1800000, 1100, "Run-rate ~$780M (Q3 $195M, +64%); ~1.8M courses/yr x $1.1K", None),
    "SYRE": (3.6e9, 60000, 60000, "UC+CD franchise: ~60K pts (~2% adv-therapy IBD) x $60K", None),
    "ARVN": (1.8e9, 60000, 30000, "Disease-modifying PD (Ph1): ~60K pts x $30K (stored $8B broke basis)", 1000000),
    "VCRE": (1.5e9, 30000, 50000, "IPF ~300K US+EU; ~10% share x $50K US/EU blend", 300000),
    "IMTX": (1.4e9, 2500, 550000, "2L+ PRAME+ melanoma ~20K/yr; ~2.5K TCR-T infusions x $550K", 20000),
    "RAPP": (2.0e9, 130000, 15000, "DR focal epilepsy ~1.5M US+EU; ~9% x $15K (ASM pricing)", None),
    "PHAR": (4.5e8, 1000, 450000, "APDS ~2K US+EU+JP incl. kids; ~50% x $450K", 2000),
    "HUMA": (5.0e8, 28000, 18000, "~140K new US dialysis accesses/yr; ~20% ATEV x $18K", 140000),
    "GPCR": (3.0e9, 750000, 4000, "Oral GLP-1: ~0.75M on drug (~1% of treated obesity) x $4K net", None),
    "ALEC": (2.0e9, 67000, 30000, "Early amyloid+ AD (preclinical): ~67K pts x $30K anti-amyloid price", 6000000),
    "ANIK": (2.0e8, 40000, 5000, "Hyalofast US cartilage repair ~40K procedures x $5K (was $922M)", None),
    # approved: peak set from reported sales
    "IMCR": (5.0e8, 1700, 300000, "KIMMTRAK run-rate ~$430M (+10%); ~1.7K pt-yrs x $300K blended", None),
    "EBS": (6.6e8, 16500000, 40, "Product revenue: FY26 guidance $645-675M (NARCAN + biodefense)", None),
    # basis only (peak judged plausible against the pool)
    "LEGN": (4.65e9, 10000, 465000, "Carvykti 2L+ MM ~10K infusions/yr (6% of 160K) x $465K; J&J split", None),
    "ABVX": (6.912e9, 86400, 80000, "UC ~2.4M US+EU; ~86K pts (~4%, ~15% of adv-therapy) x $80K", None),
    "VSTM": (2.5e9, 11000, 220000, "KRAS G12D PDAC/NSCLC/CRC ~90K/yr; ~11K pt-yrs x $220K", 90000),
    "NBTX": (6.0e8, 12000, 50000, "LA HNSCC platinum-ineligible ~30K/yr US+EU; 40% x $50K", 30000),
    "CGEM": (1.5e9, 7500, 200000, "Refractory SLE/RA/Sjogren's ~60K; ~7.5K pts x $200K", 60000),
    "DSGN": (8.75e8, 5000, 175000, "Friedreich ataxia ~15K US+EU; ~33% x $175K", 15000),
}
for t, (peak, pts, price, basis, prev) in FIX.items():
    r = R.get(t)
    if not r: print("missing", t); continue
    r["peak_sales"] = peak; r["treated"] = pts; r["peak_pts"] = pts; r["net_price"] = price
    r["peak_basis"] = basis
    if prev: r["prevalence"] = prev
    r["peak_checked"] = "2026-12-18"
# free text that quoted the old peak
if "HUMA" in R: R["HUMA"]["val_note"] = str(R["HUMA"].get("val_note", "")).replace("our $900M peak", "our $500M peak")
p.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"peak validation: {len(FIX)} names set")
