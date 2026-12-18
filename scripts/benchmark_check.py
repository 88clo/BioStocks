"""Benchmark check (Dec 17 2026) -> data/benchmark-flags.json.
Why: Parabilis (PBLS, desmoid) was benchmarked to nirogacestat's ~41% ORR while a covered peer, Immunome's varegacestat,
had published a better Ph3 (RINGSIDE: ORR 56%, PFS HR 0.16). A name's "bar" should be the best current competitor data.
How: names are grouped by indication (same indgroup and a shared disease word in the lead indication). For each name we
extract endpoint-tagged numbers from its own latest data (efficacy, eff_short, data/trials.json) and the numbers its
benchmark text cites (benchmark, bench_short, threat). A flag is raised when a peer in the same indication has a better
number on the same endpoint (ORR, CR, PFS/OS HR, PASI/EASI, mmHg) than the best number the benchmark cites, and the
benchmark never mentions that peer (ticker, company or drug). Peer stage is recorded: a Ph3/filed/approved peer is
'high', a Ph2 peer 'med', earlier 'low' (small single-arm numbers are often not a fair bar).
Reviewed exceptions (a peer that is not a fair comparator) go in data/benchmark-ok.json: {"TICKER|PEER|ENDPOINT": "reason"}.
Run: python3 scripts/benchmark_check.py   (weekly, next to consistency_check.py)"""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") not in ("Acquired / Inactive", "Acquired")]
TR = (json.load(open(root / "data/trials.json")) if (root / "data/trials.json").exists() else {}).get("rows", {})
OK = json.load(open(root / "data/benchmark-ok.json")) if (root / "data/benchmark-ok.json").exists() else {}
STOP = set("""cancer cancers tumor tumors tumour disease diseases patients relapsed refractory advanced metastatic first second
third line lines treatment therapy chronic acute severe moderate lead program programs including adult adults pediatric
other plus with without solid phase prior previously treated untreated resistant positive negative mutant mutation
mutations locally inoperable unresectable early stage stages subtype subtypes multiple various indication indications
associated related syndrome syndromes disorder disorders deficiency""".split())
def toks(r):
    s = str(r.get("indication") or r.get("ol_ind") or "")
    s = re.split(r"[;(]", s)[0].lower()
    return {w for w in re.findall(r"[a-z][a-z'-]{4,}", s) if w not in STOP}
# endpoint extraction: (endpoint, value, better = 'hi' | 'lo')
PCT = r"(\d{1,3}(?:\.\d+)?)\s?%"
def metrics(s):
    s = str(s or "").replace("\u2212", "-")
    out = []
    for m in re.finditer(PCT + r"\s*(?:confirmed\s+)?(ORR|objective response|overall response)", s, re.I): out.append(("ORR", float(m.group(1)), "hi"))
    for m in re.finditer(r"\b(?:c?ORR)\s*(?:of|was|=|:)?\s*(?:~|≈)?\s*" + PCT, s): out.append(("ORR", float(m.group(1)), "hi"))
    for m in re.finditer(PCT + r"\s*(?:CR|complete response)", s): out.append(("CR", float(m.group(1)), "hi"))
    for m in re.finditer(r"\bCR(?:\s*rate)?\s*(?:of|was|=|:)?\s*(?:~|≈)?\s*" + PCT, s): out.append(("CR", float(m.group(1)), "hi"))
    for m in re.finditer(r"\b(PFS|OS|EFS|DFS)\s*(?:HR|hazard ratio)\s*(?:of|=|:|~|≈)?\s*(0\.\d+)", s, re.I): out.append((m.group(1).upper() + " HR", float(m.group(2)), "lo"))
    for m in re.finditer(r"\bHR\s*(?:=|:|~|≈|of)?\s*(0\.\d+)[^.;]{0,40}?\b(PFS|OS|progression|death|survival)", s, re.I):
        k = "OS HR" if re.match(r"OS|death|survival", m.group(2), re.I) and not re.search(r"progression", m.group(0), re.I) else "PFS HR"
        out.append((k, float(m.group(1)), "lo"))
    for m in re.finditer(r"\b(PASI|EASI)[- ]?(75|90|100)\s*(?:of|was|=|:|in)?\s*(?:~|≈)?\s*" + PCT, s): out.append((m.group(1).upper() + "-" + m.group(2), float(m.group(3)), "hi"))
    for m in re.finditer(PCT + r"\s*(?:of patients\s*)?(?:achiev\w+\s*)?(PASI|EASI)[- ]?(75|90|100)", s): out.append((m.group(2).upper() + "-" + m.group(3), float(m.group(1)), "hi"))
    for m in re.finditer(r"-\s?(\d{1,2}(?:\.\d+)?)\s*mmHg", s): out.append(("mmHg", float(m.group(1)), "hi"))
    best = {}
    for k, v, d in out:
        if v <= 0: continue
        if k not in best or (v > best[k][0] if d == "hi" else v < best[k][0]): best[k] = (v, d)
    return best
def own(r):
    t = " ".join(str(r.get(k) or "") for k in ("efficacy", "eff_short"))
    t += " " + " ".join(" ".join(str(x.get(k) or "") for k in ("result", "delta", "endpoint")) for x in TR.get(r["ticker"], []) or [])
    return metrics(t)
def names(r):
    n = {r["ticker"].lower()}
    for k in ("nick", "name"):
        if r.get(k): n.add(re.split(r"[ ,]", str(r[k]))[0].lower())
    d = str(r.get("drug") or "")
    for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", d.split("—")[0].split(" - ")[0]): n.add(w.lower())
    return {x for x in n if len(x) >= 3}
LATE = re.compile(r"phase 3|ph3|filed|approved|commercial|marketed|nda|bla|pivotal", re.I)
MID = re.compile(r"phase 2|ph2", re.I)
idx = []
for r in D:
    idx.append((r, toks(r), own(r), names(r)))
flags = []
for r, tk, om, nm in idx:
    bench = " ".join(str(r.get(k) or "") for k in ("benchmark", "bench_short", "threat"))
    if not bench.strip() or not tk: continue
    # the bar is what COMPETITORS achieved: drop clauses about the company's own drug before reading cited numbers
    own_n = {x for x in nm if x != r["ticker"].lower()}
    cl = [c for c in re.split(r";|—| - |\.\s|, (?=[A-Z])", bench) if c.strip()]
    cited = metrics(" ; ".join(c for c in cl if not any(x in c.lower() for x in own_n)))
    bl = bench.lower()
    for p, ptk, pm, pnm in idx:
        if p is r or p.get("indgroup") != r.get("indgroup") or not (tk & ptk): continue
        if any(x in bl for x in pnm): continue          # the benchmark already names this peer
        for ep, (pv, d) in pm.items():
            ref = cited.get(ep) or om.get(ep)
            if not ref: continue                        # no number on this endpoint to compare against
            rv = ref[0]
            better = pv > rv * 1.05 if d == "hi" else pv < rv * 0.95
            if not better: continue
            key = f"{r['ticker']}|{p['ticker']}|{ep}"
            if key in OK: continue
            st = str(p.get("stage") or "")
            sev = "high" if LATE.search(st) else "med" if MID.search(st) else "low"
            flags.append({"t": r["ticker"], "peer": p["ticker"], "peer_stage": st, "endpoint": ep, "peer_value": pv,
                          "our_bar": rv, "bar_from": "benchmark" if cited.get(ep) else "own data", "severity": sev,
                          "shared": sorted(tk & ptk), "call": r.get("call"), "peer_drug": str(p.get("drug") or "")[:60]})
# comparators outside our coverage (data/benchmarks-external.json): approved / pivotal bars no covered peer carries
EX = (json.load(open(root / "data/benchmarks-external.json")) if (root / "data/benchmarks-external.json").exists() else {}).get("rows", [])
for r, tk, om, nm in idx:
    bench = " ".join(str(r.get(k) or "") for k in ("benchmark", "bench_short", "threat")).lower()
    ind = str(r.get("indication") or "").lower()
    if not bench.strip(): continue
    for e in EX:
        if not all(k in ind for k in e["kw"]) or any(n in ind for n in e.get("not", [])) or any(n in bench for n in e["names"]): continue
        if any(x in str(r.get("drug") or "").lower() for x in e["names"]): continue   # it IS the comparator
        key = f"{r['ticker']}|EXT:{e['names'][0]}|{e['endpoint']}"
        if key in OK: continue
        flags.append({"t": r["ticker"], "peer": "EXT:" + e["drug"], "peer_stage": e["status"], "endpoint": e["endpoint"], "peer_value": e["value"],
                      "our_bar": None, "bar_from": "benchmark does not name it", "severity": "high", "shared": e["kw"], "call": r.get("call"), "peer_drug": e["drug"], "src": e["src"]})
flags.sort(key=lambda f: ({"high": 0, "med": 1, "low": 2}[f["severity"]], f["t"]))
json.dump({"about": __doc__.split("\n")[1], "n": len(flags), "flags": flags}, open(root / "data/benchmark-flags.json", "w"), ensure_ascii=False, indent=0)
from collections import Counter
print("benchmark flags:", len(flags), dict(Counter(f["severity"] for f in flags)), "names:", len({f["t"] for f in flags}))
for f in flags[:40]: print(f"  {f['severity']:4s} {f['t']:5s} {f['endpoint']:7s} bar {f['our_bar']} ({f['bar_from']}) < {f['peer']} {f['peer_value']} [{f['peer_stage'][:20]}]")
