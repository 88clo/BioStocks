"""Catalyst post-mortems -> data/postmortems.json (Nov 27 2026).
For every event in a frozen expectation snapshot (data/expect/*.json, earliest snapshot that saw it) whose window has closed:
  - what we expected: probability of a good outcome (pe), move if good (up) / bad (dn), expected return (ev), our call;
  - what happened: the biggest one-day move inside the event window (+3 trading days), the company's 8-K filed near it
    (press-release headline), and the stock's move from the snapshot to 3 trading days after the window, vs XBI;
  - the grade: outcome read from the move (good if the biggest day was up 10%+, bad if down 10%+, else unclear), whether our
    direction was right, and the size of the move vs what we expected.
Calibration: by event type, average pe vs the share that turned out good, and average |move| vs our expected |move|.
Events with no 8-K and no big day are listed as "no clear news yet" (dates slip; the next snapshot carries them forward)."""
import json, re, pathlib, datetime as dt, glob, html, time, urllib.request, statistics as st
root = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BioStocks research dashboard (88clo) contact@example.com"}
CIK = {v["ticker"]: v["cik_str"] for v in json.load(open(root / "cache/13dg/company_tickers.json")).values()}
def get(url):
    for k in range(3):
        try:
            time.sleep(0.12); return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25).read().decode("utf-8", "ignore")
        except Exception as e:
            if "404" in str(e): return None
            time.sleep(1.5)
    return None
def series(t):
    f = root / f"cache/prices/{t}.json"
    try:
        j = json.load(open(f))["chart"]["result"][0]
        return [(dt.datetime.fromtimestamp(a, dt.timezone.utc).date(), c) for a, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c]
    except Exception: return []
XB = series("XBI"); LAST = XB[-1][0] if XB else dt.date.today(); XBd = dict(XB)
def filings(t):
    cik = CIK.get(t)
    if not cik: return []
    f = root / f"cache/8k/sub_{cik}.json"
    if not f.exists() or time.time() - f.stat().st_mtime > 86400 * 3:
        s = get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
        if s: f.write_text(s)
    try: rc = json.load(open(f))["filings"]["recent"]
    except Exception: return []
    return [{"cik": cik, "acc": rc["accessionNumber"][i], "date": rc["filingDate"][i], "items": (rc.get("items") or [""] * len(rc["form"]))[i] or "", "form": rc["form"][i]} for i in range(len(rc["form"])) if rc["form"][i] in ("8-K", "6-K")]
def headline(f, lead=False):
    # lead=True (Dec 14 2026) also returns the first ~1,500 characters of the press release: the IMUX failure was in the
    # subhead ("Primary Endpoint Not Met in Either Trial"), after the dash where the headline is cut.
    a = f["acc"].replace("-", ""); cf = root / f"cache/8k/{a}.json"
    old = None
    if cf.exists():
        try:
            j = json.load(open(cf))
            if not lead or (j.get("v2") == 2 and (j.get("title") or j.get("lead") or j.get("v3"))): return (j.get("title", ""), j.get("lead", "")) if lead else j.get("title", "")
            old = j.get("title")  # keep the headline already cached; only the lead is new
        except Exception: pass
    base = f"https://www.sec.gov/Archives/edgar/data/{int(f['cik'])}/{a}/"; title = ""; body = ""
    idx = get(base + "index.json")
    if idx:
        files = [x["name"] for x in json.loads(idx)["directory"]["item"]]
        ex = [x for x in files if re.search(r"ex-?99|ex99|press", x, re.I) and x.lower().endswith((".htm", ".html", ".txt"))]
        # Dec 15 2026: foreign filers' 6-Ks often carry the release as the main document (Inventiva's NATiV3 news)
        if not ex and f.get("form") == "6-K": ex = [x for x in files if x.lower().endswith((".htm", ".html")) and not re.search(r"index|^R\d|FilingSummary", x)]
        if ex:
            doc = get(base + ex[0]) or ""
            txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", doc)))).strip()
            title = re.split(r" [—–] | -- ", txt[:400])[0][:200]; body = txt[:1500]
    if old is not None: title = old
    title = re.sub(r"^(?:(?:EX-?99\.?\d*|EXHIBIT\s?99\.?\d*|\d{1,2}|[\w.-]+\.(?:htm|html|txt)|Document|PRESS RELEASE)\s+)+", "", title, flags=re.I)
    json.dump({"title": title, "lead": body, "date": f["date"], "url": base, "v2": 2, "v3": 1}, open(cf, "w")); return (title, body) if lead else title
snaps = sorted(f for f in glob.glob(str(root / "data/expect/*.json")) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", pathlib.Path(f).stem))  # weekly snapshots only (precat.json is read below)
seen, out = {}, []
for fn in snaps:
    S = json.load(open(fn))
    for r in S["rows"]:
        e = r.get("ev")
        if not e or not e.get("d"): continue
        key = (r["t"], e.get("e", "")[:60])
        if key in seen: continue
        seen[key] = (S["asof"], r)
for (t, _), (asof, r) in seen.items():
    e = r["ev"]; d1 = dt.date.fromisoformat(e["d"][:10]); d0 = dt.date.fromisoformat(asof)
    P = series(t)
    if not P: continue
    early = False
    if d1 > LAST:
        # Dec 15 2026: an event that already happened inside a still-open window (IMUX's Q4 Phase 3 read out Dec 8) is graded
        # now, not when the quarter ends: a day of 15%+ vs XBI with a company filing within a day before to three after.
        ws = [(d, c) for d, c in P if d0 <= d]
        dd = [(ws[i][0], ws[i][1] / ws[i - 1][1] - 1 - ((XBd.get(ws[i][0], 1) / XBd.get(ws[i - 1][0], 1)) - 1 if XBd.get(ws[i - 1][0]) else 0)) for i in range(1, len(ws))]
        # the filing must be about this event: it names the trial or drug code (ENSURE-1, NATiV3, MBX 4291) or reports topline /
        # primary-endpoint results; a move on someone else's data (CBIO on Summit's HARMONi-3) is not our event
        tok = [w.lower() for w in re.findall(r"[A-Za-z]*\d[A-Za-z0-9-]*|\b[A-Z][A-Za-z]*[A-Z][A-Za-z0-9-]{2,}\b", e.get("e", "")) if len(w) >= 4 and not re.fullmatch(r"(?:19|20)\d\d|\d+[A-Za-z]?|[1-4]Q\d\d|Q[1-4]|H[12]|[12]H\d*", w)]
        def about(f):
            h, body = headline(f, lead=True); x = ((h or "") + " " + (body or "")).lower()
            return any(w in x for w in tok) or bool(re.search(r"topline|top-line|primary endpoint", x))
        hit = [x for x in dd if abs(x[1]) >= 0.15 and any(-1 <= (dt.date.fromisoformat(f["date"]) - x[0]).days <= 3 and about(f) for f in filings(t))]
        if not hit: continue                                # window still open, nothing has happened yet
        d1 = max(hit, key=lambda x: abs(x[1]))[0]; early = True
    win = [(d, c) for d, c in P if d0 <= d]
    idx_end = next((i for i, (d, c) in enumerate(win) if d > d1), len(win) - 1)
    win = win[:min(len(win), idx_end + 4)]
    if len(win) < 3: continue
    days = [(win[i][0], win[i][1] / win[i - 1][1] - 1) for i in range(1, len(win))]
    bd, br = max(days, key=lambda x: abs(x[1]))
    tot = win[-1][1] / win[0][1] - 1
    xb = [c for d, c in XB if d0 <= d <= win[-1][0]]; xr = xb[-1] / xb[0] - 1 if len(xb) > 1 else 0
    near = [f for f in filings(t) if -1 <= (dt.date.fromisoformat(f["date"]) - bd).days <= 3]
    hl = next((h for h in (headline(f) for f in near) if h), "")
    outcome = "good" if br >= 0.10 else "bad" if br <= -0.10 else "unclear"
    exp_dir = 1 if (e.get("ev") or 0) > 0 else -1 if (e.get("ev") or 0) < 0 else 0
    right = None if outcome == "unclear" or exp_dir == 0 else ((outcome == "good") == (exp_dir > 0))
    exp_abs = (e["pe"] * abs(e["up"]) + (1 - e["pe"]) * abs(e["dn"])) if e.get("pe") is not None and e.get("up") is not None else None
    out.append({"t": t, "asof": asof, "event": e.get("e", ""), "lab": e.get("lab"), "ty": e.get("ty"), "d": e["d"][:10], "call": r.get("call"), "rank": r.get("rank"), "why": r.get("why"),
                "pe": e.get("pe"), "pm": e.get("pm"), "pf": e.get("pf"), "pj": e.get("pj"), "up": e.get("up"), "dn": e.get("dn"), "ev": e.get("ev"), "sc": r.get("sc"), "big_day": bd.isoformat(), "big": round(br, 4), "move": round(tot, 4), "from": win[0][0].isoformat(), "to": win[-1][0].isoformat(),
                "xbi": round(xr, 4), "headline": hl[:200], "outcome": outcome, "right": right, "exp_abs": round(exp_abs, 4) if exp_abs is not None else None,
                "news": bool(hl) or abs(br) >= 0.10, "early": early})
# ---- every resolved binary event (Dec 18 2026) -----------------------------------------------------------------------------
# Beyond each name's next event in the weekly snapshots, grade every dated binary catalyst we froze odds for: the pre-catalyst
# freeze (data/expect/precat.json, scripts/snapshot_expect.py) and, for events that resolved since Oct 1 2026 before the freeze
# existed, the latest stored snapshot before the event (data/expect/<date>.json rows; data/snapshots/<date>.json per-name odds).
# Only events about the LEAD are graded against lead odds. The outcome comes from what happened, not the price: a manual
# cat_sched 'outcome' ('good'/'bad') wins; else the recorded result text ('out') is classified (met / approved / positive vs
# missed / CRL / failed / discontinued; both or neither = unclear and not graded). A text outcome also replaces the price-move
# outcome of a weekly-snapshot event when the two describe the same catalyst.
import sys; sys.path.insert(0, str(root / "scripts")); from catalyst_rules import BIN, NOT, DECIDE, BAD, GOOD, DRUG, text_outcome, lead_tokens, about_lead, binary
DD = {r["ticker"]: r for r in json.load(open(root / "data/data.json"))}
def done_entries(t):
    return [x for x in (DD.get(t, {}).get("cat_sched") or []) if re.search("done", str(x.get("st") or ""), re.I)]
def match_entry(t, etext):
    a = str(etext or "")[:40].lower()
    for x in done_entries(t):
        b = str(x.get("e") or "")[:40].lower()
        if a and b and (a == b or a[:25] == b[:25]): return x
    return None
WK = {}
for fn in snaps:
    S = json.load(open(fn)); WK[S["asof"]] = {r["t"]: r for r in S["rows"]}
SN = {}
for fn in sorted(glob.glob(str(root / "data/snapshots/*.json"))):
    try: S = json.load(open(fn)); SN[S.get("asof") or pathlib.Path(fn).stem] = S.get("per") or {}
    except Exception: pass
graded = {}
# 1. weekly-snapshot events: a text outcome for the same catalyst replaces the price-move outcome
for o in out:
    x = match_entry(o["t"], o["event"])
    if not x: continue
    oc, src = text_outcome(x)
    o["ck"] = o["t"] + "|" + str(x.get("e") or "")[:60]
    if oc: o["outcome_price"] = o["outcome"]; o["outcome"] = oc; o["outcome_src"] = src
    graded[o["ck"]] = o
# 2. pre-catalyst freezes
PF = root / "data/expect/precat.json"
for k, v in ((json.load(open(PF)).get("events") or {}).items() if PF.exists() else []):
    if not (v.get("lead") or v.get("pe") is not None): continue
    x = match_entry(v["t"], v["e"])
    if not x: continue
    oc, src = text_outcome(x)
    ck = v["t"] + "|" + str(x.get("e") or "")[:60]
    pe = v.get("pe") if v.get("pe") is not None else v.get("pos"); pm = v.get("pm") if v.get("pm") is not None else v.get("mkt")
    fw = v.get("fw")
    if fw is not None and v.get("pe") is not None and v.get("pos"): fw = max(0.01, min(0.99, v["pe"] * fw / v["pos"]))   # event-level framework odds
    if ck in graded:
        g = graded[ck]; g.setdefault("fw", fw); g["src"] = g.get("src") or "weekly"; continue
    if not oc: continue
    graded[ck] = {"t": v["t"], "asof": v.get("frozen"), "event": v["e"], "d": str(x.get("dd") or v["d"])[:10], "call": v.get("call"), "stage": v.get("stage"),
                  "pe": pe, "pm": pm, "fw": fw, "pos": v.get("pos"), "mkt": v.get("mkt"), "outcome": oc, "outcome_src": src, "src": "precat", "ck": ck,
                  "headline": str(x.get("out") or "")[:200], "ty": v.get("ty") or ("PDUFA" if re.search("PDUFA|approval|decision|CHMP", v["e"], re.I) else "readout")}
# 3. backfill: events resolved since Oct 1 2026 before the freeze existed, from the latest stored odds before the event
for t, r in DD.items():
    tok = lead_tokens(r)
    for x in done_entries(t):
        dd = str(x.get("dd") or "")[:10]
        if not dd or dd < "2026-10-01" or not binary(x): continue
        ck = t + "|" + str(x.get("e") or "")[:60]
        if ck in graded: continue
        ex = str(x.get("e") or "").lower()
        if not about_lead(r, x.get("e")): continue                         # not about the lead: lead odds do not apply
        if re.search(r";| \+ ", str(x.get("e") or "")): continue            # a compound row (two events in one): no single outcome to grade
        oc, src = text_outcome(x)
        if not oc: continue
        wk = max((a for a in WK if a < dd and t in WK[a]), default=None); sn = max((a for a in SN if a < dd and t in SN[a]), default=None)
        if not wk and not sn: continue                                      # no odds stored before the event
        row = WK.get(wk, {}).get(t) if wk else None; ev = (row or {}).get("ev") or {}; sc = (row or {}).get("sc") or {}
        same = bool(ev.get("e")) and str(ev["e"])[:25].lower() == ex[:25]
        per = SN.get(sn, {}).get(t, {}) if sn else {}
        pos = per.get("pos") if isinstance(per.get("pos"), (int, float)) else per.get("p") if isinstance(per.get("p"), (int, float)) else None
        pe = ev.get("pe") if same and ev.get("pe") is not None else pos if pos is not None else sc.get("p")
        pm = ev.get("pm") if same and ev.get("pm") is not None else sc.get("pImp")
        if pe is None: continue
        graded[ck] = {"t": t, "asof": wk or sn, "event": x.get("e"), "d": dd, "call": (row or {}).get("call"), "stage": r.get("stage"), "pe": pe, "pm": pm, "fw": None,
                      "outcome": oc, "outcome_src": src, "src": "backfill", "ck": ck, "headline": str(x.get("out") or "")[:200],
                      "ty": ev.get("ty") if same else ("PDUFA" if re.search("PDUFA|approval|decision|CHMP", ex, re.I) else "readout")}
have = {(o["t"], o["event"][:60]) for o in out}
out += [g for g in graded.values() if (g["t"], str(g["event"])[:60]) not in have]
# one catalyst, one grade: the same name resolving within 10 days is the same event seen twice (two weekly snapshots with
# differently worded windows, or duplicate schedule rows). Keep the best-documented copy (a weekly snapshot with the price's
# odds, then a pre-catalyst freeze, then a backfill); the others are marked dup and calibrate.py skips them.
def rdate(o): return str(o.get("big_day") or o.get("d") or "")[:10]
rank = lambda o: (0 if o.get("src", "weekly") == "weekly" and o.get("pm") is not None else 1 if o.get("src", "weekly") == "weekly" else 2 if o.get("src") == "precat" else 3)
keep = []
for o in sorted([o for o in out if o.get("outcome") in ("good", "bad")], key=rank):
    try: d0 = dt.date.fromisoformat(rdate(o))
    except Exception: keep.append(o); continue
    if any(k["t"] == o["t"] and abs((dt.date.fromisoformat(rdate(k)) - d0).days) <= 10 for k in keep if rdate(k)): o["dup"] = True
    else: o.pop("dup", None); keep.append(o)
print("all binary events graded by what happened:", sum(1 for g in graded.values() if g.get("outcome") in ("good", "bad")),
      {s: sum(1 for g in graded.values() if g.get("src", "weekly") == s and g.get("outcome") in ("good", "bad")) for s in ("weekly", "precat", "backfill")})
cal = {}
for ty in sorted({o.get("ty") for o in out if o.get("ty")}):
    L = [o for o in out if o.get("ty") == ty and o["outcome"] in ("good", "bad") and o.get("pe") is not None]
    if not L: continue
    cal[ty] = {"n": len(L), "pe": round(st.mean(o["pe"] for o in L), 3), "good": round(sum(o["outcome"] == "good" for o in L) / len(L), 3),
               "exp_abs": round(st.mean(o["exp_abs"] for o in L if o.get("exp_abs") is not None), 3) if any(o.get("exp_abs") is not None for o in L) else None,
               "act_abs": round(st.mean(abs(o["big"]) for o in L if o.get("big") is not None), 3) if any(o.get("big") is not None for o in L) else None, "right": round(sum(1 for o in L if o.get("right")) / max(1, sum(1 for o in L if o.get("right") is not None)), 3)}
# Dec 15 2026: once graded, an event stays graded (a later run with a shorter price history must not drop it)
try:
    have = {(o["t"], o["event"][:60]) for o in out}
    out += [o for o in json.load(open(root / "data/postmortems.json")).get("events", []) if (o["t"], o["event"][:60]) not in have]
except Exception: pass
out.sort(key=lambda o: o["d"], reverse=True)
json.dump({"built": dt.date.today().isoformat(), "snapshots": [pathlib.Path(s).stem for s in snaps], "events": out, "calibration": cal},
          open(root / "data/postmortems.json", "w"), separators=(",", ":"))
print(len(snaps), "snapshot(s);", len(out), "events graded;", sum(1 for o in out if o.get("news", True)), "with news;", {k: (v["n"], v["pe"], v["good"]) for k, v in cal.items()})
