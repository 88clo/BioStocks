"""Dec 18 2026 (framework v4 switch). With real royalty terms (data/partners.json) ANAB's value depends on Jemperli's product
peak, and the stored $1.5B was ~today's run-rate ($1.46B), not a peak: GSK guides Jemperli to more than $2.7B. The short it
produced was an input error, so the peak is set to GSK's guidance. The thesis text in data/theses.json stays as written."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p))
for r in D:
    if r["ticker"] == "ANAB":
        r["peak_sales"] = 2.7e9
        r["peak_basis"] = "Jemperli product peak per GSK guidance (>$2.7B); ANAB earns tiered 8-25% royalty"
        r["inputs_reviewed"] = "2026-12-18"
json.dump(D, open(p, "w"), ensure_ascii=False); print("ANAB peak set to $2.7B")
