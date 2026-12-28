"""CFO outreach campaigns (Dec 28 2026) -> data/outreach-campaigns.json. Run once to set up a campaign; build_outreach.py reads it.
Campaign 1 is the Dec 5-6 batch already logged on the page (114 requests, no note). Campaign 2 picks CFOs not yet contacted,
in priority order (live long/short calls first, then recent CFO moves, then our expected return), and alternates two short
notes down that list so both halves get the same mix of companies:
  A  a specific hook: congratulations on a dated milestone (the existing 'short congrats' note, under 200 characters)
  B  plain: who we are and that we follow the company (under 110 characters)
Run: python3 scripts/plan_outreach_campaigns.py [N]   (N = campaign-2 size, default 80). Re-running keeps earlier assignments."""
import json, sys, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]; D = root / "data"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 80
O = json.load(open(D / "outreach.json")); snap = O["snap"]
CG = json.load(open(D / "outreach-congrats.json"))
DD = {r["ticker"]: r for r in json.load(open(D / "data.json"))}
P = D / "outreach-campaigns.json"; old = json.load(open(P)) if P.exists() else {}
assign = dict(old.get("assign") or {})
for t in snap: assign.setdefault(t, {"c": "c1", "v": "none"})
CR = {"STRONG BUY": 0, "STRONG SHORT": 0, "LONG": 1, "SHORT": 1, "WATCH": 2, "AVOID": 3, "HOLD": 3}
def plain(r):  # Dec 28 2026: same voice as note A, without the congratulations, so the test isolates the specific hook
    co = r['co'] + ("'" if r['co'].endswith('s') else "'s")
    return f"Hi {r['fi']}, I'm a biotech investor at Enavate ($600M fund, NYC) and have followed {co} progress. Happy to stay in touch."
if not any(v["c"] == "c2" for v in assign.values()):
    cand = [r for r in O["rows"] if not r.get("pk") and r["t"] not in assign and r.get("fi") and r.get("uk") == "profile" and not r.get("no")
            and re.search(r"\bCFO\b|Finance|Financial", r.get("ti") or "") and CG.get(r["t"]) and r.get("n2")]
    cand.sort(key=lambda r: (CR.get(DD.get(r["t"], {}).get("call"), 3), 0 if r.get("mv") else 1, -(r.get("er") or -9), r["t"]))
    for i, r in enumerate(cand[:N]): assign[r["t"]] = {"c": "c2", "v": "A" if i % 2 == 0 else "B"}
notes = {t: plain(r) for r in O["rows"] for t in [r["t"]] if assign.get(t, {}).get("v") == "B"}
c1 = [t for t, v in assign.items() if v["c"] == "c1"]; c2 = [t for t, v in assign.items() if v["c"] == "c2"]
out = {
    "about": "CFO outreach campaigns: one row per campaign (dates, what was sent, what we want to learn) and which company is in which campaign and note variant. Ticks stay in the page's database (data/team/outreach/<ticker>); the page counts them per campaign. Set up by scripts/plan_outreach_campaigns.py.",
    "asof": "2026-12-28",
    "campaigns": [
        {"id": "c1", "name": "Campaign 1: requests with no note", "send": ["2026-12-05", "2026-12-06"], "read": ["2027-01-09"], "status": "sent",
         "n": len(c1), "what": "Connection requests with no note, mostly to CFOs (81 of 114) and some CEOs.",
         "learn": "The baseline accept rate with no note. Only 16 accepts were logged, all on Dec 6: tick the rest before Jan 9.",
         "variants": {"none": "No note"}},
        {"id": "c2", "name": "Campaign 2: short note to new CFOs", "send": ["2027-01-05", "2027-01-09"], "read": ["2027-01-23", "2027-02-06"], "status": "planned",
         "n": len(c2), "what": f"{len(c2)} CFOs not contacted in campaign 1, highest priority first, with a short note. Every other name down the list gets note A or note B.",
         "learn": "Does a short note beat no note (vs campaign 1), and does a specific congratulations (A) beat a plain line (B)? With about 40 a side, only a gap of 20 points or more is a clear answer.",
         "variants": {"A": "Specific: congratulations on a recent milestone (under 200 characters)", "B": "Plain: the same note without the congratulations (who we are, that we follow the company)"}},
        {"id": "c3", "name": "Campaign 3: better note, next CFOs", "send": ["2027-02-09", "2027-02-13"], "read": ["2027-02-27", "2027-03-13"], "status": "planned",
         "n": None, "what": "The remaining CFOs with the note that won campaign 2, with hooks refreshed from January news.",
         "learn": "Whether the winner holds on a new set of companies.", "variants": {}},
        {"id": "c4", "name": "Campaign 4: campaign 1 again, with a note", "send": ["2027-03-02", "2027-03-06"], "read": ["2027-03-20"], "status": "planned",
         "n": None, "what": "Withdraw campaign-1 requests still pending after 4 weeks, then resend them (LinkedIn blocks a resend for 3 weeks after a withdrawal) with the winning note.",
         "learn": "How many people who ignored a request with no note accept one with a note.", "variants": {}},
    ],
    "assign": assign, "notes_b": notes,
}
# Dec 28 2026: campaigns edited after set-up (names, descriptions, variants) are kept; only counts are refreshed
if old.get("campaigns"):
    keep = {c["id"]: c for c in old["campaigns"]}
    out["campaigns"] = [dict(keep.get(c["id"], c), n=c["n"] if c["n"] is not None else keep.get(c["id"], c).get("n")) for c in out["campaigns"]]
json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("campaigns:", Counter(v["c"] + ":" + v["v"] for v in assign.values()))
print("B note lengths:", min(map(len, notes.values()), default=0), "-", max(map(len, notes.values()), default=0))
