"""Dashboard snapshot (Dec 17 2026): an invariant, at-a-glance check of the dashboard over time.

Same lines every time, plus what changed and why since the last snapshot:
  - Calls: longs (incl. strong buys) · shorts (incl. strong shorts) · watch/hold/avoid = total covered; Top-20 book L / S
  - Market cap: covered universe total · longs · shorts · median
  - Where we are long / short: the 3 biggest "flavors" (thesis archetypes: why we hold that side), with the areas behind
    each and example tickers, and how much of each side the top 3 cover
  - Since last: the top 3 causes of the call changes (new data or FDA action, our inputs re-judged, price moves,
    recalibration, small moves across a threshold), the flavor shift, and (folded) every name in/out and every flip
The numbers come from the built page itself (window.SNAP / window.SNAP_DIFF in pipeline/snapshot.html, the same code the
Snapshot overlay runs), so the stored file and the overlay always agree. Writes data/snapshots/<asof>.json (asof = the
price snapshot date, with per-name call, flavor, odds, launch odds, peak, price and stage, and the calibration weight)
and data/snapshot-latest.json (this snapshot + the diff + the previous snapshot's per-name data, for the page's live diff).
Run: python3 scripts/snapshot.py                         (after a full build; weekly.py runs it)
     python3 scripts/snapshot.py --backfill <rev> <asof>  (a past snapshot from that commit's built index.html)"""
import json, sys, pathlib, subprocess, tempfile
root = pathlib.Path(__file__).resolve().parents[1]
SD = root / "data/snapshots"; SD.mkdir(parents=True, exist_ok=True)
def page_snap(html):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); pg = b.new_page()
        pg.goto(pathlib.Path(html).resolve().as_uri(), wait_until="load", timeout=120000); pg.wait_for_timeout(3000)
        r = pg.evaluate("({s: Object.assign(window.SNAP(), {health: window.HEALTH ? window.HEALTH() : null}), d: window.SNAP_DIFF ? window.SNAP_DIFF() : null})"); b.close()
    return r["s"], r["d"]
def B(v): return f"${v/1e9:.1f}B" if v >= 1e9 else f"${v/1e6:.0f}M"
def sh(c): return {"STRONG BUY": "s.buy", "STRONG SHORT": "s.short"}.get(c, str(c or "").lower())
def bullets(s, d=None, names=True):
    n, c, k = s["n"], s["cap"], s["book"]
    def fl(F, word):
        out = []
        for i, f in enumerate(F["top"], 1):
            ar = " · ".join(f"{a.lower()} {m}" for a, m in f["areas"])
            out.append(f"  {i}. {f['label']} — {f['n']} {word}" + (f" ({ar})" if ar else "") + (f", {round(f['bookw']*100)}% of book" if f["bookw"] else "") + f"; e.g. {', '.join(f['ex'])}")
        return out + [f"  (top 3 cover {round(F['coverage']*100)}% of {word})"]
    out = [f"- **Calls:** {n['long']} longs ({n['strong_buy']} strong buy) · {n['short']} shorts ({n['strong_short']} strong short) · "
           f"{n['other']} watch/hold/avoid = {n['total']} covered; Top-20 book {k['long']} L / {k['short']} S",
           f"- **Market cap:** universe {B(c['total'])} · longs {B(c['long'])} · shorts {B(c['short'])} · median {B(c['median'])}",
           "- **Where we are long:**"] + fl(s["flav"]["long"], "longs") + ["- **Where we are short:**"] + fl(s["flav"]["short"], "shorts")
    if d:
        cc = d["cap_chg"]
        out.append(f"- **Since {d['prev']}, why it changed:** longs {d['n_chg']['long']:+d}, shorts {d['n_chg']['short']:+d}" + (f", universe cap {cc*100:+.1f}%" if cc is not None else ""))
        for i, x in enumerate(d["causes"][:3], 1): out.append(f"  {i}. {x['label']} ({x['n']}): {', '.join(x['ex'])}" + (f" +{x['n'] - len(x['ex'])} more" if x["n"] > len(x["ex"]) else ""))
        shf = [("longs", d["shift"].get("l") or []), ("shorts", d["shift"].get("s") or [])]
        if any(v for _, v in shf): out.append("  Flavor shift: " + "; ".join(w + " " + ", ".join(f"{x['d']:+d} {x['label'].lower()}" for x in v) for w, v in shf if v))
    if names:
        nm = lambda X: ", ".join(("**" + x["t"] + "**" if x["call"] in ("STRONG BUY", "STRONG SHORT") else x["t"]) + ("●" if x["book"] else "") for x in X)
        out.append(f"- *Names:* longs {nm(s['longs'])} · shorts {nm(s['shorts'])} (bold = strong, ● = in the book)")
        if d and d["flips"]: out.append("- *All call changes:* " + ", ".join(f"{t} {sh(o)}→{sh(nw)}" for t, o, nw in d["flips"]))
    return out
def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "--backfill":
        rev, asof = sys.argv[2], sys.argv[3]
        old = subprocess.check_output(["git", "show", f"{rev}:index.html"], cwd=root).decode("utf-8")
        inj = (root / "pipeline/snapshot.html").read_text(encoding="utf-8").replace("{{DATA:snapshot-latest}}", "{}")
        i = old.rfind("</body>"); tmp = pathlib.Path(tempfile.mkdtemp()) / "old.html"; tmp.write_text(old[:i] + inj + old[i:], encoding="utf-8")
        s, _ = page_snap(tmp); s["asof"] = asof
        json.dump(s, open(SD / f"{asof}.json", "w"), ensure_ascii=False, separators=(",", ":")); print("backfilled", asof, s["n"]); return
    asof = json.load(open(root / "data/asof-baked.json"))["snapshot"]["asof"]
    s, d = page_snap(root / "index.html"); s["asof"] = asof
    json.dump(s, open(SD / f"{asof}.json", "w"), ensure_ascii=False, separators=(",", ":"))
    prev = sorted(p for p in SD.glob("*.json") if p.stem < asof)
    P = json.load(open(prev[-1])) if prev else None
    pv = {k: P.get(k) for k in ("asof", "calls", "n", "cap", "per", "W", "mv", "health")} if P else None
    json.dump(dict(s, diff=d, prev=pv), open(root / "data/snapshot-latest.json", "w"), ensure_ascii=False, separators=(",", ":"))
    print("\n".join(bullets(s, d, names=False)))
if __name__ == "__main__": main()
