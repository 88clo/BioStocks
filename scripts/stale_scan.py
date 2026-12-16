"""Stale-data scan (Nov 27 2026) -> data/stale-flags.json.
For every covered company: 8-Ks filed in the last 60 days whose press-release headline carries thesis-changing language
(discontinued, terminated, failed / did not meet, complete response letter, clinical hold, going concern, delisting,
restructuring / wind-down, strategic alternatives, CEO exit). If our thesis, efficacy text and call reason do not mention
the same thing, the inputs may predate the news: the name is flagged and kept out of the Top-20 book until reviewed
(Record › Book › Ranking audit lists them). Reuses the 8-K caches from thesis_watch / explain_moves.
Dec 14 2026 (the IMUX miss: both Ph3s failed Dec 8, the stock fell 86% in a day, and the run still ranked it #1):
- the scan reads the press release's opening ~1,500 characters, not only the headline (IMUX's headline said "Announces
  Topline Results"; the failure was in the subhead), and the failure wording is wider (endpoint not met, neither met, missed,
  did not achieve / reach);
- a price shock flags a name whatever the filings say: a day 40%+ down or 60%+ up vs XBI in the last 60 days means the
  market knows something, so the inputs are suspect until someone looks;
  (other stems stay headline-only: quarterly reports mention discontinued or restructured programs in passing);
- a flag clears only when the language is already in our inputs (the regex, not just the word stem, which "fail" in any
  'wrong if' text used to satisfy), or when the inputs were reviewed on or after the event: r["inputs_reviewed"] (a
  sign-off), r["last_verified"] or r["inputs"]["date"]."""
import json, re, pathlib, datetime as dt, sys
sys.argv = [sys.argv[0]]
root = pathlib.Path(__file__).resolve().parents[1]
import importlib.util
spec = importlib.util.spec_from_file_location("tw_helpers", root / "scripts/postmortem.py")
src = (root / "scripts/postmortem.py").read_text()
helpers = src[:src.find("snaps = sorted(")]          # get(), series(), filings(), headline() without running the grading
ns = {"__file__": str(root / "scripts/postmortem.py")}; exec(compile(helpers, "pm_helpers", "exec"), ns)
D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") != "Acquired / Inactive"]
TH = json.load(open(root / "data/theses.json"))["theses"]
PAT = [("discontinu", r"discontinu"), ("terminat", r"terminat"),
       ("fail", r"did not (?:meet|achieve|reach)|(?:not|n't) (?:meet|achieve) (?:its|the|their|either|any) (?:\w+ )?(?:primary|endpoint)|endpoints? (?:was |were )?not met|neither \w+(?: \w+)? met|missed (?:its|the|their) (?:\w+ )?(?:primary|endpoint)|failed to|futility"), ("complete response", r"complete response|\bCRL\b"),
       ("clinical hold", r"clinical hold"), ("going concern", r"going concern"), ("delist", r"delist"), ("restructur", r"restructur|wind[- ]down|reduction in force|workforce"),
       ("strategic alternatives", r"strategic alternatives|strategic review"), ("CEO", r"chief executive officer.{0,40}(?:resign|depart|step)")]
cut = (dt.date.today() - dt.timedelta(days=60)).isoformat(); out = {}
XBs = dict(ns["series"]("XBI"))
def shocks(t):
    # one-day moves vs XBI since the cut-off: <= -40% or >= +60% (a binary readout, a CRL, a takeover)
    S = ns["series"](t); res = []
    for (d0, c0), (d1, c1) in zip(S, S[1:]):
        if d1.isoformat() < cut or not c0: continue
        x0, x1 = XBs.get(d0), XBs.get(d1); xr = (x1 / x0 - 1) if x0 and x1 else 0
        m = c1 / c0 - 1 - xr
        if m <= -0.40 or m >= 0.60: res.append((d1.isoformat(), m))
    return res
for n, r in enumerate(D):
    t = r["ticker"]; th = TH.get(t, {}); rv = max(str(r.get("inputs_reviewed") or ""), str(r.get("last_verified") or ""), str((r.get("inputs") or {}).get("date") or ""))
    known = " ".join(str(x) for x in [th.get("th_view"), th.get("th_miss"), th.get("th_cat"), r.get("call_reason"), r.get("eff_short"), r.get("catalyst"), r.get("drug"), r.get("eff_caveat"), r.get("val_note"), r.get("indication"), r.get("stage_full")]).lower()
    for f in ns["filings"](t):
        if f["date"] < cut or (rv and rv >= f["date"]): continue
        h, body = ns["headline"](f, lead=True); h = h or ""
        for stem, rx in PAT:
            if re.search(rx, h + " " + (body or "") if stem == "fail" else h, re.I):
                if re.search(rx, known, re.I): continue
                out.setdefault(t, []).append({"date": f["date"], "what": stem, "headline": re.sub(r"^(?:exhibit\s?99\.?\d*|ex-?99\.?\d*|exhibit\d+)\s*", "", h, flags=re.I)[:200]})
                break
    for d, m in shocks(t):
        if rv and rv >= d: continue
        out.setdefault(t, []).append({"date": d, "what": "price shock", "headline": f"{m*100:+.0f}% vs XBI in one day; check the inputs"})
json.dump({"built": dt.date.today().isoformat(), "since": cut, "flags": out}, open(root / "data/stale-flags.json", "w"), separators=(",", ":"))
print(len(out), "names with news our inputs may not reflect:")
for t, L in out.items(): print("  ", t, "|", "; ".join(f"{x['date']} {x['what']}: {x['headline'][:90]}" for x in L[:2]))
