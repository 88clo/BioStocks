"""Weekly run (Nov 27 2026): refresh, close the loop, write a digest -> data/weekly-digest.md
Order: moves since the last review and 8-K scan (what changed before we reprice) -> fresh prices -> apply them -> overhang
-> build -> mark the paper book -> rebalance it by the rule -> mark again -> thesis watch -> freeze this week's expectations
-> grade post-mortems -> backtest -> why-lines -> full build (audit + stored-call sync) -> digest.
Run: python3 scripts/weekly.py            (about 25-40 minutes, mostly SEC and price fetches)
     python3 scripts/weekly.py --digest   (only rewrite the digest from what is on disk)"""
import json, subprocess, sys, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
SKIPPED = []
def run(*a, t=2400):
    print("$", " ".join(a), flush=True)
    try: r = subprocess.run([sys.executable, *a], cwd=root, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired:  # Dec 28 2026: a slow step is skipped (its last output kept), not the end of the run
        print("   SKIPPED: timed out after", t, "s; its data from the last run is kept", flush=True); SKIPPED.append(a[0]); return False, ""
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    print("  ", tail if r.returncode == 0 else "FAILED: " + (r.stderr.strip().splitlines() or [""])[-1], flush=True)
    return r.returncode == 0, r.stdout
def set_asof():
    # the snapshot date = the latest XBI close in the price cache (snapshot_expect files are keyed by it)
    try:
        j = json.load(open(root / "cache/prices/XBI.json"))["chart"]["result"][0]
        d = max(dt.datetime.fromtimestamp(a, dt.timezone.utc).date() for a, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c).isoformat()
        A = json.load(open(root / "data/asof-baked.json")); A["snapshot"]["asof"] = d; json.dump(A, open(root / "data/asof-baked.json", "w"), ensure_ascii=False); print("   snapshot date", d)
    except Exception as e: print("   set_asof skipped:", e)
D_before = {r["ticker"]: r.get("call") for r in json.load(open(root / "data/data.json"))}
B_before = json.load(open(root / "data/book-marks.json")) if (root / "data/book-marks.json").exists() else {}
if "--digest" in sys.argv:  # Dec 21 2026: compare calls with the last committed run (data.json on disk already has the new calls)
    try: D_before = {r["ticker"]: r.get("call") for r in json.loads(subprocess.check_output(["git", "show", "HEAD:data/data.json"], cwd=root))}
    except Exception: pass
if "--digest" not in sys.argv:
    run("scripts/partners_watch.py")  # Dec 18 2026: 8-Ks that may change a lead's partner terms (data/partners.json)
    run("scripts/fetch_nols.py", t=3600)  # Dec 18 2026: tax losses + Sec. 382; cached per 10-K
    run("scripts/scan_8k.py"); run("scripts/k8_headlines.py"); run("scripts/latest_filings.py")
    run("scripts/triage.py", t=1800)  # Dec 21 2026: writes data/tier1-log.json, which stale_scan reads (without it the scan missed the MLYS approval)
    # Dec 18 2026: incremental prices (data/px store, scripts/yahoo.py); moves_since now reads the cache, so it runs after the
    # fetch; caps / returns / quarter prices only from a complete, current cache (a partial one corrupted them on Dec 18)
    run("scripts/fetch_prices.py", t=3600)
    try: PS = json.load(open(root / "data/prices-status.json"))
    except Exception: PS = {}
    if PS.get("derived_ok"): run("scripts/refresh_apply.py"); set_asof(); run("scripts/rebuild_priceq.py"); run("scripts/moves_since.py")
    else: print("   WARNING price-derived steps skipped:", PS.get("blocked") or f"cache incomplete ({PS.get('fresh')}/{PS.get('of')} current)", "- prices are from the last stored close", flush=True)
    run("scripts/fetch_targets.py", t=1200)  # analyst consensus targets (stockanalysis.com), Nov 27 2026
    run("scripts/fetch_shortint.py", t=1200)  # short interest (stockanalysis.com), Nov 27 2026
    run("scripts/trade_info.py", t=3600); run("scripts/fetch_13dg.py", t=3600); run("scripts/fetch_form4.py", t=3600); run("scripts/price_check.py", t=1800)
    run("scripts/overhang.py", t=3600)
    run("scripts/deal_history.py", t=3600); run("scripts/deal_runup.py"); run("scripts/deal_news.py"); run("scripts/ecm_universe.py", t=3600); run("scripts/deal_drivers_auto.py", t=3600)  # every biotech deal + what drove it (Dec 15 2026)
    run("scripts/ecm_ledger.py"); run("scripts/betas.py"); run("scripts/alpha.py")  # post-deal base rates and betas to XBI (Nov 27 2026)
    run("scripts/balance_refresh.py", t=2400)  # Dec 18 2026: shares, cash, debt on one date from SEC filings (blind-audit fix)
    run("scripts/fetch_opex.py", t=1800); run("scripts/build_pipeline_programs.py")  # DCF engine v4 (Dec 18 2026): company R&D/SG&A and the programs beyond the lead
    run("scripts/odds_framework.py")  # Dec 18 2026: odds from base rates + recorded evidence (data/odds-framework.json)
    run("scripts/text_tokens.py")  # Dec 18 2026: stale caps/odds in prose -> live tokens
    run("scripts/nc_sync.py")  # Dec 28 2026: the 'Next:' line follows the schedule once its event has passed
    run("scripts/peak_build.py")  # Dec 19 2026: peak arithmetic shown on every card
    run("scripts/build.py", "--no-audit")
    run("scripts/stale_scan.py", t=3600); run("scripts/pool_map.py", "--apply"); run("scripts/consistency_check.py"); run("scripts/benchmark_check.py"); run("scripts/build.py", "--no-audit")  # benchmark_check: bars vs best competitor data (Dec 17 2026)  # consistency check (Dec 17 2026); pool_map keeps r.pool_key current with the shared pool table (Dec 18 2026)
    run("scripts/mark_book.py"); ok, rb = run("scripts/rebalance_book.py"); run("scripts/mark_book.py"); run("scripts/book_history.py"); run("scripts/monthly_review.py")  # Monthly review page (Dec 15 2026)
    run("scripts/shadow_score.py")  # Dec 18 2026: old vs new valuation method, side by side for a month
    run("scripts/thesis_watch.py"); run("scripts/snapshot_expect.py"); run("scripts/postmortem.py"); run("scripts/calibrate.py")
    run("scripts/backtest_calls.py"); run("scripts/backtest_model.py"); run("scripts/explain_moves.py", t=3600); run("scripts/explain_recent.py", t=1800)  # Today › what moved: why, signal vs noise (Dec 15 2026)
    run("scripts/build.py")
    run("scripts/audit_sample.py")  # Dec 28 2026: this week's blind-check sample (Today > Review queue, section 3)
    run("scripts/snapshot.py")  # Dec 17 2026: the at-a-glance snapshot (calls, caps, names) and what changed since the last one
# ---- digest
D = {r["ticker"]: r for r in json.load(open(root / "data/data.json"))}
MK = json.load(open(root / "data/book-marks.json")); last = MK["marks"][-1] if MK.get("marks") else {}
wk = next((m for m in reversed(MK.get("marks", [])) if m["d"] <= (dt.date.fromisoformat(last["d"]) - dt.timedelta(days=7)).isoformat()), MK["marks"][0] if MK.get("marks") else {}) if last else {}
RB = json.load(open(root / "data/rebalance.json")) if (root / "data/rebalance.json").exists() else {"trades": []}
TW = json.load(open(root / "data/thesis-watch.json")); PM = json.load(open(root / "data/postmortems.json"))
K8 = json.load(open(root / "data/8k.json")) if (root / "data/8k.json").exists() else {}
book = {p["t"] for p in MK.get("positions", [])}
def pc(v): return ("+" if v >= 0 else "−") + f"{abs(v) * 100:.1f}%"
L = [f"# Weekly digest, prices as of {last.get('d', '?')}", ""]
if last:
    wret = (1 + last["ret"]) / (1 + wk.get("ret", 0)) - 1 if wk else last["ret"]
    wx = (1 + (last["xbi"] or 0)) / (1 + (wk.get("xbi") or 0)) - 1 if wk else (last["xbi"] or 0)
    L += [f"**Paper book:** {pc(wret)} this week vs XBI {pc(wx)}; {pc(last['ret'])} since {MK['inception']} vs XBI {pc(last['xbi'] or 0)} (NAV ${last['nav']/1e6:.1f}M).", ""]
    pos = sorted(MK.get("positions", []), key=lambda p: -abs(p["pnl"]))[:4]
    if pos: L += ["Biggest contributors since the last rebalance: " + ", ".join(f"{p['t']} {'+' if p['pnl'] >= 0 else '−'}${abs(p['pnl'])/1e6:.1f}M ({pc(p['ret'])})" for p in pos), ""]
tr = RB.get("trades", [])
L += ["**Rebalance:** " + ("; ".join(f"{x['act']} {x['t']} {x['from']*100:.1f}%→{x['to']*100:.1f}% ({x['why']})" for x in tr) if tr else "no trades (every holding inside the buffer and at size)"), ""]
fl = [o for o in TW["rows"] if o["status"] != "intact"]
L += ["**Thesis watch:** " + ("; ".join(f"{o['t']} {o['status']}: {', '.join(o['flags'])}" for o in fl) if fl else "all 20 intact"), ""]
new_pm = [e for e in PM.get("events", []) if not e.get("dup") and e["d"] >= (dt.date.today() - dt.timedelta(days=8)).isoformat()]
L += ["**Post-mortems graded this week:** " + ("; ".join(f"{e['t']} ({e.get('lab') or e.get('event') or e.get('ty')}): {e['outcome']}" + (f", biggest day {pc(e['big'])}" if e.get('big') is not None else "") + (" — we were right" if e.get('right') else " — we were wrong" if e.get('right') is False else "") for e in new_pm) if new_pm else "none (no event windows closed)"), ""]
ch = [(t, D_before.get(t), r.get("call")) for t, r in D.items() if D_before.get(t) and r.get("call") and D_before.get(t) != r.get("call")]
L += ["**Call changes:** " + (", ".join(f"{t} {a}→{b}" for t, a, b in ch[:25]) + (f" (+{len(ch)-25} more)" if len(ch) > 25 else "") if ch else "none"), ""]
news = [x for x in (K8.get("rows") or K8.get("filings") or []) if isinstance(x, dict) and x.get("t") in book]
if news: L += ["**8-Ks for book names:** " + "; ".join(f"{x.get('t')} {x.get('date','')}: {str(x.get('plain') or x.get('title') or x.get('headline') or '')[:90]}" for x in news[:10]), ""]
OV = json.load(open(root / "data/overhang.json"))["rows"]
raises = [(t, o["last_raise"]) for t, o in OV.items() if o.get("last_raise") and o["last_raise"]["date"] >= (dt.date.today() - dt.timedelta(days=8)).isoformat()]
# Dec 21 2026: the prospectus-based size (deal-history) wins over the 8-K parse, which counts warrant proceeds (ELDN $275M vs $110M) and misses pre-funded
DHR = json.load(open(root / "data/deal-history.json")).get("rows", [])
for t, lr in raises:
    m = [x for x in DHR if x["t"] == t and x.get("amt") and abs((dt.date.fromisoformat(x["date"]) - dt.date.fromisoformat(lr["date"])).days) <= 5]
    if m: lr["amt"], lr["disc"] = m[-1]["amt"], m[-1].get("disc")
if raises: L += ["**New raises this week:** " + "; ".join(f"{t} {('$%.0fM' % (lr['amt']/1e6)) if lr.get('amt') else ''} {lr['date']}" + (f" at {lr['disc']*100:+.0f}%" if lr.get('disc') is not None else "") for t, lr in raises[:15]), ""]
ST = json.load(open(root / "data/stale-flags.json")).get("flags", {}) if (root / "data/stale-flags.json").exists() else {}
# Dec 14 2026 (the IMUX miss): stale inputs go to the top of the digest, every event listed. A flagged name is out of the
# Top-20 book, but its call, score and card still show the old thesis until someone updates the inputs and sets inputs_reviewed.
L[2:2] = ["**Inputs to review first (held out of the book until updated):** " + ("; ".join(f"{t} " + ", ".join(f"{x['date']} {x['what']}" for x in v) + f" ({v[0]['headline'][:70]})" for t, v in ST.items()) if ST else "none"), ""]
# Dec 17 2026: data consistency (scripts/consistency_check.py): issues where stored inputs disagree with each other
PF = json.load(open(root / "data/partner-flags.json")).get("flags", []) if (root / "data/partner-flags.json").exists() else []
if PF: L[4:4] = ["**Partner terms to re-read:** " + "; ".join(f"{f['t']} {f['date']} ({f['why']}): {f['headline'][:70]}" for f in PF[:10]), ""]
CS = json.load(open(root / "data/consistency.json")) if (root / "data/consistency.json").exists() else {}
if CS.get("summary"):
    sm = CS["summary"]; hi = [o for o in CS.get("rows", []) if o["severity"] == "high"]
    BF = json.load(open(root / "data/benchmark-flags.json")) if (root / "data/benchmark-flags.json").exists() else {}
    if BF.get("flags"): L[4:4] = ["**Benchmarks to update:** " + str(len(BF["flags"])) + " (" + "; ".join(f"{f['t']} vs {f['peer']} {f['endpoint']}" for f in BF["flags"][:8]) + ")", ""]
    # Dec 28 2026: guided events that slipped or are about to close, for names in the book (GPCR / RGNX 4Q26 lesson)
    od = [o for o in CS.get("rows", []) if o["check"] in ("next_cat_past", "next_cat_due", "next_cat_none") and o["t"] in book]
    if od: L[4:4] = ["**Book names with a guided event overdue or closing this week:** " + "; ".join(f"{o['t']} ({'overdue' if o['check'] == 'next_cat_past' else 'nothing dated' if o['check'] == 'next_cat_none' else 'closes this week'}): {o['detail'].split(chr(39))[1][:60] if chr(39) in o['detail'] else ''}" for o in od[:12]), ""]
    L[4:4] = [f"**Consistency:** {sm['issues']} issues, {sm['high']} high" + (" (" + "; ".join(f"{o['t']} {o['check']}" for o in hi[:8]) + ")" if hi else "") + " · " + ", ".join(f"{k} {v}" for k, v in sm.get("by_check", {}).items()), ""]
PCK = json.load(open(root / "data/price-check.json")).get("rows", []) if (root / "data/price-check.json").exists() else []
pf = [o for o in PCK if o.get("flag")]
if pf: L += ["**Price-data flags:** " + "; ".join(f"{o['t']}: {o['flag'][:70]}" for o in pf[:10]), ""]
# Dec 17 2026: the snapshot's three bullets (+ since last) go at the very top: an invariant check of the dashboard week to week
try:
    import importlib.util as _iu
    _sp = _iu.spec_from_file_location("snapshot", root / "scripts/snapshot.py"); _sm = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sm)
    _SL = json.load(open(root / "data/snapshot-latest.json"))
    L[2:2] = ["**Snapshot (" + _SL["asof"] + "):**"] + _sm.bullets(_SL, _SL.get("diff")) + [""]
except Exception as _e: print("snapshot bullets skipped:", _e)
if SKIPPED: L += ["", "**Steps skipped (timed out; last run's data kept):** " + ", ".join(x.replace("scripts/", "") for x in SKIPPED)]
(root / "data/weekly-digest.md").write_text("\n".join(L))
print("\n".join(L))
