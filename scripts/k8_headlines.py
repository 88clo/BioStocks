"""Merge plain-English 8-K headlines (data/8k-headlines.json, keyed by filing URL) into data/8k.json.

Each entry: {"h": headline in plain English, "w": 3 = can move the thesis (data, approval, M&A, financing),
2 = notable, 1 = routine}. Filings without an entry get a plain fallback from their item codes in the dashboard.
Weekly: after scan_8k.py, write entries for new filings on names we hold or have a call on, then rerun this.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
k = json.load(open(root / "data/8k.json"))
hp = root / "data/8k-headlines.json"
H = json.load(open(hp)) if hp.exists() else {}
n = 0
for r in k.get("rows", []):
    e = H.get(r.get("url"))
    if e:
        r["plain"], r["imp"] = e["h"], e.get("w", 2); n += 1
    else:
        r.pop("plain", None); r.pop("imp", None)
json.dump(k, open(root / "data/8k.json", "w"), separators=(",", ":"))
missing = [r["t"] for r in k.get("rows", []) if "plain" not in r and r.get("news")]
print(f"8-K headlines: {n} of {len(k.get('rows', []))} filings; news filings without one: {len(missing)} {missing[:15]}")
