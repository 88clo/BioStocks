"""Keep the one-line next catalyst (r.nc, shown as 'Next:' on Brief, cards and tables) in step with the schedule (Dec 28 2026).
After the LEGN review: GPCR, the #2 idea, still showed 'Nov 15, 2026 ObesityWeek posters' while its schedule had moved on to the
4Q26 toplines. r.nc is rewritten from r.next_cat only when it is plainly stale:
  - it names an explicit date (e.g. 'Nov 15, 2026') that has passed, or
  - it is the text of a schedule row already marked done,
and r.next_cat is a dated upcoming event. Otherwise r.nc is left alone (hand-written lines win).
Run before the build (weekly.py, daily.py). --dry prints the changes only."""
import json, re, sys, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
P = root / "data/data.json"; D = json.load(open(P)); TODAY = dt.date.today().isoformat()
MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
def dates(s):
    return [f"{y}-{MON[m]:02d}-{int(d):02d}" for m, d, y in re.findall(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2}),? (20\d\d)", s or "")]
n = 0
for r in D:
    nc = str(r.get("nc") or ""); nx = r.get("next_cat") or {}
    if not nc or not nx.get("e") or not nx.get("d") or nx["d"] < TODAY: continue
    body = re.sub(r"^\S+\s+", "", nc)  # drop the leading label ('4Q26 ', 'Nov 15, ')
    if nx["e"][:40] in nc: continue
    past = [d for d in dates(nc) if d < TODAY]
    done = any(x.get("st") == "done" and x.get("e") and (x["e"][:40] in nc or body[:40] and body[:40] in x["e"]) for x in r.get("cat_sched") or [])
    if not (past or done): continue
    new = f"{nx.get('lab') or ''} {nx['e']}".strip()
    print(f"{r['ticker']:6} {nc[:70]!r} -> {new[:70]!r}"); n += 1
    if "--dry" not in sys.argv: r["nc"] = new
if "--dry" not in sys.argv and n: json.dump(D, open(P, "w"), ensure_ascii=False, separators=(",", ":"))
print(f"nc sync: {n} stale next-catalyst lines {'would be ' if '--dry' in sys.argv else ''}updated")
