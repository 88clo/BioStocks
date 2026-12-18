"""Peak-sales plausibility check (Dec 18 2026) -> data/peak-flags.json.
Why: the DCF makes peak sales the most important input. The Dec 17 cleanup made patients x price match every peak but
never asked whether that many patients exist (ANNX implied ~90% of hospitalised GBS; NTLA's one-time edits would use up
the US HAE pool in ~4 years; NBTX treated more patients than have the disease). This checks every lead peak against its
patient pool and price range, so a new name or a changed peak is checked automatically in the weekly run.

Rules (per company lead; pipeline programs use therapy-area medians and are not checked):
  pool_share   implied treated patients (peak / net price) > 60% of the eligible pool
  one_time     one-time therapy (gene therapy / editing, non-oncology cell therapy, or 'one-time' in the basis):
               treated a year > 15% of the prevalent pool (the pool runs out in < ~7 years) or > the yearly incidence
  price_range  net price per patient-year outside the category range (data/dcf-assumptions.json 'net_price_range')
  no_price     no net price, so the patient count cannot be checked
  no_basis     peak > $3B with no peak_basis
Acute or once-per-episode drugs (pool kind 'incidence', e.g. GBS) are checked on the yearly pool with the 60% rule.
Pool: data/indication-pools.json overrides data.json 'prevalence' per ticker ({pool, incidence?, src, note}); an entry
with 'ok' accepts a flag that was reviewed by hand (the reason is kept in the output).
Run: python3 scripts/peak_check.py   (called by scripts/consistency_check.py)"""
import json, re, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
A = json.load(open(root / "data/dcf-assumptions.json"))
RANGE = {k: v for k, v in A.get("net_price_range", {}).items() if k != "why"}
POOLS = json.load(open(root / "data/indication-pools.json")) if (root / "data/indication-pools.json").exists() else {}
POOLS = {k: v for k, v in POOLS.items() if not k.startswith("_")}
ONC = re.compile(r"\bCancer|Oncolog|\bHeme\b|Blood cancer|tumou?r|lymphoma|leukemi|myeloma|melanoma|carcinoma", re.I)


def cat(r):
    """Same mapping as dcfCat() in pipeline/template.html."""
    m = str(r.get("modality") or ""); ta = f"{r.get('ta') or ''} {r.get('indgroup') or ''}"
    pv, np = r.get("prevalence") or 0, r.get("net_price") or 0
    if re.search(r"Cell therapy|Gene therapy", m, re.I): return "cellgene"
    if ONC.search(ta): return "oncology"
    if re.search(r"Vaccine|microbiome", m, re.I): return "vaccine"
    if (0 < pv < 2e5) or np >= 1e5: return "orphan"
    if pv > 2e6 or (0 < np < 15e3): return "primary"
    return "specialty"


def one_time(r):
    m = str(r.get("modality") or ""); ta = f"{r.get('ta') or ''} {r.get('indgroup') or ''}"
    if re.search(r"Gene therapy", m, re.I): return True
    if re.search(r"Cell therapy", m, re.I) and not ONC.search(ta): return True
    return bool(re.search(r"one-time|single[- ]dose|single infusion", str(r.get("peak_basis") or ""), re.I)) and not ONC.search(ta)


def fm(x): return f"${x/1e9:.1f}B" if x >= 1e9 else f"${x/1e6:.0f}M"
def fn(x): return f"{x/1e6:.1f}M" if x >= 1e6 else (f"{x/1e3:.0f}K" if x >= 1e3 else f"{x:.0f}")


def check(r):
    peak, np = r.get("peak_sales") or 0, r.get("net_price") or 0
    if not peak: return []
    ov = POOLS.get(r["ticker"], {})
    pool = ov.get("pool") or r.get("prevalence") or 0
    inc = ov.get("incidence")
    out = []
    if not np:
        out.append(("no_price", f"peak {fm(peak)} with no net price"))
    else:
        tr = peak / np
        k = cat(r); lo, hi = RANGE.get(k, [0, 1e12])
        if np < lo or np > hi:
            out.append(("price_range", f"net price ${np:,.0f} outside the {k} range ${lo:,.0f}-${hi:,.0f}"))
        if one_time(r) and ov.get("kind") != "incidence":
            if pool and tr > 0.15 * pool:
                out.append(("one_time", f"{fn(tr)} one-time treatments a year from a {fn(pool)} pool (~{pool/tr:.0f} yrs to use it up)"))
            if inc and tr > inc:
                out.append(("one_time", f"{fn(tr)} one-time treatments a year > {fn(inc)} new patients a year"))
        elif pool and tr > 0.6 * pool:
            out.append(("pool_share", f"{fn(tr)} treated = {tr/pool:.0%} of a {fn(pool)} pool x ${np:,.0f}"))
    if peak > 3e9 and not r.get("peak_basis"):
        out.append(("no_basis", f"peak {fm(peak)} with no recorded basis"))
    return out


def run():
    D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") not in ("Acquired / Inactive", "Acquired")]
    flags, accepted = {}, {}
    for r in D:
        f = check(r)
        if not f: continue
        ok = POOLS.get(r["ticker"], {}).get("ok")
        row = {"call": r.get("call"), "peak": r.get("peak_sales"), "net_price": r.get("net_price"),
               "pool": POOLS.get(r["ticker"], {}).get("pool") or r.get("prevalence"), "category": cat(r),
               "rules": [a for a, _ in f], "detail": "; ".join(b for _, b in f)}
        if ok: row["ok"] = ok; accepted[r["ticker"]] = row
        else: flags[r["ticker"]] = row
    res = {"asof": dt.date.today().isoformat(), "n_checked": sum(1 for r in D if r.get("peak_sales")),
           "n_flags": len(flags), "n_accepted": len(accepted), "flags": flags, "accepted": accepted}
    json.dump(res, open(root / "data/peak-flags.json", "w"), indent=1)
    return res


if __name__ == "__main__":
    r = run()
    print(f"peak check: {r['n_checked']} checked, {r['n_flags']} flagged, {r['n_accepted']} accepted after review")
    from collections import Counter
    print(Counter(x for v in r["flags"].values() for x in v["rules"]))
