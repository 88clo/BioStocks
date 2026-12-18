"""Dec 18 2026 whole-company review (after the blind audit found base businesses unvalued: ACAD, CRSP, KNSA, IRD, MDWD).
Universe sweep, excluding the 30 audited names (fixed separately): every company whose revenue, approved products, royalties
or profit shares were not valued, were double-counted, or whose established product was haircut by launch odds.
Engine support (pipeline/template.html): r.programs kind 'marketed' with royalty:true values a cash-flow stream to us
(p.peak = pre-tax $/yr: a royalty, a profit share, or a base business's operating profit) after tax over p.yrs_left years;
r.rev_other_q takes separately valued products out of the lead's run-rate so they are not counted twice.
Sources: company Q3 2026 releases (IONS Nov 9, XERS Nov 6, AUTL Nov 10, INVA/PLX/OCUL/ANIK/IVVD Q3 10-Qs as stored in our fields)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p))
M = lambda name, peak, note, **k: dict({"name": name, "kind": "marketed", "peak": peak, "pos": k.pop("pos", 1.0), "note": note}, **k)
FIX = {
  # Ionis: product line is DAWNZERA $37M + TRYNGOLZA $9M + ZANVASTRO $2M a quarter; royalties SPINRAZA $69M, WAINUA $7M, other $5M (Q3 2026)
  "IONS": {"programs": [
      M("DAWNZERA (donidalorsen, HAE prophylaxis)", 5.0e8, "Q3 2026 sales $37M (launched Aug 2025); peak $500M judged in a crowded HAE prophylaxis market", pos=0.9),
      M("SPINRAZA royalties (Biogen)", 2.6e8, "Q3 2026 royalty $69M (~$276M/yr), declining as Evrysdi/Zolgensma take share; ~6 years left", royalty=True, yrs_left=6, rev=2.76e8),
      M("WAINUA royalties and US profit share (AstraZeneca)", 8.0e7, "Q3 2026 $7M royalty + $4M joint revenue, growing; ~$80M/yr average to us judged", royalty=True, yrs_left=10, rev=4.4e7),
      M("Other royalties (QALSODY, KYNMOBI and others)", 2.0e7, "Q3 2026 other royalties $5M", royalty=True, yrs_left=5, rev=2.0e7)],
    "rev_other_q": 3.9e7},
  # Xeris: base business is the company today. Q3 2026 revenue $107.2M (+44%): Recorlev $71.5M (+93%), Gvoke $21.7M, Keveyis $13.0M;
  # 2026 guidance $395-405M; 2030 target >$1B. XP-8121 (the stored lead) only starts Phase 3 at YE 2026.
  "XERS": {"programs": [M("Recorlev + Gvoke + Keveyis (base business operating profit)", 2.0e8,
      "2026 revenue $395-405M (+44%), 2030 target >$1B; ~25% operating margin on ~$800M average sales = ~$200M/yr", royalty=True, yrs_left=10, rev=4.0e8)]},
  # Innoviva: GSK respiratory royalties $58.1M in Q3 2026 (~$232M/yr); the stored lead (peak $500M) is the IST hospital products
  "INVA": {"programs": [M("GSK royalties (BREO/ANORO)", 2.3e8, "Q3 2026 royalties $58.1M; declining as generics arrive; ~5 years left", royalty=True, yrs_left=5, rev=2.32e8)]},
  # Autolus: AUCATZYL (adult r/r B-ALL) is approved and growing: Q3 2026 $41.2M (+95%), 2026 at/above $150M; the stored lead is SLE
  "AUTL": {"programs": [M("AUCATZYL (obe-cel, adult r/r B-ALL)", 3.0e8, "Q3 2026 $41.2M (+95%), 2026 guide >=$150M, 57% gross margin; peak $300M judged (~700 treated a year US+EU at ~$450K); 80% odds of reaching it while loss-making", pos=0.8)]},
  # Protalix: Elfabrio/Elelyso supply revenue and royalties from Chiesi/Pfizer, ~$85M a year (TTM)
  "PLX": {"programs": [M("Elfabrio / Elelyso supply and royalties (Chiesi, Pfizer)", 2.5e7, "TTM revenue ~$85M; ~30% operating margin on supply revenue = ~$25M/yr", royalty=True, yrs_left=8, rev=8.5e7)]},
  # Ocular: DEXTENZA ~$52M a year (Q3 2026 $13M), roughly break-even
  "OCUL": {"programs": [M("DEXTENZA (post-op ocular inflammation)", 1.0e7, "~$52M a year of sales at a ~20% contribution margin", royalty=True, yrs_left=8, rev=5.2e7)]},
  # Anika: core HA osteoarthritis-pain business (Monovisc/Orthovisc via DePuy, Cingal ex-US) ~$123M TTM, growing 6-10%; device, not cell therapy
  "ANIK": {"programs": [M("Core HA OA-pain business (Monovisc/Orthovisc, Cingal ex-US)", 1.8e7, "TTM revenue ~$123M at a ~15% operating margin", royalty=True, yrs_left=8, rev=1.23e8)],
           "modality": "Device & other"},
  # Invivyd: PEMGARDA ~$61M TTM ($15M a quarter), to be replaced by VYD2311 (the lead)
  "IVVD": {"programs": [M("PEMGARDA (COVID pre-exposure, immunocompromised)", 2.0e7, "~$60M a year at ~35% contribution, until VYD2311 replaces it", royalty=True, yrs_left=3, rev=6.0e7)]},
  # Alnylam: rev_q ($1,292M in Q3 2026) includes ONPATTRO $19.6M + GIVLAARI $89.5M + OXLUMO $52.5M, which are already valued in the
  # 'Onpattro, Givlaari, Oxlumo and Leqvio royalties' marketed program; take them out of the AMVUTTRA run-rate (Q3 2026 release)
  "ALNY": {"rev_other_q": 1.616e8},
  # Halozyme: the device business valued separately (marketed, $350M) sits inside rev_q (Q3 2026: royalties $341M, product sales $137M)
  "HALO": {"rev_other_q": 8.75e7},
  # Established, growing products haircut by the 50% default launch odds although the run-rate is already >60% of peak
  "TGTX": {"pos_comm": 0.85, "launch_note": "BRIUMVI at a ~$960M run-rate (FY26 guide ~$1B, +~50% y/y) against a $1.4B peak: 85% odds of reaching it"},
  "TVTX": {"pos_comm": 0.85, "launch_note": "FILSPARI at a ~$880M run-rate, IgAN full approval + FSGS approved, growing: 85% odds of reaching the $1.3B peak"},
  "MNKD": {"pos_comm": 0.75, "launch_note": "Afrezza + FUROSCIX + Tyvaso DPI royalties at ~$410M against a $600M peak; revenue +24% in Q3"},
  "EBS": {"pos_comm": 0.9, "launch_note": "The $660M 'peak' is FY26 revenue guidance ($645-675M); the quarterly run-rate is lumpy government timing, not launch risk"},
}
for r in D:
    f = FIX.get(r["ticker"])
    if not f: continue
    if "programs" in f:
        names = {x["name"] for x in f["programs"]}
        r["programs"] = [x for x in (r.get("programs") or []) if x.get("name") not in names] + f["programs"]
    for k in ("rev_other_q", "pos_comm", "modality"):
        if k in f: r[k] = f[k]
    if "launch_note" in f: r["pos_comm_note"] = f["launch_note"]
    r["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("wholeco: %d names" % len(FIX))
