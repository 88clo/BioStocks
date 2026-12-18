"""Dec 18 2026 (W5, health score: inputs behind our calls). Every long/short name outside the blind-audit sample that had no
written peak basis or an open medium consistency flag was re-built from first principles:
  peak = eligible patients (US+EU) x realistic share (one-time therapies: limited by the pool's yearly flow) x net price.
Where the build disagreed with the stored peak by >30% the peak is corrected and the reason is in the basis. Approved launches
get judged launch odds (pos_comm) from the actual trajectory, with the reason appended to val_note. Stale numbers in hand text
are restated. Watch names whose patient pool contradicted their own peak (one-time / small-pool check) have the pool corrected.
Idempotent: sets values, appends notes only once."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
B = 1e9; M = 1e6

# ---- peak bases (and corrections where the build differs by >30%). (peak, net_price, prevalence) None = keep.
BASIS = {
 # long / short names
 "ARTV": (None, None, None, "Cash shell: AlloNK discontinued Oct 27 2026; lead not valued (odds 0), value = net cash"),
 "AVLN": (None, None, None, "IPF+PPF ~140K treated-eligible US+EU5; ~5% on inhaled pirfenidone x ~$150K"),
 "BBTX": (None, None, None, "Mod-severe AD biologic-eligible ~3M US+EU; ~5% (150K) on a long-acting bispecific x $20K"),
 "BDTX": (None, None, None, "Non-classical EGFR NSCLC ~5K/yr US+EU; ~4K pt-yrs (PFS ~15 mo) x $180K"),
 "BHVN": (2.1*B, 70000, 600000, "Graves' failing/relapsing on ATDs ~600K US+EU; ~5% (30K) x $70K. IgAN valued separately"),
 "CTMX": (None, None, 70000, "3L+ mCRC ~70K/yr US+EU; ~30% x 0.7 yr x $150K = $2.2B; 2L expansion to ~$3B"),
 "DMRA": (None, None, 60000, "CALR-mut ET+MF ~60K US+EU; ~25% (15K) x $150K; Incyte's mutCALR antibody is ahead"),
 "DNLI": (0.7*B, 500000, 2500, "MPS II ~2.5K US+EU+JP; ~1.4K on Avlayah (replacing Elaprase) x ~$500K"),
 "EIKN": (None, None, None, "1L NSCLC ~250K/yr US+EU; ~16% (40K) add-on to pembro-chemo x $70K"),
 "GHRS": (None, None, None, "TRD ~5M US+EU; ~2% (100K) on in-clinic inhaled 5-MeO-DMT x $25K (Spravato-like)"),
 "GLSI": (None, None, None, "HLA-A*02 HER2+ adjuvant (residual disease) ~3.5K/yr x $40K = $140M"),
 "HCM":  (0.2*B, 8000, 150000, "China only: 2L ITP + wAIHA ~150K eligible; ~25K x ~$8K (NRDL); no US path yet"),
 "IMMX": (0.5*B, 500000, 3000, "R/R AL amyloidosis ~3K/yr US+EU; ~1K one-time CAR-T x $500K (CAR-T uptake ~30%)"),
 "IMRX": (None, None, None, "1L mPDAC ~60K/yr US+EU; ~9% (5.4K pt-yrs) x $180K"),
 "INBX": (0.25*B, 170000, 4000, "Advanced conventional chondrosarcoma ~1.5K/yr US+EU; ~1 yr on drug x $170K"),
 "KYTX": (0.3*B, 450000, 15000, "SPS ~6K dx US, ~15K US+EU; ~40% refractory; ~650 one-time CAR-T/yr x $450K"),
 "LRMR": (None, None, 15000, "Friedreich ataxia ~15K US+EU; ~12% (1.75K) x $250K, Skyclarys the incumbent"),
 "LYCA": (None, None, None, "IgE-driven food allergy/asthma ~33M US+EU; ~0.5% (150K) x $12K (Xolair-like)"),
 "NGEN": (None, None, None, "Chronic tetraplegia ~150K US+EU; ~3% (4.5K) x $225K course"),
 "PEPG": (None, None, None, "DM1 ~100K US+EU; ~3% (3K) x $400K"),
 "TRAX": (None, None, None, "Diagnosed celiac ~2M US+EU; ~2% refractory/symptomatic (40K) x $60K"),
 "XENE": (None, None, 2000000, "Drug-resistant focal epilepsy ~2M US+EU (1/3 of ~6M); ~84K x $35K"),
 "ZBIO": (None, None, None, "IgG4-RD ~50K US+EU; ~14% (7K) x $150K; Uplizna approved"),
 "ZVRA": (None, None, None, "NPC ~5K US+EU (~2K dx); ~1.75K x $300K; +vEDS (celiprolol) not in lead"),
 "HRMY": (None, None, None, "WAKIX ~$1.0B run-rate + PWS/IH (pitolisant HD/GR) to ~$1.7B before ~2030 generics"),
 "NVAX": (None, None, None, "Matrix-M royalties (Sanofi, Pfizer) + Nuvaxovid share: ~$450M at peak"),
 "NVCT": (None, None, 12000, "PNH ~12K US+EU; ~20% (2.5K) on oral factor B x $400K, vs iptacopan"),
 "PBYI": (None, None, None, "NERLYNX ~$215M flat + alisertib (HR+ BC/SCLC, Ph2) upside to ~$450M"),
 "RIGL": (None, None, None, "Base ~$290M (TAVALISSE/REZLIDHIA/GAVRETO/VEPPANU) + R289 LR-MDS upside to ~$960M"),
 "TLX":  (None, None, None, "Imaging ~$1.0B (Illuccix/Gozellix) + TLX591 mCRPC ~10K pts x $150K"),
 "AMRN": (160*M, None, None, "Genericized, declining: peak = today's ~$160M run-rate (US residual + ex-US VAZKEPA)"),
 "DERM": (None, None, None, "Emrosi rosacea ~$200M at peak + legacy derm ~$100M = $300M"),
 "LXRX": (0.6*B, 25000, None, "Sotagliflozin: INPEFA HF ~$5M/yr; HCM (SONATA Ph3) + T1D upside ~$600M"),
}
# ---- judged launch odds for approved leads (pos_comm, reason)
PC = {
 "ABEO": (0.70, "ZEVASKYN run-rate $54M after ~1 yr, ahead of plan; ~$250M needs ~80 treatments a year"),
 "ALNY": (0.75, "Amvuttra ATTR-CM >$5B run-rate and growing; tafamidis generics and Attruby cap the climb"),
 "ARDX": (0.60, "IBSRELA +23% y/y ($96M Q3); $1.3B needs IBSRELA >$1B plus CIC"),
 "ARWR": (0.55, "Redemplo FCS only ($26M run-rate); sHTG needs mid-2027 approval behind Ionis's Tryngolza"),
 "DERM": (0.45, "Q3 revenue +8% only; Emrosi beat Oracea but rosacea is crowded and genericized"),
 "EBS":  (0.50, "FY26 guide $645-675M, but Q3 fell 52% on OTC NARCAN; recovery to guide is uncertain"),
 "GYRE": (0.50, "China hydronidone launch at NRDL prices; first-in-class but uptake unproven"),
 "HRMY": (0.55, "WAKIX +30% to ~$1.0B run-rate; the rest needs PWS/IH labels before ~2030 generics"),
 "IONS": (0.60, "Tryngolza first sHTG approval (Jun 2026, AP label); Arrowhead follows in 2027"),
 "LXRX": (0.25, "INPEFA sold $1.2M in Q3 2026; upside rests on the SONATA-HCM Ph3 and T1D resubmission"),
 "MIST": (0.30, "CARDAMYST sold <$1M a quarter a year after approval; PRN nasal spray uptake is slow"),
 "NVAX": (0.45, "Royalty run-rate ~$100M; peak needs Sanofi combo vaccines and more Matrix-M licenses"),
 "NVCT": (0.35, "US pre-IND: needs a US Ph3 and a launch against oral iptacopan; China sales small"),
 "PBYI": (0.10, "NERLYNX flat ~$215M; the upside to $450M needs alisertib (Ph2, ~10%)"),
 "PHAT": (0.55, "VOQUEZNA $339M run-rate and growing; payer step-edits behind generic PPIs limit the climb"),
 "RIGL": (0.15, "Base products ~$290M growing; the rest needs R289 (Ph1b LR-MDS)"),
 "TLX":  (0.45, "Imaging +19% with Gozellix; TLX591 ProstACT Part 2 has no readout date"),
 "TVTX": (0.75, "FILSPARI $881M run-rate with IgAN full approval and FSGS; $1.3B is a modest climb"),
 "VSTM": (0.30, "AVMAPKI LGSOC ~$100M; the rest is VS-7375 (Ph1/2, 1L PDAC Ph3 to start) at ~30%"),
}
# ---- watch names: patient pool contradicted the stored peak (pool corrected; peak kept unless noted)
POOL = {
 "IRON": (1000000, "Bitopertin EPP (~15K US+EU) + DISC-0974 anemia (MF, CKD; the larger pool)"),
 "EWTX": (300000, "HCM (obstructive + non-obstructive) ~300K diagnosed US+EU; ~35K x $100K"),
 "FENC": (10000, "Children on cisplatin ~10K/yr US+EU; ~7.5K courses x $20K"),
 "ASND": (150000, "Hypoparathyroidism ~150K US+EU; ~13K on Yorvipath x $150K + TransCon CNP"),
 "RYTM": (40000, "Acquired hypothalamic obesity ~25K + BBS/POMC/LEPR ~10K US+EU; ~15K x $180K"),
 "ROIV": (600000, "Graves' failing/relapsing on ATDs ~600K US+EU (IMVT-1402) + other Roivant assets"),
 "BLTE": (1000000, "Stargardt ~45K + geographic atrophy ~1M US+EU; ~50K mostly GA x $70K"),
 "PTCT": (120000, "PKU ~50K + Huntington's ~70K US+EU; ~15K x $100K"),
 "VALN": (50000000, "Lyme-endemic adults US+EU ~50M at risk; ~3M vaccinated/yr x ~$120 (Valneva share)"),
 "TNGX": (60000, "MTAP-deleted PDAC + NSCLC ~60K treatable/yr US+EU; ~12.5K pt-yrs x $200K"),
 "IDYA": (4000, "Metastatic uveal melanoma ~4K/yr US+EU; ~2.5K pt-yrs x $200K"),
 "PBLS": (30000, "Desmoid tumors ~30K US+EU prevalent; ~7K on therapy x $170K (third entrant)"),
 "SMMT": (60000, "EGFRm NSCLC post-TKI ~30K/yr + 1L squamous upside; ~26K pt-yrs x $160K"),
 "NUVB": (8000, "ROS1+ NSCLC ~8K on therapy US+EU (long PFS); ~4.6K x $175K"),
 "DRTS": (40000, "Recurrent/unresectable cSCC ~40K US+EU; ~15K x $40K"),
 "ELVN": (60000, "2L+ CML ~60K on therapy US+EU; ~23K x $150K"),
 "SVRA": (9000, "aPAP ~5.5K US (claims) + ~3.5K EU; ~3.5K x $130K"),
}
for t, (pk, np_, pv, basis) in BASIS.items():
    r = R.get(t)
    if not r: continue
    if pk is not None: r["peak_sales"] = pk
    if np_ is not None: r["net_price"] = np_
    if pv is not None: r["prevalence"] = pv
    r["peak_basis"] = basis
    if r.get("net_price") and r.get("peak_sales") and (pk is not None or np_ is not None): r["treated"] = round(r["peak_sales"] / r["net_price"])
    r["inputs_reviewed"] = "2026-12-18"
for t, (pc, why) in PC.items():
    r = R.get(t)
    if not r: continue
    r["pos_comm"] = pc; r["pos_comm_why"] = why
    s = f"Launch odds {round(pc*100)}%: {why}."
    vn = r.get("val_note") or ""
    if "Launch odds" not in vn: r["val_note"] = (vn + " " + s).strip()
    r["inputs_reviewed"] = "2026-12-18"
for t, (pv, basis) in POOL.items():
    r = R.get(t)
    if not r: continue
    r["prevalence"] = pv
    if not r.get("peak_basis") or len(str(r["peak_basis"])) > 160 or "patients implied" in str(r["peak_basis"]): r["peak_basis"] = basis
# IMNM: $650K a year is above any desmoid therapy (Ogsiveo ~$350K); pool is prevalent desmoid patients
r = R.get("IMNM")
if r:
    r["net_price"] = 350000; r["prevalence"] = 30000; r["treated"] = round(r["peak_sales"] / 350000)
    r["peak_basis"] = "Desmoid ~30K US+EU; ~1.9K on varegacestat x $350K (Ogsiveo-level price)"
# RARE: the lead's revenue is Crysvita (an antibody, chronic dosing), not a one-time gene therapy; XLH pool ~30K US+EU
r = R.get("RARE")
if r:
    r["modality"] = "Antibody & protein"; r["prevalence"] = 30000
    r["peak_basis"] = "Crysvita XLH/TIO ~30K US+EU + UX111/GTX-102 gene therapies; ~15K x $100K"
# BHVN: the IgAN degrader was folded into the Graves' lead at Phase 3 odds; valued on its own instead
r = R.get("BHVN")
if r:
    pr = [q for q in (r.get("programs") or []) if "BHV-1400" not in str(q.get("name"))]
    pr.append({"name": "BHV-1400 in IgA nephropathy (Phase 1b)", "kind": "pipeline", "peak": 1.0e9, "pos": 0.10, "y": 6, "stage": "Phase 1"})
    r["programs"] = pr
# ---- stale numbers in hand-written text (restated with current facts)
TXT = {
 ("SLS", "pitch"): ("the $3.9B cap is ~8x our $500M peak sales", "the ~$2.5B cap is ~5x our $500M peak sales"),
 ("HUMA", "pitch"): ("the $150M cap is ~0.3x the $540M weighted peak", "the ~$110M cap is ~0.2x our $500M peak"),
 ("TGTX", "pitch"): ("but $8.8B is ~9.7x our $910M peak estimate", "but the ~$9.2B cap is ~6.6x our $1.4B peak estimate"),
 ("COGT", "val_risk"): ("$6.4B cap prices", "A ~$4.9B cap prices"),
 ("ANAB", "pitch"): ("so the $1.4B cap sits well under our $1.5B peak estimate", "so the ~$1.5B cap compares with a ~$2.7B Jemperli product peak on which Anaptys earns an 8-25% royalty"),
 ("PYPD", "pitch"): ("$130M vs $400M peak is the upside", "a ~$76M cap against our $120M peak is the upside"),
 ("PGEN", "pitch"): ("a $1.7B cap is under the $1.8B peak estimate", "a ~$1.8B cap is above our $1.2B peak estimate"),
 ("HRMY", "pitch"): ("$1.1B cash is 54% of the $1.9B cap", "~$470M cash is ~23% of the ~$2.1B cap"),
 ("VRXA", "pitch"): ("is 197.1x its $40M cash", "against ~$2M of cash"),
 ("RTSN", "ol_sum"): ("$13M of cash", "~$9M of cash"),
 ("PDSB", "ol_sum"): ("$15M of cash", "~$26M of cash"),
 ("IMMX", "val_note"): ("55% odds, peak ~$880M.", "55% odds, peak ~$500M (one-time CAR-T, ~1K treated a year)."),
 ("INBX", "val_note"): ("(odds 70%, peak $400M)", "(odds 70%, peak ~$250M: ~1.5K advanced patients a year)"),
}
for (t, k), (a, b) in TXT.items():
    r = R.get(t)
    if r and isinstance(r.get(k), str) and a in r[k]: r[k] = r[k].replace(a, b)
json.dump(D, open(p, "w"), ensure_ascii=False)
print(f"inputs W5: {len(BASIS)} bases, {len(PC)} launch odds, {len(POOL)} pools, {len(TXT)} text fixes")
