"""Peak-sales plausibility check (Dec 18 2026) -> data/peak-flags.json.
Why: the DCF makes peak sales the most important input. The Dec 17 cleanup made patients x price match every peak but
never asked whether that many patients exist (ANNX implied ~90% of hospitalised GBS; NTLA's one-time edits would use up
the US HAE pool in ~4 years; NBTX treated more patients than have the disease). This checks every lead peak against its
patient pool and price range, so a new name or a changed peak is checked automatically in the weekly run.

Rules (per company lead; pipeline programs use therapy-area medians and are not checked):
  pool_share   implied treated patients (peak / net price) > 60% of the eligible pool
  one_time     one-time therapy (gene therapy / editing, non-oncology cell therapy, or 'one-time' in the basis):
               treated a year > 15% of the prevalent pool (the pool runs out in < ~7 years), or > the yearly incidence
               while also drawing > 5% of the prevalent pool a year
  price_range  net price per patient-year outside the category range (data/dcf-assumptions.json 'net_price_range')
  no_price     no net price, so the patient count cannot be checked
  no_basis     peak > $3B with no peak_basis
Acute or once-per-episode drugs (pool kind 'incidence', e.g. GBS) are checked on the yearly pool with the 60% rule.
Pool (Dec 18 2026, shared table): data/indication-pools.json 'indications' - one sourced entry per indication; a company's
entry is r.pool_key (scripts/pool_map.py), else the live match on its indication. pool = us_prevalence + eu5_prevalence
(patients a year for kind 'yearly'); incidence = us_incidence scaled to US+EU5. The per-name 'prevalence' field is no longer
used for the check (it is compared with the table in data/pool-disagreements.json for review). 'tickers' entries
({pool, incidence?, kind?, src, ok?}) are per-company overrides from the Dec 18 peak review and win; 'ok' accepts a flag that
was reviewed by hand (the reason is kept in the output). Net-price range: the entry's class x modality in '_price_ranges'
(fallback: the DCF cost category ranges). pool_missing: no table entry (checked as 'pool_missing', low, in consistency_check).
Run: python3 scripts/peak_check.py   (called by scripts/consistency_check.py)"""
import json, re, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
A = json.load(open(root / "data/dcf-assumptions.json"))
RANGE = {k: v for k, v in A.get("net_price_range", {}).items() if k != "why"}
_P = json.load(open(root / "data/indication-pools.json")) if (root / "data/indication-pools.json").exists() else {}
POOLS = _P.get("tickers") or {}          # per-company overrides from the Dec 18 peak review
IND = _P.get("indications") or {}
PRANGE = {k: v for k, v in (_P.get("_price_ranges") or {}).items() if k != "why"}
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("pool_map", root / "scripts/pool_map.py"); _pm = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_pm)


def pool_entry(r):
    """(key, entry) for a company: r.pool_key if set and known, else the live match on its indication."""
    k = r.get("pool_key") if r.get("pool_key") in IND else _pm.key_for(r)[0]
    return k, (IND.get(k) if k else None)


def mod_group(r):
    m = str(r.get("modality") or "")
    if re.search(r"Cell therapy|Gene therapy", m, re.I): return "cg"
    if re.search(r"Antibody|protein|Bispecific|ADC|Peptide|RNA|Vaccine", m, re.I): return "bio"
    return "sm"


def table_pool(e):
    """(pool, yearly incidence) for US+EU5 from a table entry."""
    us, eu = e.get("us_prevalence") or 0, e.get("eu5_prevalence") or 0
    inc = e.get("us_incidence")
    return us + eu, (inc * (1 + eu / us) if inc and us else inc)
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
    key, e = pool_entry(r)
    tpool, tinc = table_pool(e) if e else (0, None)
    pool = ov.get("pool") or tpool
    inc = ov.get("incidence") or tinc
    yearly = ov.get("kind") == "incidence" or (not ov.get("pool") and e and e.get("kind") == "yearly")
    out = []
    if not e and not ov.get("pool"):
        out.append(("pool_missing", "lead indication not in the shared pool table (data/indication-pools.json)"))
    if not np:
        out.append(("no_price", f"peak {fm(peak)} with no net price"))
    else:
        tr = peak / np
        if e and e.get("class") in PRANGE:
            mg = mod_group(r); lo, hi = PRANGE[e["class"]][mg]; lab = f"{e['class']}/{mg}"
        else:
            lab = cat(r); lo, hi = RANGE.get(lab, [0, 1e12])
        if np < lo or np > hi:
            out.append(("price_range", f"net price ${np:,.0f} outside the {lab} range ${lo:,.0f}-${hi:,.0f}"))
        if one_time(r) and not yearly:
            if pool and tr > 0.15 * pool:
                out.append(("one_time", f"{fn(tr)} one-time treatments a year from a {fn(pool)} pool (~{pool/tr:.0f} yrs to use it up)"))
            if inc and tr > inc and (not pool or tr > 0.05 * pool):   # the backlog of prevalent patients can exceed incidence early on
                out.append(("one_time", f"{fn(tr)} one-time treatments a year > {fn(inc)} new patients a year"))
        elif pool and tr > 0.6 * pool:
            out.append(("pool_share", f"{fn(tr)} treated = {tr/pool:.0%} of a {fn(pool)} {'yearly ' if yearly else ''}pool ({key or 'override'}) x ${np:,.0f}"))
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
        k, e = pool_entry(r)
        row = {"call": r.get("call"), "peak": r.get("peak_sales"), "net_price": r.get("net_price"), "pool_key": k,
               "pool": POOLS.get(r["ticker"], {}).get("pool") or (table_pool(e)[0] if e else None), "category": cat(r),
               "rules": [a for a, _ in f], "detail": "; ".join(b for _, b in f)}
        if ok: row["ok"] = ok; accepted[r["ticker"]] = row
        else: flags[r["ticker"]] = row
    res = {"asof": dt.date.today().isoformat(), "n_checked": sum(1 for r in D if r.get("peak_sales")),
           "n_flags": len(flags), "n_accepted": len(accepted), "flags": flags, "accepted": accepted}
    json.dump(res, open(root / "data/peak-flags.json", "w"), indent=1)
    # stored per-name prevalence vs the shared table, biggest ratio first (for reviewers; not a flag)
    dis = []
    for r in D:
        k, e = pool_entry(r)
        pv = r.get("prevalence")
        if not e or not pv: continue
        tp = table_pool(e)[0]
        if not tp: continue
        ratio = pv / tp
        if ratio > 2 or ratio < .5:
            dis.append({"t": r["ticker"], "call": r.get("call"), "key": k, "stored": pv, "table": tp, "ratio": round(ratio, 3), "_r": ratio,
                        "label": e["label"], "indication": str(r.get("indication") or "")[:80]})
    dis.sort(key=lambda x: -abs(__import__("math").log(x.pop("_r"))))
    json.dump({"asof": res["asof"], "n": len(dis), "rows": dis}, open(root / "data/pool-disagreements.json", "w"), ensure_ascii=False, indent=1)
    return res


if __name__ == "__main__":
    r = run()
    print(f"peak check: {r['n_checked']} checked, {r['n_flags']} flagged, {r['n_accepted']} accepted after review")
    from collections import Counter
    print(Counter(x for v in r["flags"].values() for x in v["rules"]))
