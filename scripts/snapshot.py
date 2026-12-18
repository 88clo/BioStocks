"""Dashboard snapshot (Dec 17 2026): an invariant, at-a-glance check of the dashboard over time.

Three bullets, always the same shape, plus what changed since the last snapshot:
  - Calls: longs (incl. strong buys) · shorts (incl. strong shorts) · watch/hold/avoid = total covered; Top-20 book L / S
  - Market cap: covered universe total · longs · shorts · median
  - Names: every long and every short (strong first, book names marked)
Reads the calls stored in data/data.json (a full build syncs them from the page) and market caps, and the book from
data/book.json. Writes data/snapshots/<asof>.json (asof = the price snapshot date) and data/snapshot-latest.json (this
snapshot + the diff vs the previous file). The page's Snapshot button (shortcut S) computes the same numbers live.
Run: python3 scripts/snapshot.py            (after a full build; weekly.py runs it)
     python3 scripts/snapshot.py --backfill <git-rev> <asof>   (rebuild a past snapshot from git history)"""
import json, sys, pathlib, statistics as st, subprocess
root = pathlib.Path(__file__).resolve().parents[1]
SD = root / "data/snapshots"; SD.mkdir(parents=True, exist_ok=True)
LONG, SHORT = {"STRONG BUY", "LONG"}, {"STRONG SHORT", "SHORT"}
def active(r): return bool(r.get("ta")) and "Acquired" not in str(r.get("ta"))
def snap(D, BK, asof):
    A = [r for r in D if active(r)]
    book = {p["t"]: (p.get("side") or ("s" if p.get("w", 0) < 0 else "l")) for p in BK.get("positions", [])}
    def side(c): return "l" if c in LONG else "s" if c in SHORT else "o"
    L = sorted([r for r in A if side(r.get("call")) == "l"], key=lambda r: (r.get("call") != "STRONG BUY", r["ticker"]))
    S = sorted([r for r in A if side(r.get("call")) == "s"], key=lambda r: (r.get("call") != "STRONG SHORT", r["ticker"]))
    O = [r for r in A if side(r.get("call")) == "o"]
    cnt = lambda c: sum(1 for r in A if r.get("call") == c)
    mc = lambda R: round(sum(r.get("mc") or 0 for r in R))
    caps = [r["mc"] for r in A if r.get("mc")]
    item = lambda r: {"t": r["ticker"], "call": r.get("call"), "book": r["ticker"] in book}
    return {"asof": asof,
            "n": {"long": len(L), "strong_buy": cnt("STRONG BUY"), "short": len(S), "strong_short": cnt("STRONG SHORT"),
                  "watch": cnt("WATCH"), "hold": cnt("HOLD"), "avoid": cnt("AVOID"), "other": len(O), "total": len(A)},
            "book": {"long": sum(1 for v in book.values() if v == "l"), "short": sum(1 for v in book.values() if v == "s")},
            "cap": {"total": mc(A), "long": mc(L), "short": mc(S), "median": round(st.median(caps)) if caps else 0},
            "longs": [item(r) for r in L], "shorts": [item(r) for r in S],
            "calls": {r["ticker"]: r.get("call") for r in A}}
def diff(a, b):
    if not b: return None
    la, lb = {x["t"] for x in a["longs"]}, {x["t"] for x in b["longs"]}
    sa, sb = {x["t"] for x in a["shorts"]}, {x["t"] for x in b["shorts"]}
    flips = sorted([t, b["calls"][t], c] for t, c in a["calls"].items() if t in b["calls"] and b["calls"][t] != c)
    return {"prev": b["asof"], "added_long": sorted(la - lb), "removed_long": sorted(lb - la), "added_short": sorted(sa - sb),
            "removed_short": sorted(sb - sa), "flips": flips, "new_names": sorted(set(a["calls"]) - set(b["calls"])),
            "dropped_names": sorted(set(b["calls"]) - set(a["calls"])),
            "n_chg": {k: a["n"][k] - b["n"].get(k, 0) for k in ("long", "short", "other", "total")},
            "cap_chg": (a["cap"]["total"] / b["cap"]["total"] - 1) if b["cap"]["total"] else None}
def B(v): return f"${v/1e9:.1f}B" if v >= 1e9 else f"${v/1e6:.0f}M"
def bullets(s, d=None):
    n, c, k = s["n"], s["cap"], s["book"]
    nm = lambda X: ", ".join(("**" + x["t"] + "**" if x["call"] in ("STRONG BUY", "STRONG SHORT") else x["t"]) + ("●" if x["book"] else "") for x in X)
    out = [f"- **Calls:** {n['long']} longs ({n['strong_buy']} strong buy) · {n['short']} shorts ({n['strong_short']} strong short) · "
           f"{n['other']} watch/hold/avoid = {n['total']} covered; Top-20 book {k['long']} L / {k['short']} S",
           f"- **Market cap:** universe {B(c['total'])} · longs {B(c['long'])} · shorts {B(c['short'])} · median {B(c['median'])}",
           f"- **Names:** longs {nm(s['longs'])} · shorts {nm(s['shorts'])} (bold = strong, ● = in the book)"]
    if d:
        ch = []
        for lab, key in (("+L", "added_long"), ("−L", "removed_long"), ("+S", "added_short"), ("−S", "removed_short")):
            if d[key]: ch.append(f"{lab} {', '.join(d[key])}")
        if d["flips"]: ch.append("flips " + ", ".join(f"{t} {o}→{nw}" for t, o, nw in d["flips"]))
        cc = d["cap_chg"]
        out.append(f"- *Since {d['prev']}:* longs {d['n_chg']['long']:+d}, shorts {d['n_chg']['short']:+d}"
                   + (f", universe cap {cc*100:+.1f}%" if cc is not None else "") + ("; " + "; ".join(ch) if ch else "; no call changes"))
    return out
def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "--backfill":
        rev, asof = sys.argv[2], sys.argv[3]
        g = lambda p: json.loads(subprocess.check_output(["git", "show", f"{rev}:{p}"], cwd=root))
        s = snap(g("data/data.json"), g("data/book.json"), asof)
        json.dump(s, open(SD / f"{asof}.json", "w"), ensure_ascii=False, separators=(",", ":")); print("backfilled", asof, s["n"]); return
    asof = json.load(open(root / "data/asof-baked.json"))["snapshot"]["asof"]
    s = snap(json.load(open(root / "data/data.json")), json.load(open(root / "data/book.json")), asof)
    json.dump(s, open(SD / f"{asof}.json", "w"), ensure_ascii=False, separators=(",", ":"))
    prev = sorted(p for p in SD.glob("*.json") if p.stem < asof)
    P = json.load(open(prev[-1])) if prev else None
    d = diff(s, P)
    # the page recomputes "since last" live against the previous snapshot, so it carries that snapshot's calls and totals
    pv = {"asof": P["asof"], "calls": P["calls"], "n": P["n"], "cap": P["cap"]} if P else None
    json.dump(dict(s, diff=d, prev=pv), open(root / "data/snapshot-latest.json", "w"), ensure_ascii=False, separators=(",", ":"))
    print("\n".join(bullets(s, d)))
if __name__ == "__main__": main()
