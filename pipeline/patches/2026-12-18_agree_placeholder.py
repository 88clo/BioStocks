"""Dec 18 2026: a reviewer verdict ("Agree.") had been written into call_reason as the whole text on some names (found in the
long/short review). Strip the verdict word; where nothing is left the card falls back to the efficacy line."""
import json, pathlib, re
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p)); n = 0
for r in D:
    s = str(r.get("call_reason") or "")
    if re.match(r"\s*Agree\.?\s*", s):
        r["call_reason"] = re.sub(r"^\s*Agree\.?\s*", "", s); n += 1
json.dump(D, open(p, "w"), ensure_ascii=False); print("agree placeholder stripped:", n)
