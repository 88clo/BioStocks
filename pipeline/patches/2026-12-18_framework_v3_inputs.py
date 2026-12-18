"""Framework v3 input fixes, Dec 18 2026.
TGTX: our peak ($910M = 13K treated x $70K) was below today's run-rate (Q3 US BRIUMVI $232.6M, +52% y/y; FY26 revenue
guidance raised to ~$1B). A peak below current sales makes the DCF value a shrinking product. Set to $1.4B (~20K treated x
$70K): still growing ~50% a year with a subQ follow-on, before ocrelizumab biosimilars. Judgment, flagged for review.
ALNY was checked and NOT changed: the price feed has $171.22 (the stock fell from ~$454 in Nov 2025), so the $22.9B cap is
right."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data" / "data.json"
D = json.loads(p.read_text(encoding="utf-8"))
R = D if isinstance(D, list) else D.get("rows")
r = [x for x in R if x.get("ticker") == "TGTX"][0]
r["peak_sales"] = 1.4e9
r["treated"] = 20000
r["peak_basis"] = "~20K US MS patients on BRIUMVI at peak x ~$70K net = $1.4B. FY26 guidance ~$1B (+~50% y/y), so the old $910M sat below the run-rate (Dec 18 2026; judgment, review)."
r["inp_review"] = "Peak raised to $1.4B from $910M (it sat below the run-rate) on Dec 18 2026; re-judge on the next quarter."
p.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("TGTX peak updated")
