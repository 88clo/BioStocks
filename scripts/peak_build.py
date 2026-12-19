"""Peak-sales arithmetic, shown on every company card (Dec 19 2026, after the ANNX GBS question).

Every lead's peak should be reproducible from four numbers a PM can check in ten seconds:
    peak = pool  x  eligible share  x  treated share at peak  x  net price per patient-year (or per course)  [x compliance]
Structured input r.peak_build (hand-researched, each number with its source):
    {"pool": 9500, "pool_what": "GBS cases a year, US+EU5", "pool_src": "<url>",
     "elig": 0.65, "elig_what": "severe (GBS-DS >= 3)", "elig_src": "<url or 'judged: ...'>",
     "share": 0.55, "share_why": "first targeted therapy vs IVIg; ...",
     "price": 115000, "per": "course" | "year", "price_what": "one infusion; IVIg course ~$40K", "price_src": "<url or 'judged: comparator ... (url)'>",
     "compliance": 1.0, "region": "US+EU5", "note": "..."}
Writes r.peak_math = {calc, ok, gap, status, text, sources[]}. status 'sourced' needs a pool source and a price source;
'derived' means the arithmetic was reconstructed from the pool table and our net price only (to be researched).
ok = the arithmetic reproduces our stored peak within 15%. Run before the build (weekly/daily)."""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
D = json.load(open(root / "data/data.json"))
PT = json.load(open(root / "data/indication-pools.json")); IND = PT.get("indications", {})
def short(x, n=48):
    x = re.sub(r"\s*\([^)]*\)", "", str(x or "")).strip(" ,;")
    return x if len(x) <= n else x[:n].rsplit(" ", 1)[0].rstrip(",;") + "…"
def k(v): return f"{v/1e6:.1f}M" if v >= 1e6 else (f"{v/1e3:.0f}K" if v >= 1e4 else (f"{v/1e3:.1f}K" if v >= 1e3 else f"{v:,.0f}"))
def usd(v): return f"${v/1e9:.1f}B" if v >= 1e9 else (f"${v/1e6:.0f}M" if v >= 1e6 else f"${v/1e3:.0f}K" if v >= 1e3 else f"${v:,.0f}")
n = {"sourced": 0, "derived": 0, "none": 0, "off": 0}
for r in D:
    pk = r.get("peak_sales"); B = r.get("peak_build")
    if not isinstance(pk, (int, float)) or pk <= 0: r.pop("peak_math", None); n["none"] += 1; continue
    if isinstance(B, dict) and B.get("skip"):
        r["peak_math"] = {"status": "skip", "ok": True, "text": "no single-lead arithmetic: " + str(B["skip"])[:140], "sources": [], "judged": []}
        n["skip"] = n.get("skip", 0) + 1; continue
    if isinstance(B, dict) and B.get("pool") and B.get("price"):
        elig = B.get("elig") or 1.0; share = B.get("share") or 1.0; comp = B.get("compliance") or 1.0
        calc = B["pool"] * elig * share * B["price"] * comp
        r["treated"] = round(B["pool"] * elig * share * comp); r["net_price"] = B["price"]  # one source of truth for the card fields
        parts = [f"{k(B['pool'])} {short(B.get('pool_what','patients'), 56)}"]
        if elig < 1: parts.append(f"{elig:.0%} {short(B.get('elig_what','eligible'), 40)}")
        parts.append((f"{share:.1%}" if share < 0.1 else f"{share:.0%}") + " share")
        parts.append(f"{usd(B['price'])}/{'course' if B.get('per')=='course' else 'yr'} net")
        if comp < 1: parts.append(f"{comp:.0%} compliance")
        src = [x for x in (B.get("pool_src"), B.get("elig_src"), B.get("price_src")) if x]
        jg = lambda x: (not x) or str(x).lower().startswith("judged")
        judged = [w for w, f in (("pool", "pool_src"), ("price", "price_src")) if jg(B.get(f))]
        status = "sourced" if "pool" not in judged and B.get("price_src") else "partial"
    else:
        pool_key = r.get("pool_key_fixed") or r.get("pool_key"); P = IND.get(pool_key) if pool_key else None
        price = r.get("net_price")
        if not (P and price): r["peak_math"] = {"status": "none", "text": "no arithmetic on file", "ok": False}; n["none"] += 1; continue
        pool = (P.get("us_prevalence") or 0) + (P.get("eu5_prevalence") or 0)
        if P.get("kind") == "yearly" and P.get("us_incidence"): pool = P["us_incidence"] * (1 + (P.get("eu5_prevalence") or 0) / max(1, P.get("us_prevalence") or 1))
        share = pk / (pool * price) if pool and price else None
        calc = pk; elig = 1.0; comp = 1.0
        parts = [f"{k(pool)} {P.get('label','patients')} (US+EU5{', a year' if P.get('kind')=='yearly' else ''})", ((f"{share:.1%}" if share < 0.1 else f"{share:.0%}") + " implied share") if share else "?", f"{usd(price)}/yr net"]
        src = [P.get("src")] if P.get("src") else []; status = "derived"; judged = ["pool", "price"]
    gap = calc / pk - 1
    ok = abs(gap) <= 0.15
    text = " × ".join(parts) + f" = {usd(calc)}" + ("" if ok else f" (we use {usd(pk)})")
    r["peak_math"] = {"calc": round(calc), "ok": ok, "gap": round(gap, 3), "status": status, "text": text, "sources": src,
                      "share": (B or {}).get("share") if status != "derived" else share, "note": (B or {}).get("note"), "judged": judged}
    n[status] = n.get(status, 0) + 1; n["off"] += (not ok)
json.dump(D, open(root / "data/data.json", "w"), ensure_ascii=False)
print("peak math:", n)
