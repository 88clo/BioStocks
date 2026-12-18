"""Dec 18 2026, from the partial round-3 blind audit (only fixes verifiable from SEC data or our own records):
- RTSN cash $9.2M (pre-IPO) -> $48.1M (10-Q after the Oct 9 IPO; data/balance.json).
- PRME cash $61.2M -> $178.3M (SEC 10-Q, Sep 30 2026). The Nov 2026 $143.7M raise is recorded in our catalysts but its
  share count is unverified, so it is NOT added yet (flagged in cash_note).
- DERM peak $300M -> $240M: legacy brands run at ~$40M a year and falling (Q3 2026 8-K: total $19.0M, Emrosi $9.0M), not $100M.
- XERS mechanism: XP-8121 is once-weekly subcutaneous levothyroxine, not an opioid antagonist.
- TARA modality: TARA-002 is a bacterial (OK-432-class) biologic, not a small molecule.
- CING: call_reason opened with 'Long:' on a Watch call."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
I["RTSN"]["cash"] = 48090083.0; I["RTSN"]["cash_note"] = "10-Q after the Oct 9 2026 IPO ($38.9M net)"
I["PRME"]["cash"] = 178300000.0; I["PRME"]["cash_note"] = "SEC 10-Q Sep 30 2026; Nov 2026 $143.7M raise not yet added (share count unverified)"
I["DERM"]["peak_sales"] = 240e6; I["DERM"]["peak_basis"] = "Emrosi ~$200M at peak + legacy brands ~$40M/yr, falling (Q3 8-K: $19.0M total, $9.0M Emrosi)"
I["XERS"]["moa"] = "Steroidogenesis inhibitor (Recorlev); once-weekly subcutaneous levothyroxine (XP-8121)"
I["TARA"]["modality"] = "Vaccine & microbiome"
s = I["CING"].get("call_reason") or ""
if s.startswith("Long: "): I["CING"]["call_reason"] = s[6:]
for t in ("RTSN", "PRME", "DERM", "XERS", "TARA", "CING"): I[t]["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("audit 3 fixes applied")
