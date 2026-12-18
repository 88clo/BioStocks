"""Dec 18 2026: fixes from blind audit round 2 (data/audit.json, round 2; reviewer files audit2_B*.json).
Each finding was checked against its source; reviewer odds were taken only where the evidence supports them (odds anchored on
stage/area base rates, adjusted for concrete evidence). Idempotent: re-running sets the same values.
Disagreements with the reviewers are noted inline ("not taken")."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pp = root / "data/partners.json"; PT = json.load(open(pp))
TODAY = "2026-12-18"

def setv(t, **kw):
    IX[t].update(kw); IX[t]["inputs_reviewed"] = TODAY

def prog(t, name, **kw):
    r = IX[t]; P = [q for q in (r.get("programs") or []) if not str(q.get("name", "")).startswith(name)]
    P.append(dict(name=name + kw.pop("tail", ""), **kw)); r["programs"] = P

def cat(_tk, _match, **kw):
    for e in IX[_tk].get("cat_sched") or []:
        if _match in str(e.get("e", "")): e.update(kw)

def add_cat(t, e):
    S = IX[t].setdefault("cat_sched", [])
    if not any(x.get("e") == e["e"] for x in S): S.append(e)

# ---- call-changing -----------------------------------------------------------------------------------------------------
# MNPR: Wilson disease is ~1/30,000 (NIDDK): ~10K US + ~15K EU diagnosed, not 1M. ALXN1840 targets neurological Wilson /
# chelator-intolerant patients: ~3.5K on drug x $100K = $350M. Monopar pays Alexion tiered 10-20% royalties (Q3 10-Q).
setv("MNPR", prevalence=25000, peak_sales=350e6,
     peak_basis="Wilson ~25K diagnosed US+EU (NIDDK 1/30K); ~3.5K on ALXN1840 x $100K; pays Alexion 10-20% royalty")
PT["MNPR"] = {"program": "ALXN1840 (tetrathiomolybdate)", "books_sales": "Monopar", "roy_out": 0.15,
              "src": "10-Q Q3 2026 (Nov 2026)", "date": "2026-11-12",
              "why": "Monopar owes Alexion tiered 10-20% royalties on net sales (15% midpoint) plus up to $94M of regulatory/sales milestones (not charged) and a single-digit EU royalty to a third party."}

# SRRK: ISEMBYLD lists at ~$76/mg (drugs.com): 20 mg/kg q4w = ~$19.8K per kg-year, ~$0.45-0.7M list a year across children
# and adults. Net ~$450K. Eligible: ~22K SMN-treated type 2/3 US+EU; ~3.5K on drug = ~$1.6B. Launch odds judged 60% (not
# the reviewer's 0.9-1.0): approved Sep 11 with a modest +1.8-point HFMSE benefit, first-quarter sales $0.6M, and payers will
# test a ~$0.5M add-on; launch uncertainty is real, so it stays well below an established product.
setv("SRRK", net_price=450000, peak_sales=1.6e9, pos_comm=0.6,
     peak_basis="SMA on SMN therapy ~22K US+EU; ~3.5K on apitegromab x ~$450K net (list ~$19.8K/kg-yr)",
     pos_comm_why="Approved Sep 11; +1.8 HFMSE is modest and Q3 sales were $0.6M, so the launch is unproven at a ~$0.5M price",
     call_reason="Approved Sep 11 at ~$0.5M a year list; the SMA add-on is a real orphan market (~22K treated), but +1.8 HFMSE and payer pushback make the launch the question.")

# XENE: azetukalner priced at $35K net was above every branded anti-seizure drug (Xcopri ~$14.5K WAC). Best-in-class efficacy
# may earn a premium: $18K net x ~90K patients = ~$1.6B. MDD program unchanged.
setv("XENE", net_price=18000, peak_sales=1.6e9,
     peak_basis="Drug-resistant focal epilepsy ~2M US+EU; ~90K on azetukalner x $18K net (Xcopri ~$14.5K WAC)",
     val_note="Epilepsy lead: $1.6B peak at 90% (net price $18K, a premium to Xcopri's ~$14.5K WAC for best-in-class seizure reduction). MDD added Dec 17 as a second valued program: $1.5B peak at 50% (one positive pivotal; FDA usually wants two, X-NOVA3 paused pending a Q1 2027 meeting), ~4 years out.")

# VXRT: the oral COVID vaccine licensed to Dynavax (BARDA-funded Ph2b, topline mid-2027) carries the value: $50M opt-in after
# the Ph2b, up to $195M regulatory and $425M sales milestones, low-to-mid-teens royalties. Risk-weighted (~40% Ph2b success,
# ~15% approval) and discounted for timing, about $60M to Vaxart, entered as a risk-weighted stream.
prog("VXRT", "Oral COVID vaccine licensed to Dynavax", kind="marketed", royalty=True, peak=4.7e7, pos=0.3, yrs_left=8,
     tail=" (opt-in $50M, milestones, royalties; risk-weighted)",
     note="Dynavax license: $50M opt-in after the Ph2b (topline mid-2027), up to $195M regulatory + $425M sales milestones, low-mid-teens royalty; ~$60M risk-weighted PV")
setv("VXRT", stage="Phase 1 (norovirus); COVID Ph2b partnered (Dynavax)")

# ENGN: odds 30% -> 50%. Adstiladrin was approved in the same setting on a single-arm 51% CR (~24% at 12 months); detalimogene
# shows 56% any-time CR and ~24% at 12 months, pre-BLA. Not the reviewer's 0.55-0.65: the BLA is not filed and FDA has
# tightened durability expectations as TAR-200/cretostimogene raise the bar. Peak $120M -> $180M (non-viral, no special
# handling; still a small share behind more durable rivals). MOA: IL-12 + RIG-I agonist, not a PD-L1 trap.
setv("ENGN", pos=0.5, peak_sales=180e6,
     moa="Non-viral plasmid encoding IL-12 plus a RIG-I agonist; intravesical; dual immune activation",
     peak_basis="BCG-unresponsive NMIBC CIS ~10K/yr US+EU; ~1.3K treated x $140K (behind TAR-200, cretostimogene)",
     call_reason="Detalimogene matches Adstiladrin's approval bar (56% CR, ~24% at 12 months) in BCG-unresponsive CIS; BLA 1H 2027, but durability trails TAR-200 and cretostimogene.")

# ENTA: the $121M OMERS liability is non-recourse and repaid from the Mavyret royalty, which the model did not value. Mavyret
# royalties ~$63M in FY26, declining slowly; ~$45M/yr average over ~7 years to Enanta (gross; the liability stays as debt).
prog("ENTA", "Mavyret royalties (AbbVie)", kind="marketed", royalty=True, peak=4.5e7, pos=1.0, yrs_left=7,
     note="FY26 royalties ~$63M; 54.5% repays the non-recourse OMERS liability (in debt) until its cap")
setv("ENTA", modality="Small molecule")

# LRMR: 0.75 -> 0.55. BLA submitted Nov 16 on a surrogate (frataxin) with uncontrolled functional data (n=13), anaphylaxis in
# 10 of 43 patients, not yet accepted; accelerated approval on frataxin is supported by FDA dialogue but not assured.
setv("LRMR", pos=0.55,
     ol_sum_hand="The Friedreich ataxia BLA went in Nov 16 on a frataxin surrogate, priced at ~25% odds vs our 55% (anaphylaxis in 10 of 43), and a raise is coming.",
     val_note="Odds 55%: BLA on a frataxin surrogate (FDA-discussed accelerated path), but functional data are uncontrolled (n=13) and 10 of 43 patients had anaphylaxis; acceptance due early 2027.")

# BCAX: 0.20 -> 0.35 (oncology Phase 3 base rate ~35-40%). Single-arm 48-54% ORR vs pembrolizumab's 19% is strong; the
# randomized FORTIFI-HN01 is the test. Head & neck, not lung. Peak $1.1B: ~30K 1L R/M HPV-negative HNSCC a year US+EU, ~25%
# share, ~$180K a year for ~0.8 years.
setv("BCAX", pos=0.35, ta="Cancer solid", peak_sales=1.1e9,
     peak_basis="1L R/M HPV-neg HNSCC ~30K/yr US+EU; ~25% x ~$145K per course (+ pembrolizumab)")

# KRYS: VYJUVEK is an established launch ($127.3M in Q3, +30% y/y, 94% gross margin, profitable): launch odds 0.55 -> 0.85.
# Its judged programs (ophthalmic B-VEC, KB707) are now valued by the engine for judged-multiple names too.
setv("KRYS", pos_comm=0.85,
     pos_comm_why="Q3 $127.3M (+30% y/y), 94% gross margin, profitable: an established launch at ~40% of peak",
     val_note="Sales multiple 4.0x: gene therapy with >90% gross margin and a small specialist field force. Launch odds 85%: Q3 $127.3M (+30% y/y), profitable. Ophthalmic B-VEC and KB707 valued as programs.")

# ZLAB: the China commercial business (~$430M/yr: VYVGART, ZEJULA, NUZYRA, OPTUNE, KarXT launched Jun 2026) was folded into
# zoci's $1.8B "portfolio" peak, so it was worth $0 if zoci fails. Separated: zoci (global DLL3 ADC) $1.5B; China portfolio
# valued as a marketed business at a ~$600M forward run-rate (growing, still loss-making overall). Cash $659.7M at 9/30 + $241.2M
# net Oct 27 PIPE = $900.9M; +11.34M ADS.
r = IX["ZLAB"]
setv("ZLAB", peak_sales=1.5e9, cash=900.9e6,
     peak_basis="Zoci (DLL3 ADC) 1L/2L SCLC ~60K/yr US+EU+China; ~10% x ~$180K; China portfolio valued separately",
     drug="Zocilurtatug pelitecan (zoci) — DLL3 ADC; China commercial portfolio valued separately")
fd = (r.get("inputs") or {}).get("fd_shares_m")
if fd and fd < 120:
    r["inputs"]["fd_shares_m"] = round(fd + 11.34, 3); r["mc"] = r["price"] * r["inputs"]["fd_shares_m"] * 1e6
prog("ZLAB", "China commercial portfolio", kind="marketed", peak=6.0e8, pos=0.85,
     tail=" (VYVGART, ZEJULA, NUZYRA, OPTUNE, KarXT)", note="Q3 2026 product revenue $107.6M (~$430M/yr), KarXT launched Jun 2026")

# GALT: $3.6B peak is >3x too high for a twice-monthly IV infusion in compensated MASH cirrhosis competing with oral Rezdiffra
# (~$47K WAC) and semaglutide. ~25K treated x $35K = ~$0.9B. Debt left as stored (conversion of $105.8M on Jul 31 2026 to
# verify; total liabilities $46.4M).
setv("GALT", peak_sales=9.0e8, net_price=35000,
     peak_basis="MASH cirrhosis w/ portal HTN ~245K US+EU; ~25K on biweekly IV belapectin x $35K (vs oral Rezdiffra)")

# BRVE: 0.25 -> 0.5. Phase 3 in a class with two FDA approvals (mavacamten, aficamten): mechanism risk is low; the question is
# differentiation, which belongs in the peak ($700M, third to market), not the odds. Not the reviewer's 0.55: Phase 3 not read.
setv("BRVE", pos=0.5,
     call_reason="Third cardiac myosin inhibitor, in Phase 3 (LIONHEART-HCM vs metoprolol; China Ph3 topline 1H27); class approvals de-risk the mechanism, but a $3B cap prices a late entrant richly.",
     val_note="Peak $700M (third cardiac myosin inhibitor behind mavacamten and aficamten); odds 50% for a Phase 3 in a validated class.")
cat("BRVE", "2027 BHB-1893 (cardiac myosin) HCM Ph2 data", e="nHCM 52-week OLE data; NOBLEHEART nHCM Ph3 and TRUEHEART Ph2b starts", lab="1H27", s="2027-01-01", d="2027-06-30")

# INO: cash $48.4M (9/30) excluded the Nov 2026 offering (~$80.5M net) and ~$10.9M of warrant exercises; the market cap already
# counts the new shares.
setv("INO", cash=139.8e6, cash_note="9/30 $48.4M + Nov 2026 offering ~$80.5M net + ~$10.9M warrant exercises")

# ASND: the $3B peak covered YORVIPATH + YUVIWEL + SKYTROFA, but Q3 product revenue was EUR366M (+89%; ~$1.7B a year) with
# YORVIPATH alone EUR291M (+103%). Company peak ~$5.5B (YORVIPATH ~$3.5B, YUVIWEL ~$1.2B, SKYTROFA ~$0.5B, EU growth).
# Launch odds 0.75 -> 0.9: the products are established and growing; the residual risk is pace and EU pricing.
setv("ASND", peak_sales=5.5e9, pos_comm=0.9,
     peak_basis="YORVIPATH ~$3.5B (hypopara ~150K US+EU) + YUVIWEL ~$1.2B + SKYTROFA ~$0.5B + EU growth",
     val_note="Peak $5.5B for the three TransCon products (Q3 product revenue EUR366M, +89%). Sales multiple 3.5x: rare-endocrine pricing; high margins at scale. Launch odds 90%: established and growing.")

# DNLI: AVLAYAH Q4 guide $30-32M (about triple Q3) after a Q3 beat: launch odds 0.7 -> 0.85. Zafinofusp alfa (Sanfilippo A)
# met its pivotal primary endpoint Dec 7; it WAS valued ($400M peak at 65%; the reviewer misread the pipeline column), but the
# peak is low: MPS IIIA ~2,500 US+EU+JP, ~1,200 treated x ~$500K = $600M. The $209.7M revenue-participation (synthetic
# royalty) liability on AVLAYAH is debt-like and was missing.
setv("DNLI", pos_comm=0.85, debt=209.7e6,
     pos_comm_why="Q3 $17.8M beat its $10-12M guide; Q4 guided $30-32M",
     debt_note="Revenue-participation right liability (synthetic royalty on AVLAYAH), $209.7M at 9/30/26 (Q3 release)",
     val_note="Launch odds 85%: AVLAYAH beat Q3 guidance and guides Q4 to $30-32M. Zafinofusp alfa (Sanfilippo A) valued at $600M peak, 65%. Debt includes the $209.7M AVLAYAH revenue-participation liability.")
prog("DNLI", "Zafinofusp alfa, Sanfilippo A", kind="pipeline", peak=6.0e8, pos=0.65, y=2,
     tail=" (pivotal Ph1/2 met primary Dec 2026; accelerated-approval BLA 2027)")

# NBTX: J&J pays development/regulatory/sales milestones (~$1.77B for the first two indications, ~$650M optional). Counted at
# half of the first-indication amount (~$885M, PV on approval) as most are sales-based and long-dated. NANORAY-312 primary
# completion is estimated Q4 2028: no dated 2027 binary.
PT["NBTX"]["milestones"] = 8.85e8
PT["NBTX"]["why"] = PT["NBTX"]["why"].split(" Milestones:")[0] + " Milestones: ~$1.77B dev/regulatory/sales milestones for H&N + stage 3 NSCLC (plus ~$650M optional); counted at half (~$885M) since most are sales-based and long-dated (Dec 18 2026 audit)."
setv("NBTX")
cat("NBTX", "NANORAY-312 Ph3 -- FDA-cleared protocol amendment", lab="4Q28", t="4Q28", s="2028-10-01", d="2028-12-31",
    e="NANORAY-312 Ph3 final analysis (primary completion est. Q4 2028, after the FDA-cleared amendment)")
cat("NBTX", "NBTXR3 NANORAY-312 Ph3 progress", s="2028-10-01", d="2028-12-31", lab="4Q28")
IX["NBTX"]["catalyst"] = "NANORAY-312 Ph3 final analysis, primary completion est. Q4 2028"

# ---- material ----------------------------------------------------------------------------------------------------------
setv("RGNX", cash=290e6, cash_note="9/30 $251.0M + $39.0M Sarepta settlement received Oct 2026")
# IRON: bitopertin and DISC-0974 were blended at one 0.75. Bitopertin EPP alone: ~15K US+EU, ~45% x ~$120K net = ~$0.8B at
# 0.85 after APOLLO met both co-primaries. DISC-0974 (MF / CKD anemia, Phase 2) as its own program. Cash adds the Oct offering.
setv("IRON", peak_sales=8.0e8, pos=0.85, modality="Small molecule", net_price=220000, prevalence=15000,
     drug="Bitopertin (EPP) — oral GlyT1 inhibitor; DISC-0974 (anemia) valued separately",
     peak_basis="EPP ~15K diagnosed US+EU; ~3.6K treated x ~$220K net = ~$0.8B (bitopertin only)",
     cash=1168.7e6, cash_note="9/30 $682.8M + ~$485.9M net Oct 2026 offering")
prog("IRON", "DISC-0974 (anti-hemojuvelin, anemia of MF/CKD)", kind="pipeline", peak=1.2e9, pos=0.2, y=4, stage="Phase 2")
setv("BCRX", modality="Small molecule")
setv("FBIO", pos_comm_why="Holding company: ZYCUBO launch plus Journey Medical; 30% odds of reaching the $150M peak at a holdco discount")
PT["NVCT"] = {"program": "NXP100 (ciprocopan, from Haisco)", "books_sales": "Nuvectis", "roy_out": 0.1,
              "src": "Nuvectis license announcement with Haisco (biospace)", "date": "2026-12-18",
              "why": "Nuvectis owes Haisco tiered royalties on ex-China net sales (rate undisclosed; 10% assumed) plus up to $1.421B development/regulatory/commercial milestones (not charged)."}
setv("NVCT")
setv("KMDA", modality="Antibody & protein")
setv("MAZE", prevalence=250000,
     peak_basis="AMKD ~250K US+EU (Vertex); ~12.5K on MZE829 x $120K = $1.5B (top of range)")
prog("MAZE", "MZE782 (SLC6A19; PKU, CKD)", kind="pipeline", peak=8.0e8, pos=0.12, y=5, stage="Phase 2")
setv("OCUL", call_reason="Long: AXPAXLI beat aflibercept on maintained vision in SOL-1 (74.1% vs 55.8% at week 36, p=0.0006), the first superiority win over an approved anti-VEGF in wet AMD.")
cat("OCUL", "SOL-R confirmatory Ph3", lab="1Q28", t="1Q28", s="2028-01-01", d="2028-03-31", e="SOL-R confirmatory Ph3 topline (primary moved to week 40)")
setv("OVID", net_price=40000)
setv("BLSM", peak_sales=8.0e8,
     peak_basis="EGFR C797S post-osimertinib ~5K/yr US+EU; ~4.4K-patient-years x $180K (atypical/naive not valued)",
     call_reason="BH-30643 targets the EGFR C797S resistance niche after osimertinib (SOLARA-2 pivotal starts Q1 2027); value rests on single-arm Ph1 durability.")
cat("ZURA", "TibuSURE Ph2 SSc topline", lab="1H27", t="1H27", s="2027-01-01", d="2027-06-30", e="TibuSURE Ph2 SSc topline (1H 2027)")
add_cat("ZURA", {"t": "4Q28", "e": "NEXUS-PMR Ph2 data", "s": "2028-10-01", "d": "2028-12-31", "lab": "4Q28", "p": 1, "st": "up"})
setv("ZURA")

json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(PT, open(pp, "w"), ensure_ascii=False, indent=1)
print("round-2 audit fixes applied")
