"""Turn cached 13F filings (scripts/fetch_13f.py) into fund analytics -> data/13f.json.

1. Map CUSIPs to our tickers: (a) issuer name matched to our company names (covered + parked), (b) confirmed or added by
   matching a fund's reported share count to the Yahoo top-holder share count for the same company and quarter.
2. Per fund and quarter: total 13F book, biotech book (our universe), positions.
3. Holding period: average length of each position's run of consecutive quarters (runs still open at the latest filing,
   or already open at the earliest, are censored, so the figure is a floor, shown with >=).
4. Turnover: new + exited positions per quarter / average positions.
5. Copy-the-book return: buy each quarter's reported biotech holdings (value-weighted) at that quarter-end and hold to the next
   quarter-end; chained over the last 4 and 8 quarters, vs XBI. The standard way to judge 13F skill without look-ahead.
6. Specialist pool: total biotech book of all specialist funds per quarter."""
import json, re, pathlib, difflib, collections, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
C = root / "cache/13f"
CIK = json.load(open(C / "ciks.json"))
EXTRA = json.load(open(root / "data/specialists-extra.json"))["funds"] if (root / "data/specialists-extra.json").exists() else {}
for _n, _c in EXTRA.items(): CIK.setdefault(_n, _c)
D = json.load(open(root / "data/data.json")); PK = json.load(open(root / "data/parked-data.json")); PK = PK["rows"] if isinstance(PK, dict) else PK
H = json.load(open(root / "data/holders-baked.json"))
PQ = json.load(open(root / "data/priceq-baked.json")); QL = PQ["quarters"]; PR = PQ["prices"]
tpl = (root / "pipeline/template.html").read_text(encoding="utf-8")
NICK = json.loads(re.search(r"const SPECIALIST_NICKNAMES=(\{.*?\});", tpl).group(1))

def qlab(period):  # 2026-09-30 -> 3Q26
    y, m = int(period[:4]), int(period[5:7]); return f"{(m - 1) // 3 + 1}Q{str(y)[2:]}"
STOP = r"\b(inc|incorporated|corp|corporation|co|company|ltd|limited|plc|ag|sa|nv|n v|se|holdings?|hldgs?|group|the|class [a-z]|cl [a-z]|com|ord|shs|adr|ads|sponsored|new|de|del)\b"
def nn(s): return re.sub(r"\s+", " ", re.sub(STOP, " ", re.sub(r"[^a-z0-9 ]", " ", re.sub(r"<!\[CDATA\[|\]\]>", "", s or "").lower()))).strip()

names = {}
for r in D + PK:
    for k in ("name", "nick"):
        if r.get(k): names.setdefault(nn(r[k]), r["ticker"])
NK = list(names)

# ---- load filings
F = {}   # fund -> {quarter: rows}
for fund, cik in CIK.items():
    if not cik: continue
    d = C / str(cik)
    if not d.exists(): continue
    for f in d.glob("*.json"):
        x = json.load(open(f)); F.setdefault(fund, {})[qlab(x["period"])] = x["rows"]

BIGC = json.load(open(C / "big_ciks.json")) if (C / "big_ciks.json").exists() else {}
BIG = {}
for fund, cik in BIGC.items():
    d = C / str(cik)
    if not d.exists(): continue
    fs = sorted(d.glob("*.json"))
    if fs: x = json.load(open(fs[-1])); BIG[fund] = (qlab(x["period"]), x["rows"])
# ---- CUSIP -> ticker
cmap, cname = {}, {}
for fund, Q in F.items():
    for q, rows in Q.items():
        for nm, cu, sh, v in rows: cname.setdefault(cu, nm)
for fund, (q, rows) in BIG.items():
    for nm, cu, sh, v in rows: cname.setdefault(cu, nm)
for cu, nm in cname.items():
    k = nn(nm)
    if k in names: cmap[cu] = names[k]; continue
    m = difflib.get_close_matches(k, NK, n=1, cutoff=0.92)
    if m: cmap[cu] = names[m[0]]
# share-count confirmation against Yahoo top holders: only for unmapped CUSIPs whose issuer name loosely matches the company
TN = {r["ticker"]: nn(r.get("name") or r.get("nick") or "") for r in D + PK}
added = 0
for t, h in H.items():
    for row in h.get("rows", []):
        fund, sh = row.get("name"), row.get("shares") or 0
        if fund not in F or not sh: continue
        for q in ("2Q26", "3Q26", "1Q26"):
            for nm, cu, s2, v in F[fund].get(q, []):
                if cu in cmap or not s2 or abs(s2 - sh) / sh > 0.001: continue
                if difflib.SequenceMatcher(None, nn(nm), TN.get(t, "")).ratio() >= 0.5:
                    cmap[cu] = t; added += 1
# Reject mappings whose issuer name doesn't start like the company's name or nickname (the fuzzy and share-count
# matches produced e.g. Terns -> NKTR, iRhythm -> RYTM, PTC Inc -> PTCT). Known renames are allowed explicitly.
RENAMED = {"16385C203": "COAG"}   # Chemomab -> Hemab (reverse merger)
L4 = lambda x: re.sub(r"[^a-z]", "", re.sub(r"<!\[CDATA\[", "", (x or "").lower()))[:4]
TNAME = {r["ticker"]: (L4(r.get("name")), L4(r.get("nick")), L4((re.search(r"formerly ([A-Za-z][\w .-]+)", r.get("name") or "") or [None, ""])[1])) for r in D + PK}
def okmap(cu, raw, t): return RENAMED.get(cu) == t or L4(raw) in [x for x in TNAME.get(t, ()) if x]
bad = [cu for cu, t in cmap.items() if not okmap(cu, cname.get(cu), t)]
for cu in bad: del cmap[cu]
print(len(cname), "CUSIPs seen;", len(cmap), "mapped to our tickers;", added, "added by share-count match;", len(bad), "rejected as name mismatches")

def px(t, q):
    p = PR.get(t); i = QL.index(q) if q in QL else None
    return p[i] if p and i is not None and i < len(p) else None
def nextq(q):
    n, y = int(q[0]), int(q[2:]); return f"{n % 4 + 1}Q{y + (1 if n == 4 else 0):02d}"

bench = (json.load(open(root / "data/investors.json")).get("xbi_q") or {})
TR = None
try: TR = None
except Exception: pass

# Map CUSIPs seen in SEC's full 13F data set before building fund books, so a holding whose CUSIP only appears there
# (e.g. TCGX's Abivax ADRs, Samsara's Scholar Rock) is not dropped. Short issuer names need a biotech word to match

def _bulk_qend():
    # Dec 14 2026: the bulk data set's quarter (was hard-coded to Jun 30 2026). Most common PERIODOFREPORT in SUBMISSION.tsv.
    import csv as _c, collections as _co, datetime as _d
    f = root / "cache/13f_bulk/q2/SUBMISSION.tsv"
    try:
        with open(f) as fh:
            rd = _c.reader(fh, delimiter="\t"); ix = {h: i for i, h in enumerate(next(rd))}
            p = _co.Counter(row[ix["PERIODOFREPORT"]] for row in rd).most_common(1)[0][0]
        d = _d.datetime.strptime(p.title(), "%d-%b-%Y").date()
    except Exception: d = _d.date(2026, 6, 30)
    return d, f"{(d.month - 1)//3 + 1}Q{str(d.year)[2:]}", int(_d.datetime(d.year, d.month, d.day, tzinfo=_d.timezone.utc).timestamp())
BQD, BQ, BTS = _bulk_qend()
# (stops "TREX INC" matching a company whose name strips to "trex").
BIOW = re.compile(r"thera|pharm|bio|gene|medic|scien|oncol|immun|health|rx|cell|cure|vax", re.I)
if (root / "cache/13f_bulk/q2/INFOTABLE.tsv").exists():
    import csv as _csv
    _csv.field_size_limit(10**9); _seen = set(); pre_added = 0
    with open(root / "cache/13f_bulk/q2/INFOTABLE.tsv") as fh:
        rd = _csv.reader(fh, delimiter="\t"); ix = {h: i for i, h in enumerate(next(rd))}
        for row in rd:
            cu = row[ix["CUSIP"]].upper()
            if cu in cmap or cu in _seen: continue
            _seen.add(cu); raw = row[ix["NAMEOFISSUER"]]; k = nn(raw)
            if k in names and (len(k) >= 8 or BIOW.search(raw)) and okmap(cu, raw, names[k]): cmap[cu] = names[k]; pre_added += 1
    # Price check on every mapping (Nov 26 2026): the median value/shares for a CUSIP across all Jun 30 filers is its Jun 30
    # price. If it is far from our Jun 30 close for the mapped ticker (and no split since explains it), the CUSIP belongs
    # to a different company with a similar name (e.g. Compass Pathways mapped to Compass Therapeutics).
    import statistics as _st
    _pc = {}
    with open(root / "cache/13f_bulk/q2/INFOTABLE.tsv") as fh:
        rd = _csv.reader(fh, delimiter="\t"); ix = {h: i for i, h in enumerate(next(rd))}
        for row in rd:
            cu = row[ix["CUSIP"]].upper()
            if cu not in cmap or row[ix["PUTCALL"]] or row[ix["SSHPRNAMTTYPE"]] != "SH": continue
            try:
                v, sh = float(row[ix["VALUE"]]), float(row[ix["SSHPRNAMT"]])
                if v > 0 and sh > 0: _pc.setdefault(cu, []).append(v / sh)
            except ValueError: pass
    def _split_factor(t):
        f = root / f"cache/prices/{t}.json"; fac = 1.0
        try:
            ev = (json.load(open(f))["chart"]["result"][0].get("events") or {}).get("splits", {})
            for x in ev.values():
                if x["date"] > BTS: fac *= x["numerator"] / x["denominator"]      # after the bulk quarter end
        except Exception: pass
        return fac
    _bad = []
    for cu, obs in _pc.items():
        t = cmap[cu]; ours = px(t, BQ)
        if len(obs) < 2 or not ours: continue
        r_ = ours / _st.median(obs) * _split_factor(t)
        if not (0.5 <= r_ <= 2.0): _bad.append((cu, t, round(_st.median(obs), 2), ours))
    for cu, t, a, b_ in _bad: del cmap[cu]
    print("price check removed", len(_bad), "CUSIP mappings:", [(t, cu, a, b_) for cu, t, a, b_ in _bad][:15])
    print("pre-mapped", pre_added, "CUSIPs from the bulk data set")
out, pool = [], collections.Counter()
spec = set(json.loads(re.search(r"const SPECIALIST_INVESTORS=new Set\((\[.*?\])\);", tpl).group(1))) | set(EXTRA)
seen_cik = set()
# Suvretta Capital now files as Montanova Capital under the same CIK (1569064); one fund, listed once
ORDER = sorted(F.items(), key=lambda kv: kv[0].startswith("Suvretta"))
for fund, Q in ORDER:
    if str(CIK.get(fund)) in seen_cik: continue                           # same filer listed under two names
    seen_cik.add(str(CIK.get(fund)))
    qs = sorted(Q, key=lambda q: (int(q[2:]), int(q[0])))
    qs = [q for q in qs if int(q[2:]) * 4 + int(q[0]) >= 24 * 4 + 3]       # last 9 quarters only (3Q24 on)
    if len(qs) < 4 or qs[-1] not in ("2Q26", "3Q26"): continue            # skip stale filers and one-off matches
    book = {}
    for q in qs:
        b = collections.Counter()
        for nm, cu, sh, v in Q[q]:
            t = cmap.get(cu)
            if t: b[t] += v
        book[q] = b
    aum = {q: sum(r[3] for r in Q[q]) for q in qs}
    bio = {q: sum(book[q].values()) for q in qs}
    if fund in spec:
        for q in qs: pool[q] += bio[q]
    # holding runs
    runs, cur = [], {}
    for i, q in enumerate(qs):
        held = set(t for t, v in book[q].items() if v > 0)
        for t in list(cur):
            if t not in held: runs.append((cur.pop(t), False))     # closed run
        for t in held:
            if t in cur: cur[t] += 1
            else: cur[t] = 1
    open_runs = [(n, True) for n in cur.values()]
    allr = runs + open_runs
    hold = sum(n for n, _ in allr) / len(allr) if allr else None
    # turnover
    tv = []
    for a, b in zip(qs, qs[1:]):
        A, B = set(book[a]), set(book[b]); avg = (len(A) + len(B)) / 2 or 1
        tv.append((len(B - A) + len(A - B)) / 2 / avg)
    turn = sum(tv) / len(tv) if tv else None
    # copy-the-book returns
    rq = {}
    for q in qs:
        n = nextq(q); w = book[q]; tot = 0; acc = 0
        for t, v in w.items():
            p0, p1 = px(t, q), px(t, n)
            if p0 and p1: acc += v * (p1 / p0 - 1); tot += v
        if tot > 0 and n in QL: rq[n] = acc / tot
    def chain(k):
        L = sorted(rq, key=lambda q: (int(q[2:]), int(q[0])))[-k:]
        if len(L) < k: return None, None
        r = 1; x = 1
        for q in L:
            r *= 1 + rq[q]
            p = [qq for qq in bench if qq == q]; pq = None
            for qq in bench:
                if nextq(qq) == q: pq = qq
            if pq and bench.get(q) and bench.get(pq): x *= bench[q] / bench[pq]
        return r - 1, x - 1
    r4, x4 = chain(4); r8, x8 = chain(8)
    steps = [q for q in qs if nextq(q) in QL][-4:]
    pr4 = {}
    for t in set().union(*[set(book[q]) for q in steps]) if steps else []:
        acc, ok = 1.0, False
        for q in steps:
            if book[q].get(t):
                p0, p1 = px(t, q), px(t, nextq(q))
                if p0 and p1: acc *= p1 / p0; ok = True
        if ok: pr4[t] = round(acc - 1, 4)
    # dollar P&L per position over the last four quarters (value at each filing x the next quarter's price change), for
    # the concentration view: how much of a fund's result comes from its few biggest winners and losers
    pnl4 = collections.Counter()
    for q in steps:
        for t, v in book[q].items():
            p0, p1 = px(t, q), px(t, nextq(q))
            if p0 and p1: pnl4[t] += v * (p1 / p0 - 1)
    # position history for the fund drill-down: value at each quarter-end ($K) and the trade in each quarter ($K):
    # end value − start value × price change, so price moves are removed (new position = its value; exit = −start × change)
    hist, trd = {}, {}
    keep = {t for q in qs for t, v in book[q].items() if v >= 1e6}
    for t in keep:
        hist[t] = [round(book[q].get(t, 0) / 1e3) for q in qs]
        row = [None]
        for a, b2 in zip(qs, qs[1:]):
            v0, v1 = book[a].get(t, 0), book[b2].get(t, 0)
            p0, p1 = px(t, a), px(t, b2)
            g = (p1 / p0) if (p0 and p1) else 1
            row.append(round((v1 - v0 * g) / 1e3))
        trd[t] = row
    last = qs[-1]
    out.append({"name": fund, "nick": NICK.get(fund), "spec": fund in spec, "cik": CIK[fund], "q": qs,
                "aum": {q: round(aum[q]) for q in qs}, "bio": {q: round(bio[q]) for q in qs}, "n": {q: len(book[q]) for q in qs},
                "hold": hold, "hold_cens": sum(1 for _, o in allr if o) / len(allr) if allr else None, "turn": turn,
                "rq": {q: round(v, 4) for q, v in rq.items()}, "r4": r4, "x4": x4, "r8": r8, "x8": x8,
                "top": [[t, round(v), pr4.get(t)] for t, v in book[last].most_common(10)], "pos": [[t, round(v), pr4.get(t)] for t, v in book[last].items()], "pnl4": {t: round(v) for t, v in pnl4.items() if abs(v) >= 1e5}, "hist": hist, "trd": trd, "last": last})
out.sort(key=lambda f: -(f["bio"].get(f["last"]) or 0))
# ---- who owns each company: shares held by type / shares outstanding (latest 13Fs, mostly Sep 30 2026)
PASS = {"BlackRock Inc (new)", "State Street", "Geode Capital", "Northern Trust", "Dimensional Fund Advisors", "Charles Schwab Investment Mgmt", "Norges Bank", "Vanguard Capital Management", "Vanguard Portfolio Management"}
BANK = {"Morgan Stanley", "Goldman Sachs", "JPMorgan Chase", "Bank of America", "Wells Fargo", "UBS Group"}
MQ = json.load(open(root / "data/mcq.json"))
def shares_out(t):
    r = MQ["rows"].get(t)
    if r:
        for v in reversed(r["sh"]):
            if v: return v
    d = next((x for x in D if x["ticker"] == t), None)
    return d["mc"] / d["price"] if d and d.get("mc") and d.get("price") else None
HOLD = collections.defaultdict(lambda: collections.Counter())   # ticker -> {category: shares}
WHO = collections.defaultdict(list)                              # ticker -> [(holder, shares, category)]
def add(fund, rows, cat):
    agg = collections.Counter()
    for nm, cu, sh, v in rows:
        t = cmap.get(cu)
        if t: agg[t] += sh
    for t, sh in agg.items(): HOLD[t][cat] += sh; WHO[t].append((NICK.get(fund) or fund, sh, cat))
GEN = {"Wellington Management Group, LLP", "Citadel Advisors Llc", "Balyasny Asset Management LP"}
for f in out:
    if f["spec"]: add(f["name"], F[f["name"]][f["last"]], "act" if f["name"] in GEN else "spec")
for fund, (q, rows) in BIG.items():
    add(fund, rows, "pass" if fund in PASS else "bank" if fund in BANK else "act")
STRAT = re.compile(r"\b(plc|pharma|pharmaceutical|novartis|roche|sanofi|gilead|amgen|abbvie|lilly|bristol|merck|pfizer|johnson & johnson|takeda|astellas|regeneron|biogen|astrazeneca|gsk|bayer|daiichi|eisai|otsuka|vertex|novo nordisk|servier|ipsen|lundbeck|ono|chugai|jazz|incyte)\b", re.I)
own = {}
for r in D:
    t = r["ticker"]
    if r.get("ta") == "Acquired / Inactive" or not r.get("mc"): continue
    so = shares_out(t)
    if not so: continue
    c = HOLD.get(t, {})
    strat = 0
    for row in (H.get(t) or {}).get("rows", []):
        if STRAT.search(row.get("name") or "") and (row.get("name") not in spec): strat += (row.get("pct") or 0) / 100 * so
    o = {k: min(1, v / so) for k, v in c.items()}; o["strat"] = min(1, strat / so)
    tot = sum(o.values())
    if tot > 1: o = {k: v / tot for k, v in o.items()}
    top = sorted(WHO.get(t, []), key=lambda x: -x[1])[:6]
    own[t] = {"mc": r["mc"], **{k: round(v, 4) for k, v in o.items()}, "top": [[n, round(sh / so * 100, 1), c] for n, sh, c in top]}

# ---- complete institutional ownership from SEC's quarterly 13F data set (every filer), if downloaded to cache/13f_bulk/q2
BULK = root / "cache/13f_bulk/q2"; own_all = {}; bulk_period = None
if (BULK / "INFOTABLE.tsv").exists():
    import csv
    csv.field_size_limit(10**9)
    sub = {}
    for r in csv.DictReader(open(BULK / "SUBMISSION.tsv"), delimiter="\t"):
        if r["SUBMISSIONTYPE"] == "13F-HR": sub[r["ACCESSION_NUMBER"]] = (r["CIK"].lstrip("0"), r["PERIODOFREPORT"])
    per = collections.Counter(v[1] for v in sub.values()).most_common(1)[0][0]; bulk_period = per
    sub = {a: c for a, (c, p) in sub.items() if p == per}
    nm = {r["ACCESSION_NUMBER"]: r["FILINGMANAGER_NAME"] for r in csv.DictReader(open(BULK / "COVERPAGE.tsv"), delimiter="\t")}
    SPECCIK = {str(CIK[f["name"]]) for f in out if f["spec"] and f["name"] not in GEN}
    PASSRE = re.compile(r"vanguard|blackrock|state street|geode|northern trust|dimensional fund|charles schwab|norges|ishares|ssga", re.I)
    BANKRE = re.compile(r"morgan stanley|goldman sachs|jpmorgan|bank of america|wells fargo|ubs |citigroup|barclays|bnp|deutsche bank|royal bank of canada|td |raymond james|lpl financial|ameriprise", re.I)
    # map every bulk CUSIP to our tickers by issuer name (adds to cmap)
    acc = collections.defaultdict(collections.Counter); holders = collections.Counter(); seen = set()
    with open(BULK / "INFOTABLE.tsv") as fh:
        rd = csv.reader(fh, delimiter="\t"); hdr = next(rd); ix = {h: i for i, h in enumerate(hdr)}
        for row in rd:
            a = row[ix["ACCESSION_NUMBER"]]
            if a not in sub or row[ix["PUTCALL"]] or row[ix["SSHPRNAMTTYPE"]] != "SH": continue
            cu = row[ix["CUSIP"]].upper(); t = cmap.get(cu)
            if not t:
                if cu in seen: continue
                k = nn(row[ix["NAMEOFISSUER"]])
                if k in names and okmap(cu, row[ix["NAMEOFISSUER"]], names[k]): t = names[k]; cmap[cu] = t
                else: seen.add(cu); continue
            try: sh = float(row[ix["SSHPRNAMT"]] or 0)
            except ValueError: continue
            cik = sub[a]; fn = nm.get(a, "")
            cat = "spec" if cik in SPECCIK else "pass" if PASSRE.search(fn) else "bank" if BANKRE.search(fn) else "inst"
            acc[t][cat] += sh; holders[(t, cik)] += 1
    nh = collections.Counter(t for t, c in holders)
    qi = MQ["quarters"].index(BQ) if BQ in MQ["quarters"] else None
    for r in D:
        t = r["ticker"]
        if r.get("ta") == "Acquired / Inactive" or not r.get("mc") or t not in acc: continue
        so = (MQ["rows"].get(t, {}).get("sh") or [None] * 99)[qi] if qi is not None else None
        so = so or shares_out(t)
        if not so: continue
        o = {k: v / so for k, v in acc[t].items()}
        strat = (own.get(t) or {}).get("strat", 0); o["strat"] = strat
        tot = sum(o.values())
        if tot > 1: o = {k: v / tot for k, v in o.items()}
        own_all[t] = {"mc": r["mc"], "n": nh[t], **{k: round(v, 4) for k, v in o.items()}}
    print("bulk 13F", per, ":", len(sub), "filers;", len(own_all), "companies; CUSIPs mapped now", len(cmap))
    # ---- 5%+ holders from Schedule 13D/13G (data/13dg.json, scripts/fetch_13dg.py): adds owners that 13F misses
    # (venture funds and family offices that don't file 13F, founders and insiders, pharma partners). A holder whose name
    # matches a 13F filer is already counted above and is only listed. Percent of class is as of the holder's latest filing.
    DGP = root / "data/13dg.json"
    if DGP.exists():
        DG = json.load(open(DGP))["holders"]
        STOP = {"the", "inc", "llc", "lp", "l", "p", "ltd", "co", "corp", "corporation", "company", "group", "holdings", "management", "capital", "advisors", "advisers", "partners", "fund", "funds", "investment", "investments", "asset", "global", "and", "of", "plc", "sa", "ag", "nv", "trust"}
        def key(n):
            w = [x for x in re.sub(r"[^a-z0-9 ]", " ", (n or "").lower()).split() if x not in STOP and len(x) > 1]
            return " ".join(w[:2])
        F13 = {key(v) for v in nm.values() if key(v)}
        ENT = re.compile(r"\b(LLC|L\.?L\.?C|LP|L\.P|Inc|Corp|Ltd|Limited|plc|AG|SA|N\.V|GmbH|Fund|Funds|Trust|Partners|Capital|Management|Advisors|Advisers|Investments?|Holdings?|Group|Ventures?|Company|Foundation|Bank|Asset|Master|Associates|S\.?A\.?R\.?L|B\.V|Pte|Co\.)\b", re.I)
        today = dt.date.today()
        for t, L in DG.items():
            if t not in own_all: continue
            rows, extra = [], {"vc": 0.0, "insider": 0.0, "strat": 0.0}
            seenpd = set()  # the same stake reported by a fund and its owner in separate filings (same % and date) counts once
            for h in L:
                if not h.get("pct"): continue
                nmh = h["name"].strip(); k = key(nmh)
                age = (today - dt.date.fromisoformat(h["date"])).days
                if STRAT.search(nmh) and not re.search(r"capital|fund|partners|ventures|investment", nmh, re.I): cls = "strat"
                elif k and k in F13: cls = "13f"
                elif not ENT.search(nmh): cls = "insider"
                else: cls = "vc"
                pd_ = (round(h["pct"], 1), h["date"])
                if pd_ in seenpd: continue
                seenpd.add(pd_)
                rows.append([nmh, h["pct"], cls, h["date"], h["form"]])
                if cls != "13f" and age <= 550: extra[cls] += h["pct"] / 100
            # an individual reporting the same stake as an entity they control (e.g. a fund and its founder) counts once
            for rr in rows:
                if rr[2] == "insider" and any(q[2] in ("vc", "13f", "strat") and abs(q[1] - rr[1]) < 1 for q in rows):
                    if (today - dt.date.fromisoformat(rr[3])).days <= 550: extra["insider"] -= rr[1] / 100
                    rr[2] = "same"
            o = own_all[t]
            o["strat"] = round(max(o.get("strat", 0), extra["strat"]), 4)
            o["vc"] = round(extra["vc"], 4); o["insider"] = round(extra["insider"], 4)
            tot = sum(v for kk, v in o.items() if kk in ("spec", "pass", "inst", "bank", "strat", "vc", "insider"))
            if tot > 1:
                for kk in ("spec", "pass", "inst", "bank", "strat", "vc", "insider"):
                    if kk in o: o[kk] = round(o[kk] / tot, 4)
            o["dg"] = sorted(rows, key=lambda x: -x[1])[:12]
        print("13D/G merged:", len(DG), "companies;", sum(1 for t in own_all if own_all[t].get("vc") or own_all[t].get("insider")), "with non-13F 5%+ holders")
# ---- who is buying and selling: specialist position changes between each fund's last two 13Fs,
# measured as position value / company market cap at each quarter-end (split-proof; mcq.json has point-in-time caps)
IPO = {r.get("ticker") for r in (json.load(open(root / "data/ipo-data.json")).get("recent") or []) if (r.get("first_trade_date") or "") >= "2026-01-01"}
def mcq(t, q):
    r = MQ["rows"].get(t)
    if not r or q not in MQ["quarters"]: return None
    return r["mc"][MQ["quarters"].index(q)]
flow = collections.defaultdict(lambda: {"new": [], "add": [], "cut": [], "exit": [], "net": 0.0})
for f in out:
    if not f["spec"] or len(f["q"]) < 2: continue
    q1, q0 = f["q"][-1], f["q"][-2]
    def vbook(q):
        c = collections.Counter()
        for nm_, cu, sh, v in F[f["name"]][q]:
            t = cmap.get(cu)
            if t: c[t] += v
        return c
    a, b = vbook(q0), vbook(q1); who = f["nick"] or f["name"]
    for t in set(a) | set(b):
        m0, m1 = mcq(t, q0), mcq(t, q1)
        if not m0 or not m1: continue
        p0, p1 = a.get(t, 0) / m0, b.get(t, 0) / m1
        if p0 > 0.6 or p1 > 0.6: continue                       # bad match or unit error
        d = p1 - p0
        if p0 == 0 and p1 > 0: flow[t]["new"].append([who, round(p1 * 100, 2)])
        elif p1 == 0 and p0 > 0: flow[t]["exit"].append([who, round(p0 * 100, 2)])
        elif d > 0.001: flow[t]["add"].append([who, round(d * 100, 2)])
        elif d < -0.001: flow[t]["cut"].append([who, round(d * 100, 2)])
        flow[t]["net"] += d
for t, v in flow.items():
    v["net"] = round(v["net"] * 100, 2); v["ipo"] = t in IPO
    for k in ("new", "add", "cut", "exit"): v[k].sort(key=lambda x: -abs(x[1]))
json.dump({"built": dt.date.today().isoformat(), "funds": out, "pool": {q: round(v) for q, v in pool.items()},
           "cusips_mapped": len(cmap), "own": own, "own_all": own_all, "bulk_period": bulk_period, "flow": flow, "big_funds": sorted(BIG)}, open(root / "data/13f.json", "w"), separators=(",", ":"))
import statistics
for lo, hi, lab in [(0, 3e8, "<$300M"), (3e8, 1e9, "$300M-1B"), (1e9, 5e9, "$1-5B"), (5e9, 2e10, "$5-20B"), (2e10, 1e13, ">$20B")]:
    L = [o for o in own.values() if lo <= o["mc"] < hi]
    if L: print(lab, len(L), {k: round(statistics.median([o.get(k, 0) for o in L]) * 100) for k in ("spec", "pass", "act", "bank", "strat")})
print(len(out), "funds;", "pool by quarter ($B):", {q: round(v / 1e9) for q, v in sorted(pool.items(), key=lambda x: (int(x[0][2:]), int(x[0][0])))})
for f in out[:8]:
    print(f["nick"] or f["name"], f["last"], "bio $%.1fB" % (f["bio"][f["last"]] / 1e9), "of $%.1fB" % (f["aum"][f["last"]] / 1e9), "n", f["n"][f["last"]],
          "hold %.1fQ" % (f["hold"] or 0), "turn %.0f%%" % ((f["turn"] or 0) * 100), "r4", f["r4"] and round(f["r4"] * 100), "xbi4", f["x4"] and round(f["x4"] * 100))
json.dump(cmap, open(root / "cache/13f/cusip_map.json", "w"))  # reused by scripts/spec_coverage.py
