"""Odds framework (Dec 18 2026): probability of approval from base rates and recorded evidence -> data/data.json.

For every not-yet-approved lead (and every judged program in r.programs) the framework computes
    pos_fw = odds^-1( base_odds x structural adjustments x product of evidence likelihood ratios )
  - base: the transitions still ahead from the program's CURRENT stage, for its therapy area
    (BIO/Informa/QLS 2011-2020; data/odds-framework.json);
  - structural: modality and rare disease, each (odds ratio)^0.5 and clamped (see the file);
  - evidence: r.odds_ev = [{"f": factor, "lr": optional, "why": "...", "src": "URL"}], factors from the closed catalog.
Writes r.pos_base (every unapproved lead: the base + structural value, no evidence), and for names with odds_ev:
r.pos_fw and r.pos_chain (human-readable). If odds_ev is present and r.pos_override_why is absent, r.pos := pos_fw, so
the framework is the source of truth; an override must carry a written reason. Same for programs (p.odds_ev, p.pos,
p.pos_override_why, p.stage). Approved leads are skipped: launch odds (pos_comm) stay judged with pos_comm_why.
Run before the build (weekly.py, daily.py). `python3 scripts/odds_framework.py --dry T1 T2` prints chains without writing."""
import json, math, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parents[1]
FW = json.load(open(root / "data/odds-framework.json"))

def stage_key(s):
    s = str(s or "")
    if re.match(r"\s*(Approved|Commercial|Royalty)", s, re.I): return "approved"
    if re.match(r"\s*(Filed|Rolling BLA|NDA|BLA|MAA)", s, re.I) or re.search(r"\b(NDA|BLA|MAA)\s+(submitted|filed|accepted)", s, re.I): return "filed"
    if re.search(r"Pre-Phase\s*3", s, re.I): return "p2"
    if re.search(r"Phase\s*2b?\s*/\s*3", s, re.I): return "p23"
    if re.search(r"Phase\s*3|Pivotal", s, re.I): return "p3"
    if re.search(r"Phase\s*1\s*/\s*2", s, re.I): return "p12"
    if re.search(r"Phase\s*2", s, re.I): return "p2"
    if re.search(r"Phase\s*1", s, re.I): return "p1"
    if re.search(r"Preclinical|IND", s, re.I): return "preclinical"
    return None

def area_of(ta):
    for rx, a in FW["area_map"]["rules"]:
        if re.search(rx, str(ta or ""), re.I): return a
    return FW["area_map"]["default"]

def modality_of(m, drug="", area=None):
    """Dec 18 2026 (round-5 audit): the cell-therapy uplift comes from oncology CAR-T approvals, so it applies only to
    CAR-T/TCR/TIL programs in oncology (other cell therapies: neutral); 'Antibody & protein' uses the mAb row only for
    antibodies; fusion proteins, enzymes, -cept/-ase drugs and other proteins use the protein row."""
    d = str(drug or "")
    for rx, k in FW["modality_map"]:
        if re.search(rx, str(m or ""), re.I):
            if k == "sirna|antisense": return "antisense" if re.search(r"antisense|\bASO\b|oligonucleotide", d, re.I) else "sirna"
            if k == "cell_therapy":
                return k if area == "Oncology" and re.search(r"CAR[- ]?T|\bCAR\b|TCR|\bTIL\b|tumou?r[- ]infiltrating|\w+leucel\b|\w+cabtagene", d, re.I) else None
            # 2022+ INN antibody stems (-bart, -tug, -mig, -bant, -ment) count as antibodies
            if k == "mab" and not (re.search(r"\w+(?:mab|bart|tug|mig|bant|ment)\b|\bmabs?\b|antibod|bispecific|nanobod|\bIgG", d, re.I) or re.search(r"\banti-[A-Z0-9\u0370-\u03ff]", d)) and re.search(r"fusion|\w+cept\b|\w+ase\b|enzyme|\bFc\b|Fc-|protein|peptide|hormone|cytokine|interleukin|\bIL-\d", d, re.I):
                return "protein"
            return k
    return None

POOLS = {}
try: POOLS = json.load(open(root / "data/indication-pools.json")).get("indications", {})
except Exception: pass
SUBSET = re.compile(r"refractory|relapsed|resistant|uncontrolled|difficult|_refr|_r/?r\b|post-|second-line|2L|3L", re.I)
def rare_of(pool_key, prevalence, allow_fallback=False):
    """Rare-disease uplift (Dec 18 2026): only when the pool table marks the indication rare - class rare/ultra, chronic,
    US prevalence < 200K, and not a refractory/later-line subset of a common disease. Acute yearly pools (bacteremia,
    transplant) never qualify. Programs without a pool key fall back to their own prevalence field."""
    E = POOLS.get(pool_key) if pool_key else None
    if E:
        return (E.get("class") in ("rare", "ultra") and E.get("kind") == "chronic" and (E.get("us_prevalence") or 1e9) < FW["rare"]["prevalence_below"]
                and not SUBSET.search(str(pool_key) + " " + str(E.get("label") or "")))
    return allow_fallback and isinstance(prevalence, (int, float)) and 0 < prevalence < FW["rare"]["prevalence_below"]

def shrink(area, T):
    """Small-sample cells shrink toward the all-area rate: p = (n*p_area + k*p_all)/(n+k) (data/odds-framework.json 'small_sample')."""
    SS = FW.get("small_sample") or {}; cells = (SS.get("cells") or {}).get(area)
    if not cells: return T
    k = SS.get("k", 20); T = dict(T)
    for c, n in cells.items(): T[c] = (n * T[c] + k * FW["overall"][c]) / (n + k)
    return T

def remaining(T, st):
    p = 1.0
    for k, frac in FW["stages"][st]:
        if k == "pre": p *= frac; continue
        p *= T[k] ** frac
    return p

def odds(p): p = min(max(p, 1e-4), 1 - 1e-4); return p / (1 - p)
def prob(o): return o / (1 + o)

def compute(stage, ta, modality, drug="", prevalence=None, ev=None, stage_override=None, pool_key=None, prog=False):
    """-> dict(base, pos_base, pos_fw, chain, errors) or None when the stage is approved/unknown."""
    st = stage_override or stage_key(stage)
    if st in (None, "approved"): return None
    area = area_of(ta); T = shrink(area, FW["by_area"][area])
    base = remaining(T, st)
    o = odds(base); SL = {"preclinical": "Preclinical", "p1": "Ph1", "p12": "Ph1/2", "p2": "Ph2", "p23": "Ph2/3", "p3": "Ph3", "filed": "Filed"}
    chain = [f"{SL[st]} {area.lower()} base {base*100:.0f}%"]
    mk = modality_of(modality, drug, area)
    if mk and mk in FW["by_modality"]:
        lr = (odds(remaining(FW["by_modality"][mk], st)) / odds(remaining(FW["overall"], st))) ** 0.5
        lr = min(1.33, max(0.75, lr))
        if abs(lr - 1) >= 0.03: o *= lr; chain.append(f"{mk.replace('_', ' ')} ×{lr:.2f}")
    R = FW["rare"]
    if area != "Oncology" and rare_of(pool_key, prevalence, allow_fallback=prog):
        lr = (odds(remaining(R, st)) / odds(remaining(FW["overall"], st))) ** 0.5
        lr = min(1.5, max(1.0, lr))
        if lr > 1.02: o *= lr; chain.append(f"rare ×{lr:.2f}")
    pos_base = prob(o)
    errs, seen, prod = [], set(), 1.0
    for e in ev or []:
        f = e.get("f"); F = FW["factors"].get(f)
        if not F: errs.append(f"unknown factor {f}"); continue
        if f in seen: errs.append(f"factor {f} used twice"); continue
        seen.add(f)
        lr = e.get("lr", F["lr"])
        if not (F["lo"] <= lr <= F["hi"]): errs.append(f"{f} lr {lr} outside [{F['lo']},{F['hi']}]"); lr = min(F["hi"], max(F["lo"], lr))
        if e.get("lr") is not None and not e.get("why"): errs.append(f"{f}: lr override without why")
        prod *= lr; chain.append(f"{f.replace('_', ' ')} ×{lr:g}")
    if "rct_replicated" in seen and "rct_ph2_positive" in seen: errs.append("rct_replicated already includes rct_ph2_positive")
    if st == "filed" and "pivotal_positive" in seen: errs.append("pivotal_positive on a Filed program double counts")
    L = FW["limits"]; prod = min(L["lr_product_max"], max(L["lr_product_min"], prod))
    pos_fw = min(L["pos_max"], max(L["pos_min"], prob(o * prod)))
    chain.append(f"= {pos_fw*100:.0f}%")
    return {"stage": st, "area": area, "base": round(base, 4), "pos_base": round(pos_base, 3), "pos_fw": round(pos_fw, 3), "chain": " · ".join(chain), "errors": errs}

def apply(D, write=True, only=None):
    n_fw = n_set = 0; report = []
    for r in D:
        t = r["ticker"]
        if only and t not in only: continue
        c = compute(r.get("stage"), r.get("ta"), r.get("modality"), " ".join(str(r.get(k) or "") for k in ("drug", "moa")), r.get("prevalence"), r.get("odds_ev"), r.get("odds_stage_override"), r.get("pool_key_fixed") or r.get("pool_key"))
        if c:
            r["pos_base"] = c["pos_base"]
            if r.get("odds_ev"):
                n_fw += 1; r["pos_fw"] = c["pos_fw"]; r["pos_chain"] = c["chain"]
                if c["errors"]: r["odds_errors"] = c["errors"]
                else: r.pop("odds_errors", None)
                if not r.get("pos_override_why") and r.get("pos") != c["pos_fw"]:
                    report.append((t, r.get("pos"), c["pos_fw"])); r["pos"] = c["pos_fw"]; n_set += 1
            else:
                for k in ("pos_fw", "pos_chain", "odds_errors"): r.pop(k, None)
        for p in r.get("programs") or []:
            if not p.get("odds_ev"): continue
            cp = compute(p.get("stage") or p.get("st"), p.get("ta") or r.get("ta"), p.get("modality") or r.get("modality"), " ".join(str(p.get(k) or "") for k in ("name", "moa", "basis")), p.get("prevalence") or r.get("prevalence"), p["odds_ev"], p.get("odds_stage_override"), p.get("pool_key_fixed") or p.get("pool_key"), prog=True)
            if not cp: continue
            p["pos_fw"] = cp["pos_fw"]; p["pos_chain"] = cp["chain"]
            if cp["errors"]: p["odds_errors"] = cp["errors"]
            if not p.get("pos_override_why") and p.get("pos") != cp["pos_fw"]: p["pos"] = cp["pos_fw"]
    return n_fw, n_set, report

if __name__ == "__main__":
    P = root / "data/data.json"; D = json.load(open(P))
    if "--dry" in sys.argv:
        only = set(a for a in sys.argv[1:] if not a.startswith("--"))
        for r in D:
            if only and r["ticker"] not in only: continue
            c = compute(r.get("stage"), r.get("ta"), r.get("modality"), " ".join(str(r.get(k) or "") for k in ("drug", "moa")), r.get("prevalence"), r.get("odds_ev"), r.get("odds_stage_override"), r.get("pool_key_fixed") or r.get("pool_key"))
            print(r["ticker"], "pos", r.get("pos"), "|", c and c["chain"], "|", c and c["errors"])
        sys.exit()
    n_fw, n_set, rep = apply(D)
    json.dump(D, open(P, "w"), ensure_ascii=False)
    print(f"odds framework: {n_fw} leads with recorded evidence, {n_set} pos set from the framework" + (": " + ", ".join(f"{t} {a}->{b}" for t, a, b in rep[:12]) if rep else ""))
