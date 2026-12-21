"""Map every company's lead indication (and its judged programs) to one entry of the shared patient-pool table
(data/indication-pools.json 'indications'), Dec 18 2026.

Match order: the table's own order (specific entries are listed before general ones, e.g. 'MASH cirrhosis' before 'MASH',
'PIK3CA' before 'HR+/HER2-'), tried first on the lead clause of r.indication (text before the first comma, then before the first ';'), then on the whole
indication (r.indgroup only when there is no indication). Aliases are case-insensitive. A hand-set r.pool_key_fixed (a key) wins. Programs: matched on their own name text.
Writes data/pool-map.json ({ticker: {key, how, text}}, programs, unmapped) - the patch pipeline/patches/2026-12-18_pool_keys.py
copies the keys into data.json (r.pool_key, r.programs[i].pool_key), so the map is reviewable before it is applied.
Run: python3 scripts/pool_map.py [--apply]   (--apply writes the keys into data/data.json directly; used by the patch)"""
import json, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
P = json.load(open(root / "data/indication-pools.json"))
IND = P.get("indications", {})
# Dec 21 2026: entries with a blank alias are only for r.pool_key_fixed; a blank pattern matches everything (it put a gastric-cancer
# pool on ~170 programs and removed their rare-disease odds uplift)
RX = [(k, re.compile(v["aliases"], re.I)) for k, v in IND.items() if str(v.get("aliases") or "").strip()]
SKIP_TA = ("Acquired / Inactive", "Acquired")


def match(text):
    """The first table entry (specific entries are listed before general ones) whose alias matches the text."""
    if not text: return None
    for k, rx in RX:
        if rx.search(text): return k
    return None


def key_for(r):
    if r.get("pool_key_fixed") in IND: return r["pool_key_fixed"], "fixed"
    ind = str(r.get("indication") or "")
    # indgroup only when there is no indication text (a stale indgroup mislabels pivoted companies, e.g. KMDA)
    lead = re.split(r";|\s\+\s|\(lead|\(\+", ind)[0]
    tries = (("lead", re.split(r",", lead)[0]), ("lead", lead), ("indication", ind)) if ind.strip() else (("indgroup", str(r.get("indgroup") or "")),)
    for how, txt in tries:
        k = match(txt)
        if k: return k, how
    return None, None


def run(apply=False):
    D = json.load(open(root / "data/data.json"))
    M, PR, un = {}, {}, {}
    for r in D:
        if r.get("ta") in SKIP_TA: continue
        k, how = key_for(r)
        if k: M[r["ticker"]] = {"key": k, "how": how, "text": str(r.get("indication") or "")[:90]}
        else: un[r["ticker"]] = str(r.get("indication") or r.get("indgroup") or "")[:90]
        for i, p in enumerate(r.get("programs") or []):
            pk = match(str(p.get("name") or ""))
            if pk: PR.setdefault(r["ticker"], {})[i] = {"name": str(p.get("name"))[:60], "key": pk}
        if apply:
            if k: r["pool_key"] = k
            for i, p in enumerate(r.get("programs") or []):
                pk = (PR.get(r["ticker"]) or {}).get(i)
                if pk: p["pool_key"] = pk["key"]
    out = {"n": len(M) + len(un), "mapped": len(M), "unmapped": un, "map": M, "programs": PR}
    json.dump(out, open(root / "data/pool-map.json", "w"), ensure_ascii=False, indent=1)
    if apply: json.dump(D, open(root / "data/data.json", "w"), ensure_ascii=False)
    return out


if __name__ == "__main__":
    o = run("--apply" in sys.argv)
    print(f"pool map: {o['mapped']} of {o['n']} companies mapped; {sum(len(v) for v in o['programs'].values())} programs; unmapped: {', '.join(o['unmapped'])}")
