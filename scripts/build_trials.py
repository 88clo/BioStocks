"""Lead-program trial readouts -> data/trials.json (Dec 17 2026).

{"asof", "rows": {TICKER: [{trial, phase, n, pop, endpoint, timepoint, arm, result, control, delta, p, ci, safety,
  discontinuation, date, src, auto}]}, "gaps": {TICKER: [...]}, "tier": {TICKER: 1|2|3}}

Rows come from two places:
  1. data/trials-hand.json: hand-checked readouts (the book first), numbers as reported, with the source URL.
  2. Everything else is parsed (auto=1) from our own efficacy notes (data.json efficacy, eff-curated.json) one readout per
     trial-named sentence, and checked against the company's press releases on SEC EDGAR (8-K / 6-K Ex.99): the release
     that names the trial supplies the source URL, the safety line and the discontinuation rate when it reports them, and
     any n / p-value our note lacks. Nothing is invented: a field neither source states stays null and is listed in gaps.
Tiers: 1 = book positions, 2 = long / short calls, 3 = other covered names with a lead in Phase 2 or later.
Run: python3 scripts/build_trials.py [--tiers 1,2,3] [--no-net]   (SEC fetches are cached in cache/8k and cache/trials)"""
import json, re, sys, html, pathlib, datetime as dt, concurrent.futures as cf
root = pathlib.Path(__file__).resolve().parents[1]
args = sys.argv[1:]; sys.argv = [sys.argv[0]]
TIERS = {int(x) for x in (args[args.index("--tiers") + 1] if "--tiers" in args else "1,2,3").split(",")}
NONET = "--no-net" in args
src = (root / "scripts/postmortem.py").read_text(); ns = {"__file__": str(root / "scripts/postmortem.py")}
exec(compile(src[:src.find("snaps = sorted(")], "pm_helpers", "exec"), ns)
C = root / "cache/trials"; C.mkdir(parents=True, exist_ok=True)
D = {r["ticker"]: r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive"}
EC = json.load(open(root / "data/eff-curated.json"))
HAND = {k: v for k, v in json.load(open(root / "data/trials-hand.json")).items() if not k.startswith("_")}
BOOK = [p["t"] for p in json.load(open(root / "data/book.json"))["positions"]]
def tier(t, r):
    if t in BOOK: return 1
    if re.search(r"LONG|BUY|SHORT", r.get("call") or ""): return 2
    if re.search(r"Phase 2|Phase 3|Phase 2/3|Filed|Approved|Commercial", r.get("stage") or ""): return 3
    return 0
STOP = {"PDUFA", "NDA", "BLA", "FDA", "EMA", "MAA", "SPA", "ASH", "ASCO", "ESMO", "AASLD", "EASL", "AAN", "ADA", "ERS", "CTAD", "AHA",
        "ACC", "AAD", "EHA", "ORR", "PFS", "OS", "DOR", "CR", "PR", "HR", "CI", "SAE", "SAES", "TEAE", "TEAES", "AE", "AES", "MRD", "NEJM",
        "THE", "AND", "NOT", "TWO", "REAL", "PH", "QD", "BID", "TID", "SC", "IV", "KEY", "WITH", "FOR", "NEW", "US", "EU", "UK", "POSITIVE",
        "MET", "MISSED", "TOPLINE", "PIVOTAL", "PHASE", "DATA", "INTERIM", "FINAL", "FULL", "PRIMARY", "COMMERCIAL", "APPROVED", "NOW",
        "LATE", "EARLY", "FAST", "TRACK", "RMAT", "PRIORITY", "REVIEW", "ACCEPTED", "SUBMITTED", "FILED", "OLE", "MAD", "SAD", "HV",
        "Q1", "Q2", "Q3", "Q4", "H1", "H2", "YE", "LOE", "IRA", "CMC", "CRL", "REMS", "PFS2", "EFS", "DFS", "MFS", "BICR", "ITT", "MITT"}
TRIAL = re.compile(r"\b([A-Z][A-Za-z0-9]*(?:[- ][A-Z0-9][A-Za-z0-9]*){0,2}-?\d*[A-Za-z]*)\b")
NOTTRIAL = re.compile(r"(?i)^(AANEM|AMPA|APDS|ASH|ASCO|BOTH|DCR|DSMB|ESID|EULAR|FOLFIRI|FOLFOX|GABA|HAM-?A|HLA|HNSCC|ICANS|INCREASED|INHBE|JAMA|LANCET|LBCL|LDL|LICI|LRRK2|MADRS|MAJOR|MFIS|MYL3|NMIBC|OPSCC|ORR|PDAC|PFS|PGIC|RECIST|REVERSED|RP2D|SABCS|SRI|TL1A|UWDRS|CGI|NSCLC|CRC|AML|MDS|CLL|DLBCL|MASH|NASH|IPF|COPD|HFPEF|CKD|SCD|DMD|SMA|ALS|EULAR|ACR|EASI|PASI|IGA|HISCR|BICLA|SLEDAI|MRD|CRS|ADA|AHA|ACC|ESC|AAN|AES|AAIC|CTAD|DDW|UEG|EADV|AAD|ERS|ATS|ENDO|ISTH|EHA|ESMO|SITC|AACR|SNMMI|ASGCT|WORLD|BSA|HBA1C|EGFR|KRAS|HER2|PD-?L?1|TROP2|CD\d+|IL-?\d+\w*)\b")
PH = re.compile(r"\b(?:Ph(?:ase)?\s?)(1b?|1/2a?|2a|2b|2/3|2|3b?|I{1,3}b?)\b", re.I)
def trial_names(s):
    out = []
    for m in re.finditer(r"\b([A-Z][A-Z0-9]{2,}(?:-[A-Z0-9]+)*(?:[- ]\d+)?|[A-Z][a-z]+-[A-Z]{2,}\d?|[A-Z]{2,}[a-z]+[A-Z][A-Za-z]*)\b", s):
        w = m.group(1)
        if w.upper() in STOP or len(w) < 4 or re.fullmatch(r"[A-Z]{2,5}-?\d{2,6}[A-Z]?", w): continue  # drug codes are not trials
        if NOTTRIAL.match(w): continue
        # a trial name sits next to a phase / trial / study word
        i = s.find(w); ctx = s[max(0, i - 40): i + len(w) + 40]
        if not re.search(r"\bPh(?:ase)?\s?\d|\btrial\b|\bstudy\b|\bcohort\b|\bpivotal\b|\bregistrational\b", ctx, re.I): continue
        out.append(w)
    return out
def parse_note(t, r):
    """One auto row per sentence of our efficacy note that names a trial or phase and carries a number."""
    txt = " ".join(x for x in [(EC.get(t) or {}).get("eff"), r.get("efficacy")] if x)
    rows, seen = [], set()
    for seg in re.split(r"(?<=[.;])\s+(?=[A-Z(])|\s\|\s", txt):
        if not re.search(r"\d", seg) or not (PH.search(seg) or trial_names(seg)): continue
        if re.search(r"\b(cash|runway|revenue|sales|guidance|PDUFA|submission|raised|offering|IPO|merger|enrol+ment (complete|ongoing))\b", seg, re.I) and not re.search(r"p\s?[<=≤]|placebo|vs", seg, re.I): continue
        tn = trial_names(seg); name = tn[0] if tn else None; ph = PH.search(seg)
        key = (name or "", (ph.group(1) if ph else ""))
        if key in seen: continue
        seen.add(key)
        n = re.search(r"\bn\s?=\s?([\d,]+)|\b([\d,]{2,6})\s(?:patients|participants|subjects|pts)\b", seg, re.I)
        p = re.search(r"\bp\s?([<=≤])\s?(0?\.\d+(?:e-?\d+)?|\d\.\d+e-\d+)", seg, re.I)
        tp = re.search(r"\b(?:W|Wk|wk|week|Week|Month|month|M)\s?(\d{1,3})\b", seg)
        vs = re.search(r"vs\.?\s([^,;)]{2,40})", seg)
        res = re.search(r"([−\-+]?\d+(?:\.\d+)?\s?(?:%|mmHg|mmol/L|mg/dL|pts|points|ppb|mL|letters|hairs/cm2))", seg)
        rows.append({"trial": name, "phase": ("Ph" + ph.group(1).upper()) if ph else None,
                     "n": int((n.group(1) or n.group(2)).replace(",", "")) if n else None, "pop": r.get("ind_short") or None,
                     "endpoint": None, "timepoint": ("Wk " + tp.group(1)) if tp and tp.group(0)[0] in "Ww" else (tp.group(0) if tp else None),
                     "arm": None, "result": res.group(1) if res else None, "control": vs.group(1).strip() if vs else None,
                     "delta": None, "p": (p.group(1).replace("≤", "<") + p.group(2)) if p else None, "ci": None,
                     "safety": None, "discontinuation": None, "date": None, "src": None, "note": seg.strip()[:400], "auto": 1})
        if len(rows) >= 4: break
    named = [x for x in rows if x["trial"]]
    rows = named or rows[:1]
    return [x for x in rows if x["result"] or x["p"] or x["n"]][:4]
def doc(f):
    a = f["acc"].replace("-", ""); p = C / (a + ".json")
    if p.exists(): return json.loads(p.read_text())
    if NONET: return {"url": "", "txt": ""}
    base = f"https://www.sec.gov/Archives/edgar/data/{int(f['cik'])}/{a}/"; idx = ns["get"](base + "index.json"); txt, url = "", base
    if idx:
        files = [x["name"] for x in json.loads(idx)["directory"]["item"]]
        ex = [x for x in files if re.search(r"ex-?99|ex99|press", x, re.I) and x.lower().endswith((".htm", ".html", ".txt"))]
        if ex:
            url = base + ex[0]; d = ns["get"](url) or ""
            txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", d)))).strip()
    o = {"url": url, "txt": txt[:60000]}; p.write_text(json.dumps(o)); return o
def releases(t, names, drug):
    """Company releases since mid-2022 that name one of the trials (headline or opening lines), best first."""
    if NONET and not list(C.glob("*.json")): return []
    try: F = [f for f in ns["filings"](t) if f["date"] >= "2022-06-01" and (re.search(r"7\.01|8\.01", f["items"] or "") or not f["items"])]
    except Exception: return []
    keys = [k.lower() for k in names if k] + ([drug.lower()] if drug and len(drug) > 4 else [])
    hits = []
    for f in F[:150]:
        try: h, lead = ns["headline"](f, lead=True)
        except Exception: continue
        x = ((h or "") + " " + (lead or "")).lower()
        if re.search(r"quarter|financial results|conference|offering|inducement|pricing of", (h or "").lower()): continue
        s = sum(3 for k in keys[:-1] if k in x) + (1 if keys and keys[-1] in x else 0) + (2 if re.search(r"topline|top-line|primary endpoint|results", x) else 0)
        if s >= 2: hits.append((s, f["date"], f))
    hits.sort(key=lambda z: (-z[0], z[1]))
    out = []
    for s, d, f in hits[:10]:   # read the full release: trial names are often only in the body
        o = doc(f)
        if any(k in (o.get("txt") or "").lower() for k in keys[:-1] or keys): out.append((f["date"], o))
        if len(out) >= 3: break
    return out
SAF = re.compile(r"[^.;“”\"]*\b(serious adverse|adverse events?|TEAEs?|treatment-related|well[- ]tolerated|discontinu)[^.;“”\"]*[.;]", re.I)
def sents(tx): return re.split(r"(?<=[.;])\s+", tx)
def enrich(row, rels):
    """Fill gaps from the release that names this trial; n and p only from sentences that name it too."""
    if not rels or not row["trial"]: return
    k = row["trial"].lower()
    for d, o in rels:
        tx = o.get("txt") or ""
        if k not in tx.lower(): continue
        row["src"] = row["src"] or o.get("url"); row["date"] = row["date"] or d
        S = sents(tx); near = [z for i, z in enumerate(S) if k in z.lower() or (i and k in S[i - 1].lower())]
        if row["n"] is None:
            for z in near:
                m = re.search(r"(?:enrolled|randomi[sz]ed|included a total of|in)\s(?:a total of\s)?([\d,]{2,6})\s(?:patients|participants|subjects|adults)", z, re.I)
                if m: row["n"] = int(m.group(1).replace(",", "")); break
        if row["p"] is None:
            for z in near:
                m = re.search(r"\bp\s?([<=≤])\s?(0?\.\d+)", z, re.I)
                if m: row["p"] = m.group(1).replace("≤", "<") + m.group(2); break
        if row["safety"] is None:
            s = [m.group(0).strip() for m in SAF.finditer(tx) if 30 < len(m.group(0)) < 300
                 and re.search(r"\d|no (?:treatment-related |drug-related )?(?:serious|SAE)|well[- ]tolerated", m.group(0), re.I)
                 and not re.search(r"forward-looking|risk factors|may cause|could|committed|believe", m.group(0), re.I)]
            if s: row["safety"] = s[0][:240]
        if row["discontinuation"] is None:
            m = re.search(r"([\d.]+%)[^.;]{0,60}discontinu|discontinu[^.;]{0,60}?([\d.]+%)", tx, re.I)
            if m: row["discontinuation"] = (m.group(1) or m.group(2))
        break
def build(t):
    r = D[t]; tr = tier(t, r)
    if t in HAND: return t, tr, [dict(x, auto=0) for x in HAND[t]]
    rows = parse_note(t, r)
    if rows:
        drug = re.split(r"[ (—,]", r.get("drug") or "")[0]
        rels = releases(t, [x["trial"] for x in rows], drug)
        for x in rows: enrich(x, rels)
    return t, tr, rows
todo = [t for t, r in D.items() if tier(t, r) in TIERS]
out, gaps, tiers = {}, {}, {}
with cf.ThreadPoolExecutor(3) as ex:
    for t, tr, rows in ex.map(build, todo):
        tiers[t] = tr; out[t] = rows
        g = []
        if not rows: g.append("no readout with numbers in our notes")
        else:
            if all(x.get("n") is None for x in rows): g.append("n")
            if all(x.get("p") is None for x in rows): g.append("p-value")
            if all(not x.get("safety") for x in rows): g.append("safety")
            if all(not x.get("src") for x in rows): g.append("source")
        if g: gaps[t] = g
json.dump({"asof": dt.date.today().isoformat(), "rows": out, "gaps": gaps, "tier": tiers}, open(root / "data/trials.json", "w"), ensure_ascii=False, separators=(",", ":"))
by = {k: [t for t in out if tiers[t] == k] for k in (1, 2, 3)}
for k, L in by.items():
    if not L: continue
    full = [t for t in L if t not in gaps]
    print(f"tier {k}: {len(L)} names; {sum(1 for t in L if out[t])} with rows; complete (n, p, safety, source) {len(full)}; "
          f"missing n {sum(1 for t in L if 'n' in gaps.get(t, []))}, p {sum(1 for t in L if 'p-value' in gaps.get(t, []))}, safety {sum(1 for t in L if 'safety' in gaps.get(t, []))}")
