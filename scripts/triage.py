"""Daily triage of new company news (Dec 17 2026) -> data/daily-triage.json.
Every 8-K / 8-K/A / 6-K filed since the last run (press-release headline + opening lines, item codes) and every price shock
(one-day move >= 15% vs XBI, or >= 2.5x the name's typical daily move and >= 8%) is sorted into:
  tier 1 "update inputs": data readout, FDA action (approval, CRL, filing acceptance, AdCom, clinical hold), M&A / takeover,
         financing that changes runway (offering, PIPE, registered direct, ATM, debt, royalty deal, voucher sale), trial halt /
         discontinuation, partnership ended, CEO/CFO exit, strategic review / wind-down, going concern / delisting;
  tier 2 "worth a look": partnership / licence, trial start, conference data without topline, designations, guidance,
         Nasdaq notices, restructuring, unexplained price shocks, unclassified press releases on names we have a view on;
  tier 3 "routine": results with no news, inducement grants, meetings and governance, investor conferences.
Priority: held in the book > Top-20 / strong calls > long / short > the rest.
Run: python3 scripts/triage.py [--since YYYY-MM-DD]   (default: the previous run's date, else 3 days ago)"""
import json, re, sys, time, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
ARGS = sys.argv[1:]; sys.argv = [sys.argv[0]]
src = (root / "scripts/postmortem.py").read_text()
ns = {"__file__": str(root / "scripts/postmortem.py")}; exec(compile(src[:src.find("snaps = sorted(")], "pm_helpers", "exec"), ns)
OUT = root / "data/daily-triage.json"
prev = json.load(open(OUT)) if OUT.exists() else {}
today = dt.date.today().isoformat()
since = ARGS[ARGS.index("--since") + 1] if "--since" in ARGS else (prev.get("run") if prev.get("run") and prev.get("run") < today else (dt.date.today() - dt.timedelta(days=3)).isoformat())
SEEN = root / "data/daily-triage-seen.json"
seen = set(json.load(open(SEEN)) if SEEN.exists() else prev.get("seen", []))
D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive"]
BK = json.load(open(root / "data/book.json")); held = {p["t"]: p.get("side") for p in BK.get("positions", [])}
TI = (json.load(open(root / "data/tradeinfo.json")).get("rows") or {}) if (root / "data/tradeinfo.json").exists() else {}

def prio(r):
    c = r.get("call") or ""
    if r["ticker"] in held: return 0
    if c in ("STRONG BUY", "STRONG SHORT"): return 1
    if c in ("LONG", "SHORT"): return 2
    return 3

R = lambda p: re.compile(p, re.I)
# tier 1 kinds, tested on the HEADLINE first; only the data / halt / FDA-action patterns are trusted in the opening lines
T1 = [("M&A", R(r"to (?:be )?acquire\b|acquisition of (?!own shares)|\bmerger\b|tender offer|business combination|take[- ]?over|to be acquired|definitive agreement to")),
      ("financing", R(r"public offering|pricing of|priced .{0,30}offering|private placement|\bPIPE\b|registered direct|at[- ]the[- ]market|term loan|debt facility|credit (?:facility|agreement)|royalty (?:financing|monetiz|purchase)|(?:sells?|sale of) .{0,40}(?:priority review voucher|\bPRV\b)|voucher sale|convertible notes")),
      ("FDA", R(r"(?:FDA|EMA|MHRA|NMPA|PMDA|European Commission)\b.{0,40}(?:approv(?:al|es|ed)|accept)(?!.{0,20}to (?:initiate|begin|start))|\bapprov(?:al|ed) (?:of|for|in)\b|granted approval|complete response|\bCRL\b|accept(?:s|ed|ance)? .{0,40}(?:NDA|BLA|MAA|marketing application)|PDUFA|advisory committee|\bAdCom\b|clinical hold|refuse to file")),
      ("data", R(r"topline|top-line|primary (?:\w+ )?endpoint|positive (?:\w+ ){0,3}results|positive (?!preclinical|nonclinical)(?:[\w/.-]+ ){0,6}(?:data|results)\b|did not meet|not met|met (?:its|the|both|all) (?:\w+ )?(?:primary|endpoint)|statistically significant|(?:positive|negative) .{0,40}(?:results|data) .{0,40}(?:phase (?:2|3|ii|iii)|pivotal|registrational)|phase (?:2|3|ii|iii)\b.{0,60}(?:results|data)|interim (?:analysis|data|results)|futility")),
      ("halt", R(r"discontinu|terminat(?:e|es|ed|ion) .{0,40}(?:trial|study|program|development|collaboration|agreement)|paus(?:e|es|ed|ing) .{0,40}(?:trial|study|dosing|enrollment)|clinical hold|ends? .{0,20}collaboration")),
      ("exec exit", R(r"(?:chief executive officer|\bCEO\b|chief financial officer|\bCFO\b|founder).{0,60}(?:resign|depart|step(?:s|ping)? down|leav(?:e|es|ing)|retire)|(?:resign|depart|step(?:s|ping)? down|leadership transition|retire).{0,60}(?:chief executive|\bCEO\b|chief financial|\bCFO\b|president)?")),
      ("strategic review", R(r"strategic (?:alternatives|review|options)|wind[- ]down|liquidat|dissolution")),
      ("going concern", R(r"going concern|delisting determination|suspend(?:ed)? trading"))]
LEAD_T1 = {"data", "halt", "FDA"}
T2 = [("management change", R(r"appoint|names? .{0,30}(?:chief|officer|president)|joins as|promot")),
      ("trial start", R(r"first patient|initiat(?:es|ed|ion|e)\b|dos(?:es|ed) first|enrollment|IND (?:clearance|submission|cleared)|submits IND|clinical trial application|approval to initiate|sites? .{0,20}(?:initiated|activated)")),
      ("partnership", R(r"licen[cs]e|collaborat|partnership|co-develop|option agreement")),
      ("conference data", R(r"present(?:s|ed)?\b|poster|oral presentation|congress|\bASH\b|\bASCO\b|\bESMO\b|\bAASLD\b|\bCTAD\b|\bEASD\b|\bEADV\b|\bSABCS\b|preliminary data|updated .{0,30}data|clinical data|phase 1")),
      ("designation", R(r"breakthrough therapy|fast track|orphan drug|rare pediatric|\bPRIME designation|\bRMAT\b")),
      ("buyback", R(r"repurchase|buyback|acquisition of own shares")),
      ("guidance", R(r"guidance|reaffirm|outlook|cash runway|extends? .{0,20}runway")),
      ("restructuring", R(r"restructur|reduction in force|workforce|reorganiz")),
      ("listing notice", R(r"Nasdaq|minimum bid|listing (?:rule|requirement|deficiency)|reverse (?:stock )?split"))]
T3 = R(r"inducement|annual meeting|special meeting|shareholder|stockholder|bylaws|indemnif|redomestic|compensat|board of directors|to participate in|fireside|investor conference|will (?:host|present at)|corporate presentation|investor presentation|financial results|quarter(?:ly)? .{0,20}results|business update")
ITEM_T1 = {"1.02": "partnership ended", "2.01": "M&A", "1.03": "going concern"}

def classify(h, lead, items):
    it = [x.strip() for x in (items or "").split(",") if x.strip()]
    hk = next((k for k, rx in T1 if rx.search(h)), None)
    if hk == "exec exit" and re.search(r"appoint|names? |joins", h, re.I) and not re.search(r"resign|depart|step|retire|leav", h, re.I): hk = None
    if hk: return 1, hk
    if T3.search(h) and not re.search(r"topline|primary endpoint|approv|offering|acquire|merger", h, re.I): return 3, "routine"
    h2 = next((k for k, rx in T2 if rx.search(h)), None)
    if h2: return 2, h2
    lk = next((k for k, rx in T1 if k in LEAD_T1 and rx.search(lead[:600])), None)
    if lk and not re.search(r"financial results|quarter|corporate presentation", h + lead[:200], re.I): return 1, lk
    ik = next((ITEM_T1[i] for i in it if i in ITEM_T1), None)
    if ik: return 1, ik
    if "5.02" in it and re.search(r"chief executive|\bCEO\b|chief financial|\bCFO\b", lead[:600], re.I) and re.search(r"resign|depart|step(?:s|ping)? down|retire|terminat", lead[:600], re.I): return 1, "exec exit"
    l2 = next((k for k, rx in T2 if rx.search(lead[:400])), None)
    if l2: return 2, l2
    if "1.01" in it: return 2, "material agreement"
    if "3.01" in it: return 2, "listing notice"
    if set(it) & {"7.01", "8.01"}: return 2, "other news"
    return 3, "routine"

BOILER = re.compile(r"^(?:.*?(?:Exhibit|EX-) ?99\.\d\s*)|^(?:6-K \S+ \S+ 6-K .*?(?:Washington, D\.?C\.? 20549|COMMISSION)\s*)|^(?:PRESS RELEASE(?:,)? DATED [A-Z]+ \d+, \d{4}\s*)|^(?:ISSUED BY .*? ON [A-Z]+ \d+, \d{4}\s*)|^(?:EdgarFiling\s*)|^(?:DATED [A-Z]+ \d+, \d{4}\s*)", re.I)
def tidy(h):
    h = re.sub(r"\s+", " ", h or "").strip()
    for _ in range(3):
        m = BOILER.match(h)
        if not m or m.end() == 0 or m.end() > 260: break
        h = h[m.end():].strip()
    h = re.sub(r"^[\W_]+", "", h)
    if re.match(r"(?:\S+ ){0,3}(?:Contacts?|For Investors|Investor Contact|Media Contact)\b", h, re.I) or re.match(r"8-K \S", h): return ""
    h = re.sub(r"^(?:[A-Z] ){3,}[A-Z]\s*", "", h)                     # spaced-out banners ("A S X A N N O U N C E M E N T")
    h = re.sub(r"^.{0,60}?(?:Börse Frankfurt|Frankfurt Stock Exchange): ?\S+\s*", "", h)   # ASX / dual-listing header
    h = re.sub(r"^(?:[A-Z]{2,}+ ?){3,}(?=[A-Z][a-z])", "", h)  # other all-caps banners
    return h

def fresh_subs(cik):
    f = root / f"cache/8k/sub_{cik}.json"
    if not f.exists() or time.time() - f.stat().st_mtime > 3600 * 18:
        s = ns["get"](f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
        if s: f.write_text(s)

def clean(s, n, whole=False):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    if whole and len(s) >= 100 and not re.search(r"[.!?)\]%\d®™]$", s):
        # stored headlines are cut mid-word at a fixed length: end on the last complete bullet / word, without a dangling
        # preposition ("… Study of")
        m = s.rfind(" • "); s = s[:m] if m > 60 else s.rsplit(" ", 1)[0]
        s = re.sub(r"(?:\s+(?:of|in|for|the|and|to|with|from|at|on|a|an|its|as|by|set|date|target))+$", "", s.rstrip(" ,;:(–-"), flags=re.I)
    if len(s) <= n: return s
    cut = s[:n]; m = max(cut.rfind(". "), cut.rfind("; "))
    return (cut[:m + 1] if m > n * 0.5 else cut.rsplit(" ", 1)[0]).rstrip(" ,;:(")

XB = dict(ns["series"]("XBI"))
def shock(t):
    S = ns["series"](t); out = []
    vol = (TI.get(t) or {}).get("vol60") or 0.7; dvol = vol / 252 ** 0.5
    for (d0, c0), (d1, c1) in zip(S, S[1:]):
        if d1.isoformat() < since or not c0: continue
        x0, x1 = XB.get(d0), XB.get(d1); xr = (x1 / x0 - 1) if x0 and x1 else 0
        m = c1 / c0 - 1 - xr
        if abs(m) >= 0.15 or (abs(m) >= 2.5 * dvol and abs(m) >= 0.08): out.append((d1.isoformat(), m))
    return out

rows = []; seen_now = set(seen)
for n, r in enumerate(D):
    t = r["ticker"]; cik = ns["CIK"].get(t)
    if t == "ACHV": cik = cik or ns["CIK"].get("QUIT")
    F = []
    if cik:
        try: fresh_subs(cik)
        except Exception: pass
        try: F = [f for f in ns["filings"](t) if f["date"] >= since]
        except Exception: F = []
    base = {"t": t, "call": r.get("call"), "held": held.get(t), "prio": prio(r)}
    fdays = set()
    for f in F:
        a = f["acc"].replace("-", ""); url = f"https://www.sec.gov/Archives/edgar/data/{int(f['cik'])}/{a}/"
        try: h, body = ns["headline"](f, lead=True)
        except Exception: h, body = "", ""
        h = h or ""; body = body or ""
        lead = body[len(h):] if body.startswith(h) else body
        h = tidy(h) or tidy(lead[:200]); lead = tidy(lead); hfull = h
        # the lead repeats the headline and the dateline: keep only what comes after them
        DL = re.compile(r"\s*(?:[A-Z][A-Za-z.]+,? ){1,4}(?:[A-Z]{2}|[A-Z][a-z]+\.?,?)? ?\(?(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{1,2},? \d{4}\)? ?(?:\((?:GLOBE NEWSWIRE|BUSINESS WIRE|PR NEWSWIRE|PRNewswire|ACCESSWIRE)\))?\s*(?:--|–|—|-)?\s*")
        mh = DL.search(h)
        if mh and mh.start() > 30: h = h[:mh.start()].strip()
        k = h[:50]; ix = lead.find(k) if k else -1
        if ix >= 0:
            cp = ix + len(hfull) if lead[ix:ix + len(hfull)] == hfull else ix + len(k)
            while 0 < cp < len(lead) and lead[cp - 1].isalnum() and lead[cp].isalnum(): cp -= 1   # never start mid-word
            lead = lead[cp:]
            ml = DL.search(lead[:400])
            lead = lead[ml.end():] if ml else lead
        mt = re.search(r"\btoday (?:announced|reported|provided)|(?:announced|reported) today", lead[:500])
        if mt: lead = re.sub(r"^(?:\s|,|:|that\b)+", "", lead[mt.end():])
        lead = re.sub(r"^[^A-Za-z0-9$+−-]+", "", lead).strip()
        lead = lead[:1].upper() + lead[1:]
        tier, kind = classify(h, lead, f.get("items"))
        if not h and not lead.strip():
            its = set((f.get("items") or "").split(","))
            tier, kind = (2, "filing, no press release (items " + (f.get("items") or "") + ")") if (its & {"1.01", "1.02", "2.01", "3.01", "5.02"}) and base["prio"] <= 2 else (3, "routine")
        if tier == 2 and kind in ("other news", "conference data", "management change", "buyback", "guidance") and base["prio"] == 3: tier = 3
        fdays.add(f["date"])
        rows.append(dict(base, tier=tier, kind=kind, d=f["date"], items=f.get("items"), h=clean(h, 180, True) or "(no headline)",
                         lead=clean(lead, 220), url=url, new=url not in seen))
        seen_now.add(url)
    for d, m in (shock(t) if XB else []):   # no XBI in the cache: moves vs XBI cannot be measured (Dec 18 2026)
        near = [x for x in rows if x["t"] == t and x.get("d") and abs((dt.date.fromisoformat(x["d"]) - dt.date.fromisoformat(d)).days) <= 1]
        if near:
            for x in near: x["move"] = round(m, 4)
            continue
        rows.append(dict(base, tier=2, kind="price shock", d=d, h=f"{m * 100:+.0f}% vs XBI in one day, no company filing", lead="", url="", move=round(m, 4), new=True))
    if n % 50 == 0: print("  ", n, t, len(rows), flush=True)
if not XB:   # Dec 18 2026: keep the previous run's price shocks (and moves on filing rows) rather than raw moves mislabelled "vs XBI"
    print("   no XBI prices in cache/prices: price shocks carried over from the previous run", flush=True)
    pm = {x.get("url"): x["move"] for x in prev.get("rows", []) if x.get("url") and x.get("move") is not None}
    for x in rows:
        if x.get("url") in pm: x["move"] = pm[x["url"]]
    rows += [x for x in prev.get("rows", []) if x.get("kind") == "price shock" and (x.get("d") or "") >= since]
for x in rows:
    rr = next((max(str(r.get("inputs_reviewed") or ""), str(r.get("last_verified") or ""), str((r.get("inputs") or {}).get("date") or "")) for r in D if r["ticker"] == x["t"]), "")
    x["reflected"] = bool(x.get("d") and rr and rr >= x["d"] and x["kind"] != "price shock")
rows.sort(key=lambda x: (x["tier"], x["prio"], x.get("d") or "", x["t"]), reverse=False)
rows.sort(key=lambda x: (x["tier"], x["prio"], -(int((x.get("d") or "0").replace("-", "")))))
cnt = {k: sum(1 for x in rows if x["tier"] == k) for k in (1, 2, 3)}
json.dump({"run": today, "since": since, "counts": cnt, "rows": rows}, open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(sorted(seen_now)[-3000:], open(SEEN, "w"))
# Dec 18 2026 (blind audit: inputs left stale after news on names outside the book): every tier-1 filing is also kept in a
# rolling 120-day log, data/tier1-log.json, which scripts/stale_scan.py reads to flag ANY name whose inputs predate it.
LOG = root / "data/tier1-log.json"
log = json.load(open(LOG)) if LOG.exists() else {"rows": []}
have = {x.get("url") for x in log.get("rows", []) if x.get("url")}
keep_from = (dt.date.today() - dt.timedelta(days=120)).isoformat()
log["rows"] = [x for x in log.get("rows", []) if (x.get("d") or "") >= keep_from] + [
    {k: x.get(k) for k in ("t", "d", "kind", "h", "lead", "url")} for x in rows if x["tier"] == 1 and x.get("url") and x["url"] not in have]
log["rows"].sort(key=lambda x: (x.get("d") or "", x.get("t") or "")); log["built"] = today
json.dump(log, open(LOG, "w"), ensure_ascii=False, separators=(",", ":"))

print(f"triage since {since}: tier1 {cnt[1]} · tier2 {cnt[2]} · tier3 {cnt[3]}")
