"""Monthly review (Dec 15 2026) -> data/monthly-review.json, shown in Ideas and book › Monthly review.
Two questions an LP asks every month:
  1. What did the market reward? For each of the last 12 months plus month to date, the best covered stocks (return, the
     filing that explains the move, area, stage, size), median returns by size, stage and area, and whether we held or
     called each winner (call history starts Sep 11 2026; the paper book Nov 27 2026).
  2. How did the book do? Monthly return vs XBI, since inception, longs vs shorts, top contributors and detractors.
     P&L per position replicates scripts/mark_book.py (segments with fixed share counts, price only).
Universe = today's covered names (survivorship: names dropped before today are not in it). Stage and area are today's.
Run weekly after mark_book.py (scripts/weekly.py) or by hand."""
import json, pathlib, datetime as dt, re, statistics as st, sys, collections
root = pathlib.Path(__file__).resolve().parents[1]
sys.argv = [sys.argv[0]]
src = (root / "scripts/postmortem.py").read_text()
ns = {"__file__": str(root / "scripts/postmortem.py")}; exec(compile(src[:src.find("snaps = sorted(")], "pm_helpers", "exec"), ns)
def series(t):
    f = root / "cache/prices" / f"{t}.json"
    try:
        j = json.load(open(f))["chart"]["result"][0]
        return {dt.datetime.fromtimestamp(a, dt.timezone.utc).date().isoformat(): c for a, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c}
    except Exception: return {}
D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive" and r.get("ticker")]
CH = json.load(open(root / "data/callhist-data.json"))
TA = {r["ticker"]: r.get("ta") for r in json.load(open(root / "data/data.json"))}
BK = json.load(open(root / "data/book.json"))
XB = series("XBI"); days = sorted(XB); LAST = days[-1]
CLU = [("Oncology", r"^Cancer "), ("Immunology & inflammation", r"^Immuno "), ("Cardiometabolic & renal", r"^(Cardio|Metabolic|Kidney|Liver)"),
       ("Neuroscience & neuromuscular", r"^(Neuro|Psych|Pain|Muscle)"), ("Respiratory", r"^Lung$"), ("Infectious disease", r"^Infectious"),
       ("Eye, skin, blood & GI", r"^(Eye|Derm|Blood|GI)$"), ("Platforms", r"^Platform")]
def clu(ta): return next((n for n, rx in CLU if re.search(rx, ta or "")), "Other")
def stage(s):
    s = str(s or "")
    return "Approved" if re.search(r"Approved|Commercial|Marketed", s, re.I) else "Filed" if re.search(r"Filed|NDA|BLA", s) else "Phase 3" if re.search(r"3", s) else "Phase 2" if re.search(r"2", s) else "Phase 1 / preclinical"
def size(mc): return None if not mc else "<$300M" if mc < 3e8 else "$300M–1B" if mc < 1e9 else "$1–5B" if mc < 5e9 else ">$5B"
def kind(h):
    h = (h or "").lower()
    if re.search(r"acqui|merger|to be acquired|tender offer|definitive agreement", h): return "M&A"
    if re.search(r"approv|pdufa|complete response|\bcrl\b", h): return "FDA"
    if re.search(r"topline|top-line|data|results from|phase|trial|study|endpoint", h): return "Data"
    if re.search(r"offering|private placement|financing|pipe\b", h): return "Financing"
    if re.search(r"license|collaborat|partner", h): return "Deal"
    return "Other news" if h else None
def callat(t, d):
    L = [x for x in CH.get(t, []) if x["d"] <= d]
    return L[-1]["c"] if L else None
# months: the last 12 complete months plus month to date
y, m = int(LAST[:4]), int(LAST[5:7]); months = []
for k in range(12, -1, -1):
    yy, mm = y, m - k
    while mm <= 0: mm += 12; yy -= 1
    months.append(f"{yy:04d}-{mm:02d}")
def endc(S, mo):  # last close in or before the month
    ks = [d for d in S if d[:7] <= mo]
    return (max(ks), S[max(ks)]) if ks else (None, None)
PX = {r["ticker"]: series(r["ticker"]) for r in D}
held = collections.defaultdict(set)   # month -> tickers held in the paper book
for k, sg in enumerate(BK["segments"]):
    end = BK["segments"][k + 1]["start"] if k + 1 < len(BK["segments"]) else LAST
    for mo in months:
        if sg["start"][:7] <= mo <= end[:7]:
            for p in sg["positions"]: held[mo].add((p["t"], "long" if p["w"] > 0 else "short"))
def shift(mo, k):  # the month k months before mo
    yy, mm = int(mo[:4]), int(mo[5:]) - k
    while mm <= 0: mm += 12; yy -= 1
    return f"{yy:04d}-{mm:02d}"
PRI = {"M&A": 0, "FDA": 1, "Data": 2, "Deal": 3, "Financing": 4, "Other news": 5}
def explain(x):  # the filing on or near the biggest day in the window
    S = PX[x["t"]]; ds = sorted(d for d in S if x["d0"] <= d <= x["d1"])
    big = max(((ds[j], S[ds[j]] / S[ds[j - 1]] - 1) for j in range(1, len(ds))), key=lambda z: abs(z[1]), default=(None, 0))
    hl = ""
    if big[0]:
        bd = dt.date.fromisoformat(big[0]); cands = []
        for f in ns["filings"](x["t"]):
            if -1 <= (dt.date.fromisoformat(f["date"]) - bd).days <= 2:
                h, body = ns["headline"](f, lead=True); h = h or ""
                if not h and body:   # 6-K main documents: take the release's own headline sentence
                    mm = re.search(r"[A-Z][\w.,&’'()\- ]{2,60}? (?:Announces|Reports|Receives|Provides|Presents|Completes|Enters)\b[^.]{5,140}", body)
                    h = mm.group(0) if mm else ""
                if h: cands.append(h)
        if cands: hl = min(cands, key=lambda h: PRI.get(kind(h), 9))
    return big, hl
def window(mo, L):
    """Returns over the L months ending at mo's last close (from the close L months earlier), for every covered name with a
    close at both ends; market caps at both ends are today's cap scaled by price (share count changes are not modelled)."""
    prev = shift(mo, L)
    xd0, x0 = endc(XB, prev); xd1, x1 = endc(XB, mo)
    if not x0 or not x1: return None
    R = []
    for r in D:
        S = PX[r["ticker"]]; d0, p0 = endc(S, prev); d1, p1 = endc(S, mo)
        if not p0 or not p1 or d0 < xd0 or d1[:7] != mo: continue   # needs a close at both ends (no new listings)
        pnow = S[max(S)] if S else None
        mc0 = r["mc"] * p0 / pnow if r.get("mc") and pnow else None
        mc1 = r["mc"] * p1 / pnow if r.get("mc") and pnow else None
        R.append({"t": r["ticker"], "ret": p1 / p0 - 1, "ta": r.get("ta"), "clu": clu(r.get("ta")), "stage": stage(r.get("stage")), "size": size(mc0), "mc0": mc0, "mc1": mc1, "d0": d0, "d1": d1})
    if len(R) < 30: return None
    R.sort(key=lambda x: -x["ret"])
    return {"prev": prev, "xd0": xd0, "xd1": xd1, "xbi": x1 / x0 - 1, "R": R}
def held_in(mo, L):
    H = set()
    for k in range(L): H |= held.get(shift(mo, k), set())
    return H
def tidy(x): return {k: (round(v, 4) if isinstance(v, float) and k not in ("mc0", "mc1") else (round(v) if isinstance(v, float) else v)) for k, v in x.items() if k not in ("d0", "d1", "ta")}
def dress(xs, H):
    for x in xs:
        big, hl = explain(x)
        x.update({"big_d": big[0], "big": round(big[1], 4), "news": hl[:160], "kind": kind(hl) or ("no company filing" if abs(big[1]) >= .1 else "steady move"),
                  "call": callat(x["t"], x["d0"]), "held": next((s for t, s in H if t == x["t"]), None)})
    return xs
LOOKBACKS = [3, 6, 12]   # Dec 20 2026: the page toggles 1/3/6/12-month windows ending at each month (24 dropped at the owner's request)
out_m = []
for i, mo in enumerate(months):
    W = window(mo, 1)
    if not W: continue
    R = W["R"]; med = st.median(x["ret"] for x in R)
    def grp(key):
        g = collections.defaultdict(list)
        for x in R:
            if x[key]: g[x[key]].append(x["ret"])
        return sorted([{"k": k, "n": len(v), "med": round(st.median(v), 4), "up50": sum(1 for z in v if z >= .5)} for k, v in g.items() if len(v) >= 5], key=lambda z: -z["med"])
    H = held.get(mo, set())
    top = dress(R[:10], H); bot = dress(R[-3:][::-1], H)
    top10 = R[:max(10, len(R) // 10)]; base = collections.Counter(x["clu"] for x in R); tc = collections.Counter(x["clu"] for x in top10)
    over = sorted(((k, tc[k] / len(top10) - base[k] / len(R)) for k in tc), key=lambda z: -z[1])[0]
    lb = {}
    for L in LOOKBACKS:
        V = window(mo, L)
        if not V: continue
        lb[str(L)] = {"from": V["xd0"], "to": V["xd1"], "n": len(V["R"]), "xbi": round(V["xbi"], 4), "median": round(st.median(x["ret"] for x in V["R"]), 4),
                      "top": [tidy(x) for x in dress(V["R"][:10], held_in(mo, L))]}
    out_m.append({"m": mo, "mtd": mo == LAST[:7], "from": W["xd0"], "to": W["xd1"], "n": len(R), "xbi": round(W["xbi"], 4), "median": round(med, 4),
                  "up50": sum(1 for x in R if x["ret"] >= .5), "down30": sum(1 for x in R if x["ret"] <= -.3),
                  "top": [tidy(x) for x in top], "bottom": [tidy(x) for x in bot],
                  "by_size": grp("size"), "by_stage": grp("stage"), "by_area": grp("clu"), "top_area": {"k": over[0], "share": round(tc[over[0]] / len(top10), 3), "base": round(base[over[0]] / len(R), 3), "n": len(top10)}, "lb": lb})
# ---- the paper book, replicating mark_book.py, with P&L per position
# Dec 15 2026: the book's totals (NAV, return, XBI, longs / shorts, monthly returns) come from data/book-marks.json, the same
# marks the Book page shows; per-position P&L is replayed from prices on the marks' days and reconciled to the marks total.
SEG = BK["segments"]; NAV0 = BK["nav"]; inc = BK["inception"]
MK = json.load(open(root / "data/book-marks.json")) if (root / "data/book-marks.json").exists() else {}
MKS = MK.get("marks") or []
bdays = [m["d"] for m in MKS] or [d for d in days if d >= inc]
pnl = collections.defaultdict(float); side = {}; nav = {}; cum = 0.0; meta = {}
LS = {"long": 0.0, "short": 0.0}
for k, sg in enumerate(SEG):
    end = SEG[k + 1]["start"] if k + 1 < len(SEG) else "9999-12-31"
    sd = [d for d in bdays if sg["start"] <= d <= end]
    base = dict(pnl); bls = dict(LS); last = {p["t"]: p["px0"] for p in sg["positions"]}
    for d in sd:
        cur = {}; ls = {"long": 0.0, "short": 0.0}
        for p in sg["positions"]:
            S = PX.get(p["t"]) or series(p["t"]); px = S.get(d, last[p["t"]]); last[p["t"]] = px
            v = p["shares"] * (1 if p["w"] > 0 else -1) * (px - p["px0"]); cur[p["t"]] = cur.get(p["t"], 0) + v
            ls["long" if p["w"] > 0 else "short"] += v
            side[p["t"]] = "long" if p["w"] > 0 else "short"; meta[p["t"]] = TA.get(p["t"]) or p.get("ta")
        for t in set(base) | set(cur): pnl[t] = base.get(t, 0) + cur.get(t, 0)
        for s in LS: LS[s] = bls[s] + ls[s]
        nav[d] = NAV0 + LS["long"] + LS["short"]
book = None
if nav and MKS:
    mk = {m["d"]: m for m in MKS}; ds = [m["d"] for m in MKS]; last = MKS[-1]
    mret = []
    for mo in sorted({d[:7] for d in ds}):
        prevd = [d for d in ds if d[:7] < mo]; dm = [d for d in ds if d[:7] == mo][-1]
        n0 = mk[prevd[-1]]["nav"] if prevd else NAV0; x0 = 1 + (mk[prevd[-1]]["xbi"] or 0) if prevd else 1.0
        mret.append({"m": mo, "ret": round(mk[dm]["nav"] / n0 - 1, 4), "xbi": round((1 + (mk[dm]["xbi"] or 0)) / x0 - 1, 4), "to": dm, "from": prevd[-1] if prevd else inc})
    # Dec 15 2026: the book holds 20 at a time; names leave at a rebalance. exit = the start of the first segment without the name
    cur_t = {p["t"] for p in SEG[-1]["positions"]}; held_in = collections.defaultdict(list)
    for k, sg in enumerate(SEG):
        for p in sg["positions"]: held_in[p["t"]].append(k)
    def exit_d(t):
        if t in cur_t or not held_in.get(t): return None
        k = max(held_in[t]); return SEG[k + 1]["start"] if k + 1 < len(SEG) else None
    MC = {r["ticker"]: r.get("mc") for r in json.load(open(root / "data/data.json"))}
    P = sorted(({"t": t, "side": side[t], "pnl": round(v), "ta": meta.get(t), "clu": clu(meta.get(t)), "exit": exit_d(t), "mc": round(MC[t]) if MC.get(t) else None} for t, v in pnl.items()), key=lambda z: z["pnl"])
    area = collections.defaultdict(float)
    for z in P: area[z["clu"]] += z["pnl"]
    other = round((last["long"] + last["short"] + last.get("hedge", 0)) - sum(z["pnl"] for z in P))
    book = {"inception": inc, "to": last["d"], "nav0": NAV0, "nav": last["nav"], "ret": round(last["ret"], 4), "xbi": round(last["xbi"] or 0, 4),
            "long": last["long"], "short": last["short"], "months": mret, "top": P[::-1][:5], "bottom": P[:5], "pos": P[::-1],
            "by_area": sorted(({"k": k, "pnl": round(v)} for k, v in area.items()), key=lambda z: z["pnl"]), "n_names": len(P),
            "other": other, "rebalances": len(SEG) - 1, "reb_dates": [sg["start"] for sg in SEG[1:]],
            "per_seg": max(len(sg["positions"]) for sg in SEG), "n_now": len(cur_t)}
json.dump({"built": dt.date.today().isoformat(), "asof": LAST, "months": out_m, "book": book}, open(root / "data/monthly-review.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(f"monthly review: {len(out_m)} months to {LAST}; book {book['ret']*100:+.1f}% vs XBI {book['xbi']*100:+.1f}% since {inc}" if book else f"monthly review: {len(out_m)} months")
