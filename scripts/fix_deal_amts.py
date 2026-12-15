"""Fill missing deal sizes in data/deal-history.json from the cached prospectuses (Dec 15 2026).
Pre-funded-warrant deals price in a three-column table (per share, per pre-funded warrant, total) that deal_history.py
missed before Dec 15; this backfills them without refetching. Idempotent; run after deal_history.py if sizes are missing."""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
P = root / "data/deal-history.json"; d = json.load(open(P))
rx = re.compile(r"(?:public )?offering price(?: per share)?\s*\$\s?([\d.,]+)\s*\$\s?[\d.,]+\s*\$\s?([\d,]{7,}(?:\.\d+)?)", re.I)
n = 0
for x in d["rows"]:
    if x.get("amt") or not x.get("acc"): continue
    f = root / "cache/overhang" / (x["acc"].replace("-", "") + ".json")
    if not f.exists(): continue
    m = rx.search(json.load(open(f))["t"])
    if m and x.get("price") and abs(float(m.group(1).replace(",", "")) - x["price"]) / x["price"] < 0.02:
        x["amt"] = float(m.group(2).replace(",", "")); n += 1
json.dump(d, open(P, "w"), separators=(",", ":"))
print("deal sizes filled:", n)
