"""Dec 18 2026, after wave 2: prose quoting the lead's old peak; INCY stage note. Text only."""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
def sub(t, k, a, b):
    s = I[t].get(k)
    if isinstance(s, str) and a in s: I[t][k] = s.replace(a, b)
sub("SMMT", "pitch", "our $4.2B peak", "our {peak} peak (1L squamous NSCLC)")
sub("TGTX", "pitch", "our $1.4B peak estimate", "our {peak} peak estimate")
sub("NTHI", "pitch", "the $40M peak estimate", "the {peak} peak estimate")
for k in ("call_reason",):
    sub("RZLT", k, "~$300M peak across both", "a {peak} tumor-HI peak plus a $150M congenital-HI program")
json.dump(D, open(p, "w"), ensure_ascii=False)
tp = root / "data/theses.json"; T = json.load(open(tp)); h = T["theses"].get("RZLT") or {}
if "~$300M peak across both" in (h.get("th_view") or ""):
    h["th_view"] = h["th_view"].replace("FDA invited a congenital-HI BLA", "FDA recommended a pre-BLA meeting for congenital HI").replace("~$300M peak across both", "a $150M tumor-HI peak plus a $150M congenital-HI program")
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("text after wave 2 fixed")
