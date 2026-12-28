"""Daily light refresh (Dec 17 2026): prices and market caps, new filings triaged, re-checks, a price-only book mark and a
full build -> data/daily-digest.md. No rebalance, no 13F / deal-history / overhang / backtests (those stay in weekly.py).
Order: fetch prices (retry failures once) -> apply them (price, cap, returns) -> snapshot date -> quarter prices -> moves
-> 8-K scan + headlines + latest filings -> triage (tiers 1-3, data/daily-triage.json) -> stale scan, consistency and
benchmark checks -> mark the book (price only) -> full build (audit + stored-call sync) -> digest.
Run: python3 scripts/daily.py            (about 5-10 minutes)
     python3 scripts/daily.py --digest   (only rewrite the digest from what is on disk)"""
import json, re, subprocess, sys, pathlib, datetime as dt, time
root = pathlib.Path(__file__).resolve().parents[1]
T0 = time.time()
def run(*a, t=1800):
    print("$", " ".join(a), flush=True)
    try: r = subprocess.run([sys.executable, *a], cwd=root, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired: print("   FAILED: timeout", flush=True); return False, ""
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    print("  ", tail if r.returncode == 0 else "FAILED: " + (r.stderr.strip().splitlines() or [""])[-1], flush=True)
    return r.returncode == 0, r.stdout
def set_asof():
    try:
        j = json.load(open(root / "cache/prices/XBI.json"))["chart"]["result"][0]
        d = max(dt.datetime.fromtimestamp(a, dt.timezone.utc).date() for a, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c).isoformat()
        A = json.load(open(root / "data/asof-baked.json")); A["snapshot"]["asof"] = d; json.dump(A, open(root / "data/asof-baked.json", "w"), ensure_ascii=False); print("   snapshot date", d)
    except Exception as e: print("   set_asof skipped:", e)
J = lambda p, d=None: json.load(open(root / p)) if (root / p).exists() else d
PREV = root / "data/daily-calls-prev.json"
if "--digest" in sys.argv and PREV.exists(): D_before, MINS = (lambda z: (z["calls"], z.get("mins")))(json.load(open(PREV)))
else:
    D_before, MINS = {r["ticker"]: r.get("call") for r in J("data/data.json", [])}, None
    json.dump({"calls": D_before, "mins": None}, open(PREV, "w"))   # calls before this run, so --digest can redo the comparison
if "--digest" not in sys.argv:
    # Dec 18 2026: fetch_prices is incremental (data/px store) and goes through scripts/yahoo.py, which retries a transient
    # error once and stops at the first refusal; no blanket retry here (retrying into a 429 prolongs the block)
    run("scripts/fetch_prices.py", t=2400)
    PS = J("data/prices-status.json", {}) or {}
    # new prices = this fetch added bars, or the store (e.g. filled overnight by fetch_massive.py) is past the last derived run
    PRICES = bool(PS.get("derived_ok") and (PS.get("new_data") or (PS.get("target") or "") > ((J("data/asof-baked.json", {}) or {}).get("snapshot", {}).get("asof") or "")))
    if PRICES: run("scripts/refresh_apply.py"); set_asof(); run("scripts/rebuild_priceq.py"); run("scripts/moves_since.py")
    else: print("   price-derived steps skipped:", "Yahoo: " + PS["blocked"] if PS.get("blocked") else "no new session" if PS.get("derived_ok") else f"cache incomplete ({PS.get('fresh')}/{PS.get('of')} current)", flush=True)
    run("scripts/scan_8k.py", "--since", (dt.date.today() - dt.timedelta(days=5)).isoformat(), t=1800); run("scripts/k8_headlines.py"); run("scripts/latest_filings.py")
    run("scripts/triage.py", t=1800)
    run("scripts/balance_refresh.py", "--recent", "3", t=900)  # Dec 18 2026: shares/cash/debt for companies that filed an 8-K (offerings, splits)
    run("scripts/peak_build.py"); run("scripts/stale_scan.py", t=1800); run("scripts/consistency_check.py"); run("scripts/benchmark_check.py")
    if PRICES: run("scripts/mark_book.py")
    run("scripts/odds_framework.py")
    run("scripts/nc_sync.py")  # Dec 28 2026: 'Next:' line follows the schedule
    run("scripts/text_tokens.py")  # Dec 18 2026: stale caps/odds in prose -> live tokens  # Dec 18 2026: odds from base rates + recorded evidence
    run("scripts/peak_build.py")  # Dec 19 2026: peak arithmetic shown on every card
    run("scripts/build.py", t=1800)
# ---- digest
def pc(v): return ("+" if v >= 0 else "−") + f"{abs(v) * 100:.1f}%"
def p0(v): return ("+" if v >= 0 else "−") + f"{abs(v) * 100:.0f}%"
D = {r["ticker"]: r for r in J("data/data.json", [])}
TR = J("data/daily-triage.json", {"rows": [], "counts": {}}); rows = TR.get("rows", [])
MK = J("data/book-marks.json", {}); marks = MK.get("marks", [])
BK = J("data/book.json", {}); held = {p["t"]: p for p in BK.get("positions", [])}
L = [f"# Daily refresh, prices as of {(J('data/asof-baked.json', {}) or {}).get('snapshot', {}).get('asof', '?')}", ""]
if marks:
    last = marks[-1]; prev = marks[-2] if len(marks) > 1 else None
    day = ((1 + last["ret"]) / (1 + prev["ret"]) - 1) if prev else 0
    dx = ((1 + (last["xbi"] or 0)) / (1 + (prev["xbi"] or 0)) - 1) if prev else 0
    L += [f"**Book:** {pc(day)} on the day vs XBI {pc(dx)}; {pc(last['ret'])} since {MK.get('inception')} vs XBI {pc(last['xbi'] or 0)} (NAV ${last['nav']/1e6:.0f}M, marked {last['d']}).", ""]
PSd = J("data/prices-status.json", {}) or {}   # Dec 18 2026: say so when prices could not be refreshed
if PSd and not PSd.get("derived_ok"):   # only when the store is incomplete or stale (Yahoo or Massive)
    why_px = ("Yahoo is refusing requests; standing down 12h" if "cooling" in PSd["blocked"] else f"Yahoo {PSd['blocked'].replace('Yahoo ', '')}") if PSd.get("blocked") else f"only {PSd.get('fresh')}/{PSd.get('of')} tickers current"
    L += [f"**Prices:** not refreshed ({why_px}); figures stay at the {(J('data/asof-baked.json', {}) or {}).get('snapshot', {}).get('asof', '?')} close.", ""]
def side_ok(x): return x["held"] or re.search("BUY|LONG|SHORT", x.get("call") or "")
def tag(x): return f"{x['t']}{' (held)' if x['held'] else ''} {(x.get('call') or '').lower()}"
def line(x):
    def cut(v, n):
        v = str(v or ""); return v if len(v) <= n else v[:n].rsplit(" ", 1)[0].rstrip(" ,;:(") + "…"
    s = f"- {tag(x)} · {x['d']} · {x['kind']}: {cut(x['h'], 130)}"
    if x.get("lead"): s += f" — {cut(x['lead'], 140)}"
    if x.get("move") is not None: s += f" ({p0(x['move'])} vs XBI)"
    if x.get("url"): s += f" [filing]({x['url']})"
    return s
t1 = [x for x in rows if x["tier"] == 1 and not x.get("reflected")]; t1.sort(key=lambda x: (not side_ok(x), x["prio"]))
t1r = [x for x in rows if x["tier"] == 1 and x.get("reflected")]  # Dec 18 2026: already in our inputs (reviewed on/after the filing)
L += [f"**Needs attention ({len(t1)}):**" if t1 else "**Needs attention:** nothing new that changes inputs.", *[line(x) for x in t1[:15]]]
if len(t1) > 15: L.append(f"- … and {len(t1) - 15} more on watch names (data/daily-triage.json)")
if t1r: L.append("- Already in our inputs: " + ", ".join(sorted({x["t"] for x in t1r})))
L.append("")
t2 = [x for x in rows if x["tier"] == 2]
if t2: L += [f"**Worth a look ({len(t2)}, top 10):**", *[line(x) for x in t2[:10]], ""]
# big moves: book names and the largest one-day moves on names with a view, from the price cache
def lastmove(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]; c = [x for x in j["indicators"]["quote"][0]["close"] if x]
        x = json.load(open(root / "cache/prices/XBI.json"))["chart"]["result"][0]; xc = [v for v in x["indicators"]["quote"][0]["close"] if v]
        return c[-1] / c[-2] - 1 - (xc[-1] / xc[-2] - 1)
    except Exception: return None
why = {x["t"]: x["h"] for x in rows if x["tier"] <= 2 and x["kind"] != "price shock"}
mv = [(t, lastmove(t)) for t, r in D.items() if t in held or re.search("BUY|LONG|SHORT", r.get("call") or "")]
mv = [(t, m) for t, m in mv if m is not None]
bk = sorted([(t, m) for t, m in mv if t in held], key=lambda z: -abs(z[1]))[:5]
top = sorted([(t, m) for t, m in mv if t not in held and abs(m) >= 0.08], key=lambda z: -abs(z[1]))[:5]
fm = lambda t, m: f"{t} {p0(m)}" + (f" ({why[t][:70]})" if t in why else "")
if bk or top:
    L += ["**Big moves (last day, vs XBI):** " + ("book: " + ", ".join(fm(t, m) for t, m in bk) if bk else "") + (" · others: " + ", ".join(fm(t, m) for t, m in top) if top else ""), ""]
c3 = sum(1 for x in rows if x["tier"] == 3)
ST = J("data/stale-flags.json", {}).get("flags", {}); CS = (J("data/consistency.json", {}) or {}).get("summary", {})
# Dec 18 2026: tier-1 news newer than a name's sign-off, on ANY covered name (watch included), from scripts/stale_scan.py.
# These are the inputs this run (or the next) must update: odds, stage, peak, catalyst outcome, call reason; then set
# inputs_reviewed in a dated patch. Book / long / short names first.
T1S = sorted(((t, x) for t, xs in ST.items() for x in xs if str(x.get("what", "")).startswith("tier-1")),
             key=lambda z: (not (z[0] in held or re.search("BUY|LONG|SHORT", (D.get(z[0]) or {}).get("call") or "")), z[1]["date"]))
if T1S:
    L += [f"**Inputs to update ({len({t for t, _ in T1S})} names; tier-1 news newer than our last sign-off):**",
          *[f"- {t} {((D.get(t) or {}).get('call') or '').lower()} · {x['date']} · {x['what'][7:]}: {x['headline'][:120]}" + (f" [filing]({x['url']})" if x.get("url") else "") for t, x in T1S[:20]], ""]
IDR = J("data/input-drafts.json", {}) or {}
if IDR.get("n"):
    L += [f"**Input drafts:** {IDR['n']} draft update(s) for {len({d['t'] for d in IDR.get('drafts', [])})} name(s) in data/input-drafts.json: verify each against its filing, then apply as a dated patch.", ""]
PCF = J("data/expect/precat.json", {}) or {}
if PCF.get("events"):
    soon = [v for v in PCF["events"].values() if v.get("lead") and v.get("d", "") <= (dt.date.today() + dt.timedelta(days=14)).isoformat()]
    L += [f"**Odds frozen before catalysts:** {len(PCF['events'])} events ({len(soon)} lead events due within 2 weeks).", ""]
L += [f"**Routine filings skipped:** {c3} · **Inputs to review:** {len(ST)} · **Consistency:** {CS.get('issues', '?')} issues ({CS.get('high', 0)} high)", ""]
ch = [(t, D_before.get(t), r.get("call")) for t, r in D.items() if D_before.get(t) and r.get("call") and D_before.get(t) != r.get("call")]
L += ["**Call changes today:** " + ("; ".join(f"{t} {a.lower()}→{b.lower()}" for t, a, b in ch) if ch else "none"), ""]
mins = MINS if MINS is not None else int((time.time() - T0) // 60)
if "--digest" not in sys.argv: json.dump({"calls": D_before, "mins": mins}, open(PREV, "w"))
L += [f"_Filings since {TR.get('since', '?')}; run took {mins} min._"]
(root / "data/daily-digest.md").write_text("\n".join(L))
print("\n".join(L))
