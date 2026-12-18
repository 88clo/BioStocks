"""Non-lead programs for the rNPV (Dec 18 2026): data/pipeline-programs.json.

The DCF used to value only the lead (plus a few judged r.programs). This lists, per company, every other program that is
alive and owned, so the page can value each one with the same engine (stage base-rate odds x its commercial DCF if approved,
less risk-weighted remaining development; see dcf-assumptions.json "pipeline").

Source: data/pipeline_assets.json (ClinicalTrials.gov + company pipeline pages, built by scripts/build_pipeline_assets.py).
Kept: not the lead, not shelved or dormant (no active trial for 18+ months), not excluded (licensed out, divested,
discontinued, no human data, a platform), in development (Preclinical .. Filed), and corroborated as current: an
active registry trial or listed on the company's own pipeline page (a registry-only asset with no active trial shows the
highest phase it ever reached, e.g. an old Phase 3 that was dropped). Approved products are already in the
company's sales (r.rev_q), so they are not listed again.
Odds: the asset's base rate (BIO/Informa likelihood of approval from its stage, adjusted by therapy area).
Peak: the asset's indication default (median of our judged peaks for leads in the same indication, else the therapy-area
median). These are lead-sized markets, so the engine applies the "default_peak_factor" from dcf-assumptions.json to them.
A judged program in r.programs (with its own peak and odds) replaces the default for the same drug.
Run: python3 scripts/build_pipeline_programs.py   (no network; seconds)
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
KEEP = {"Preclinical", "Phase 1", "Phase 1/2", "Phase 2", "Phase 2/3", "Phase 3", "Filed"}


def key(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower().split("(")[0])[:10]


def main():
    A = json.load(open(ROOT / "data" / "pipeline_assets.json")).get("assets", [])
    global ALIAS
    ALIAS = {k: v for k, v in json.load(open(ROOT / "data" / "drug-aliases.json")).items() if isinstance(v, list)}
    D = {r["ticker"]: r for r in json.load(open(ROOT / "data" / "data.json"))}
    out = {}
    for a in A:
        t = a["ticker"]
        r = D.get(t)
        if not r or a.get("lead") or a.get("shelved") or a.get("dormant") or a.get("excluded") or a.get("stage") not in KEEP:
            continue
        if not (a.get("n_active") or 0) > 0 and not a.get("page_stage"):
            continue  # registry-only with no active trial: the stage is the highest phase ever reached, not current work
        lead = key((r.get("drug") or "").split(" — ")[0])
        if lead and key(a.get("asset")) == lead:
            continue
        # Dec 18 2026: names in data/drug-aliases.json are the lead under another name (EIKN: BDB001 = EIK1001), not a second program
        if key(a.get("asset")) in {key(x) for x in ALIAS.get(t, [])}:
            continue
        judged = {key(p.get("name")) for p in (r.get("programs") or [])}
        if key(a.get("asset")) in judged:
            continue
        row = {"n": (a.get("asset") or "")[:40], "st": a["stage"], "ta": a.get("ta") or "other", "pos": a.get("pos"),
               "pk": a.get("peak"), "mod": (a.get("modality") or "")[:30], "basis": a.get("peak_basis") or ""}
        if not (row["pos"] and row["pk"]):
            continue
        L = out.setdefault(t, [])
        if any(key(x["n"]) == key(row["n"]) for x in L):
            continue
        L.append(row)
    json.dump(out, open(ROOT / "data" / "pipeline-programs.json", "w"), separators=(",", ":"), sort_keys=True)
    print(len(out), "companies,", sum(len(v) for v in out.values()), "non-lead programs")


if __name__ == "__main__":
    main()
