"""Why our names moved since the last review (Dec 15 2026) -> data/move-notes.json, for Today › "What moved on our names".
For every name we hold or have a call on that moved 10%+ vs XBI in the moves window (data/moves.json):
  - the company's own news in the window: 8-K press releases (headline + opening lines), deals priced (deal-history);
  - the factor read: the median move of its area peers and of names its size over the same window;
  - signal vs noise: company news on or near the biggest day = signal (new information); no company news and the area or
    size group moved the same way by at least half as much = noise (a factor move); otherwise "no news" (flows/sentiment).
Hand-researched notes in data/move-notes-hand.json ({"TICKER": {"why", "kind": "signal|noise", "src"}}) take priority.
Run after moves_since.py (network: SEC 8-K lookups, cached in cache/8k)."""
import json, re, sys, pathlib, statistics as st, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
sys.argv = [sys.argv[0]]
src = (root / "scripts/postmortem.py").read_text()
ns = {"__file__": str(root / "scripts/postmortem.py")}; exec(compile(src[:src.find("snaps = sorted(")], "pm_helpers", "exec"), ns)
D = {r["ticker"]: r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive"}
MO = json.load(open(root / "data/moves.json")); MV = MO["moves"]; A0 = MO["asof"]
BK = json.load(open(root / "data/book.json")); held = {p["t"] for p in BK.get("positions", [])}
DH = json.load(open(root / "data/deal-history.json")).get("rows", [])
K8H = json.load(open(root / "data/8k-headlines.json")) if (root / "data/8k-headlines.json").exists() else {}
HAND = json.load(open(root / "data/move-notes-hand.json")) if (root / "data/move-notes-hand.json").exists() else {}
def side(c): return 1 if re.search("BUY|LONG", c or "") else -1 if re.search("SHORT|AVOID", c or "") else 0
bk = lambda mc: 0 if mc < 300e6 else 1 if mc < 1e9 else 2 if mc < 5e9 else 3
BKN = ["under $300M", "$300M-1B", "$1-5B", "over $5B"]
R = [(t, m["xs"], D[t].get("mc") or 0, D[t].get("ta")) for t, m in MV.items() if t in D]
size_med = {b: st.median([x[1] for x in R if bk(x[2]) == b] or [0]) for b in range(4)}
by_ta = {}
for t, xs, mc, ta in R: by_ta.setdefault(ta, []).append((t, xs))
ROUTINE = re.compile(r"inducement|annual meeting|shareholder meeting|director|officer|appoint|bylaws|indemnif|redomestic|compensat", re.I)
def news(t):
    out = []
    lo = (dt.date.fromisoformat(A0) - dt.timedelta(days=2)).isoformat()
    for f in ns["filings"](t):
        if f["date"] < lo: continue
        if not re.search(r"7\.01|8\.01|2\.02|1\.01|3\.02|2\.05|1\.02|2\.01", f["items"] or ""): continue
        h, body = ns["headline"](f, lead=True)
        h = re.split(r"\s{2,}|\s[A-Z][A-Z .,]{3,}, [A-Z][a-z]+\.?,? |\s\(GLOBE NEWSWIRE\)|\s\(BUSINESS WIRE\)", (h or "").strip())[0][:120]
        if not h or ROUTINE.search(h): continue
        if re.search(r"quarter(ly)? (financial )?results|financial results", h, re.I) and not re.search(r"data|topline|phase|approv|positive|negative", h, re.I): continue
        out.append({"d": f["date"], "h": h[:160]})
    for x in DH:
        if x["t"] == t and x["date"] >= lo and x["type"] != "IPO":
            out.append({"d": x["date"], "h": ("$%.0fM " % (x["amt"] / 1e6) if x.get("amt") else "") + ("PIPE" if x["type"].startswith("PIPE") else "stock offering") + (" at %+.0f%% to the last close" % (x["disc"] * 100) if x.get("disc") is not None else ""), "deal": 1})
    return sorted(out, key=lambda z: z["d"])
def pc(v): return ("+" if v >= 0 else "−") + f"{abs(v) * 100:.0f}%"
def fd(d): return dt.date.fromisoformat(d).strftime("%b %-d")
out = {}
for t, m in MV.items():
    r = D.get(t)
    if not r or abs(m["xs"]) < 0.1 or not (side(r.get("call")) or t in held): continue
    peers = [xs for u, xs in by_ta.get(r.get("ta"), []) if u != t]
    pm = st.median(peers) if len(peers) >= 3 else None
    sm = size_med[bk(r.get("mc") or 0)]
    N = news(t)
    near = [z for z in N if abs((dt.date.fromisoformat(z["d"]) - dt.date.fromisoformat(m["max_day_d"])).days) <= 2] if m.get("max_day_d") else []
    fac = [x for x in [pm, sm] if x is not None]
    # Dec 20 2026: noise = the group moved the same way and what is left after the group move is under 10 points, the bar
    # for listing a move at all (was: the group moved at least half as much, which called a -30% name with its group at
    # -15% noise)
    same = [x for x in fac if x * m["xs"] > 0 and abs(m["xs"] - x) < 0.10]
    ctx = []
    if pm is not None: ctx.append(f"{r.get('ta')} {pc(pm)}")
    ctx.append(f"{BKN[bk(r.get('mc') or 0)]} {pc(sm)}")
    if near or (N and abs(m["xs"]) >= 0.25):
        z = (near or N)[-1]; kind = "signal"; why = f"{fd(z['d'])}: {z['h']}"
    elif N:
        z = N[-1]; kind = "no news"; why = f"No news on its big days; the only filing ({fd(z['d'])}: {z['h'][:70]}) drew no reaction"
    elif same:
        g = max(same, key=abs); kind = "noise"; why = f"No company news; its group moved {pc(g)} and the rest ({pc(m['xs'] - g)}) is under 10 points (" + ", ".join(ctx) + ")"
    else:
        kind = "no news"; why = f"No news found, and its peers did not move with it ({', '.join(ctx)})"
    o = {"why": why, "kind": kind, "peers": pm, "size": sm, "auto": 1}
    # a hand note covers the window it was written for: it carries "asof"; older notes than the window start are ignored
    if t in HAND and str(HAND[t].get("asof", "")) >= A0: o.update({k: v for k, v in HAND[t].items() if k != "asof"}); o["auto"] = 0
    out[t] = o
json.dump({"built": dt.date.today().isoformat(), "since": A0, "to": next(iter(MV.values()))["last_d"] if MV else None, "size_med": {BKN[k]: v for k, v in size_med.items()}, "notes": out}, open(root / "data/move-notes.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("move notes:", len(out), {k: sum(1 for o in out.values() if o["kind"] == k) for k in ("signal", "signal?", "noise", "no news")}, "hand:", sum(1 for o in out.values() if not o["auto"]))
