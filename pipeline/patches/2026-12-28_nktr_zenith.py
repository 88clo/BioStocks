"""NKTR: ZENITH AA Phase 3 (rezpegaldesleukin, severe-to-very-severe alopecia areata, ~850 pts) started Dec 22 2026.
Source: https://ir.nektar.com/news-releases/news-release-details/nektar-therapeutics-announces-start-phase-3-zenith-aa-study
Marks the schedule row done; next dated event becomes the first AD Ph3 topline (mid-2028). Idempotent."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); r = [x for x in D if x["ticker"] == "NKTR"][0]
for c in r.get("cat_sched") or []:
    if "ZENITH" in (c.get("e") or "") and c.get("st") == "up":
        c.update(st="done", out="ZENITH AA Ph3 started Dec 22 2026 (~850 pts)", dd="2026-12-22",
                 src="https://ir.nektar.com/news-releases/news-release-details/nektar-therapeutics-announces-start-phase-3-zenith-aa-study")
nx = next((c for c in r.get("cat_sched") or [] if c.get("st") == "up"), None)
if nx: r["next_cat"] = {"lab": nx["lab"], "d": nx["d"], "s": nx.get("s", nx["d"]), "e": nx["e"], "k": nx.get("k", 1), "n": 1}; r["nc"] = nx["lab"] + " " + nx["e"]
r["inputs_reviewed"] = "2026-12-28"
json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":")); print("NKTR ZENITH done; next:", r.get("nc"))
