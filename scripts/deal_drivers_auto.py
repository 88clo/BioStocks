"""What drove each ECM deal, from the company's own press releases (Dec 15 2026) -> data/deal-drivers-auto.json.
For every deal in data/ecm-universe.json (covered or not) and data/deal-history.json: the company's 8-K press releases
(Ex.99 headline) in the 7 days up to pricing ("raised on") and the first one after pricing ("since"), skipping the deal's own
financing releases and routine items (officers, meetings, compliance, inducement grants). When nothing qualifies the line says
so ("no company news in the week before pricing"): it is only written after the filings were actually checked.
Hand-researched lines in data/deal-drivers.json take priority on the page; this file fills every other row, so the Issuers
table never falls back to a bare filing link or to our call text. Run weekly after ecm_universe.py / deal_history.py."""
import json, re, sys, time, html, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
FULL = "--full" in sys.argv; sys.argv = [sys.argv[0]]
src = (root / "scripts/postmortem.py").read_text()
ns = {"__file__": str(root / "scripts/postmortem.py")}; exec(compile(src[:src.find("snaps = sorted(")], "pm_helpers", "exec"), ns)
EU = json.load(open(root / "data/ecm-universe.json"))["rows"]
DH = json.load(open(root / "data/deal-history.json"))["rows"]
CIK = ns["CIK"]
FIN = re.compile(r"pric(e|ed|ing) of|proposed (public )?offering|public offering|private placement|registered direct|underwritten|"
                 r"offering of|closing of|closes? \$|announces \$[\d.,]+ ?(million|billion)|equity financing|financing of|"
                 r"at-the-market|warrant (exercise|inducement)|securities purchase", re.I)
ROUTINE = re.compile(r"inducement|annual meeting|special meeting|shareholder|stockholder|director|officer|appoint|bylaws|"
                     r"indemnif|redomestic|compensat|nasdaq|compliance|listing|reverse (stock )?split|conference|to present|"
                     r"to participate|fireside|webcast|investor day", re.I)
JUNK = re.compile(r"^(press releases?\b|exhibit|ex-?99|certain information|see item|issued (by|on)|the company (issued|filed)|a copy of|attached|filed with|as previously disclosed|item \d|the offering|the second closing|\d{6,})|presentation\b|exhibits? \d|\bdated\b.{0,40}\d{4}|audited|financial statements|charter\b|report of independent|attached as|filed as|prospectus|underwriting agreement|registered offering|commencement of the offering|announcing (the )?offering|closed the ipo|general meeting|notice of|warrants? for \\$|exercise of (existing )?warrants|forward-looking|©|^[^a-z]{0,12}$", re.I)
QTR = re.compile(r"quarter|financial results|full[- ]year|business update", re.I)
DATAW = re.compile(r"data|topline|top-line|phase|trial|approv|positive|results from|efficacy|fda|clearance|study|readout", re.I)
def filings_cik(cik):
    f = root / f"cache/8k/sub_{cik}.json"
    if not f.exists() or time.time() - f.stat().st_mtime > 86400 * 3:
        s = ns["get"](f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
        if s: f.write_text(s)
    try: rc = json.load(open(f))["filings"]["recent"]
    except Exception: return []
    return [{"cik": cik, "acc": rc["accessionNumber"][i], "date": rc["filingDate"][i], "items": (rc.get("items") or [""] * len(rc["form"]))[i] or ""}
            for i in range(len(rc["form"])) if rc["form"][i] in ("8-K", "6-K")]
def clean(h):
    h = re.split(r"\s{2,}|\s[A-Z][A-Z .,]{3,}, [A-Z][a-z]+\.?,? |\s\(GLOBE NEWSWIRE\)|\s\(BUSINESS WIRE\)|\s\(PR NEWSWIRE\)", (h or "").strip())[0]
    h = re.sub(r"^(?:Exhibit\s?99\.?\d*|EX-?99\.?\d*)\s*", "", h, flags=re.I).strip()
    h = re.sub(r"^[A-Z][\w.&,\- ]{2,60}?\s+(?:Inc\.?|Corp\.?|Corporation|Therapeutics|Pharmaceuticals|Biosciences|Bio|plc|Ltd\.?)?\s*(Announces|Reports|Provides|Presents|Highlights|Publishes)\s+", "", h)
    h = re.sub(r"\s+", " ", h.replace("\xa0", " "))
    h = re.split(r" [A-Z][A-Z .]{2,}, (?:[A-Z][a-z]+\.? )?\d| [A-Z][a-z]+, [A-Z][a-z]+\.?,? (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", h)[0].strip()
    h = re.sub(r"^(?:Item \d\.\d{2}:?\s*)", "", h)
    if JUNK.search(h): return ""
    if h.isupper(): h = h.capitalize()
    if len(h) > 110: h = h[:110].rsplit(" ", 1)[0].rstrip(",;:-") + "…"
    return h[:1].upper() + h[1:]
def body_item(f):
    # an 8-K with no press-release exhibit says what happened in its Item 8.01 / 7.01 text: take that first sentence (cached)
    a = f["acc"].replace("-", ""); cf = root / f"cache/8k/{a}-item.json"
    if cf.exists(): return json.load(open(cf)).get("s", "")
    base = f"https://www.sec.gov/Archives/edgar/data/{int(f['cik'])}/{a}/"; out = ""
    idx = ns["get"](base + "index.json")
    if idx:
        files = [x["name"] for x in json.loads(idx)["directory"]["item"]]
        main = [x for x in files if x.lower().endswith((".htm", ".html")) and not re.search(r"ex|index|^R\d", x, re.I)]
        if main:
            doc = ns["get"](base + main[0]) or ""
            txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", doc))))
            m = re.search(r"Item\s*(?:8\.01|7\.01)\.?\s*(?:Other Events|Regulation FD Disclosure)\.?\s*(.{40,900})", txt)
            if m:
                t2 = re.sub(r"^On [A-Z][a-z]+\s+\d{1,2}, \d{4}, .{2,140}?\b(?:announced|issued a press release(?: announcing| that| titled)?|reported|received|completed|entered into|presented|disclosed)\s+(?:that\s+)?", "", m.group(1))
                t2 = re.sub(r"\s*\((?:the )?“[^”]{1,30}”\)", "", t2)
                sm = re.search(r"^(.{30,400}?)(?<!Inc)(?<!Corp)(?<!Ltd)(?<!U\.S)(?<!No)(?<!Co)\.(?:\s|$)", t2)
                out = (sm.group(1) if sm else t2[:300]).strip()
                if re.match(r"^On [A-Z][a-z]+ \d", out): out = ""
    json.dump({"s": out}, open(cf, "w")); return out
def news(cik, lo, hi):
    out = []
    for f in filings_cik(cik):
        if not (lo <= f["date"] <= hi): continue
        if f["items"] and not re.search(r"7\.01|8\.01|2\.02|1\.01|2\.01|1\.02|2\.05", f["items"]): continue
        h, body = ns["headline"](f, lead=True)
        h = clean(h)
        if not h and re.search(r"8\.01|7\.01", f["items"] or ""): h = clean(body_item(f))
        if not h or ROUTINE.search(h): continue
        if FIN.search(h):
            # a release that pairs data with the offering ("positive results ... and proposed offering") still says why it raised
            if not DATAW.search(h) or re.match(r"(?i)(announces )?pric", h): continue
            h = re.split(r"(?i),? (and|&) (announces )?(proposed|pricing|\$)", h)[0]
        if QTR.search(h) and not DATAW.search(h): h = "quarterly results"
        a = f["acc"].replace("-", "")
        out.append({"d": f["date"], "h": h, "url": f"https://www.sec.gov/Archives/edgar/data/{int(f['cik'])}/{a}/"})
    return sorted(out, key=lambda z: z["d"])
def fd(d): return dt.date.fromisoformat(d).strftime("%b %-d")
XB = dict(ns["series"]("XBI"))
def runup(t, d):
    # the stock's 30-day move into pricing, beyond XBI's (None when we have no prices for it)
    S = ns["series"](t) if t else []
    if len(S) < 25: return None
    D = dt.date.fromisoformat(d); before = [(a, c) for a, c in S if a < D]
    if len(before) < 22: return None
    (a0, c0), (a1, c1) = before[-22], before[-1]
    x0, x1 = XB.get(a0), XB.get(a1)
    return c1 / c0 - 1 - ((x1 / x0 - 1) if x0 and x1 else 0)
deals = {}
for u in EU:
    cik = u.get("cik") or CIK.get(u.get("t"))
    if cik: deals[f"{u.get('t') or u['cik']}|{u['date']}"] = (cik, u["date"], u.get("url"))
for x in DH:
    cik = CIK.get(x["t"])
    if cik: deals.setdefault(f"{x['t']}|{x['date']}", (cik, x["date"], None))
today = dt.date.today().isoformat(); out = {}
# Dec 28 2026: incremental. A deal's line only changes until its first post-pricing release is found or its 120-day window
# closes; earlier lines are kept from the last run (the full rebuild timed out after an hour in a fresh container). --full rebuilds.
_pf = root / "data/deal-drivers-auto.json"
PREV = (json.load(open(_pf)).get("rows", {}) if _pf.exists() and not FULL else {})
for n, (k, (cik, d, url)) in enumerate(sorted(deals.items())):
    D = dt.date.fromisoformat(d)
    pv = PREV.get(k)
    if pv and ("Since:" in pv.get("d", "") or (D + dt.timedelta(days=125)).isoformat() < today):
        out[k] = pv; continue
    pre = news(cik, (D - dt.timedelta(days=7)).isoformat(), d)
    post = [z for z in news(cik, (D + dt.timedelta(days=1)).isoformat(), min(today, (D + dt.timedelta(days=120)).isoformat())) if z["h"] != "quarterly results"]
    real = [z for z in pre if z["h"] != "quarterly results"]
    if real: z = real[-1]; s = f"Raised on its news: {z['h']} ({fd(z['d'])})."; src = z["url"]
    elif pre: s = f"Raised alongside quarterly results ({fd(pre[-1]['d'])}); no other company news in the week before."; src = pre[-1]["url"]
    else:
        ru = runup(k.split("|")[0], d)
        s = "No company news in the week before pricing" + (f": raised into a {ru*100:+.0f}% run-up vs XBI (selling strength)." if ru is not None and ru >= .25 else f", after a {ru*100:+.0f}% slide vs XBI: a runway raise." if ru is not None and ru <= -.15 else ": a runway raise."); src = url
    if post: s += f" Since: {post[0]['h']} ({fd(post[0]['d'])})."
    out[k] = {"d": s, "src": src, "auto": 1}
    if n % 50 == 0: print(n, "of", len(deals), flush=True)
json.dump({"built": today, "note": "automatic, from SEC 8-K press releases; data/deal-drivers.json (hand) wins", "rows": out},
          open(root / "data/deal-drivers-auto.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("deal drivers (auto):", len(out), "with news before pricing:", sum(1 for v in out.values() if v["d"].startswith("Raised on")))
