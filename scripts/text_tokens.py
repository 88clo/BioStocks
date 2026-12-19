"""Dec 18 2026: keep numbers in prose current. Converts, in hand-written text fields, literal market caps ("$1.8B cap") into
{cap} and, in the one-liner (ol_sum), "our N%" odds into {ours}; the page renders the tokens from live data. Peaks are not
converted automatically (prose often quotes a program's peak, not the lead's). Run before the build (weekly/daily)."""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
p = root / "data/data.json"; D = json.load(open(p)); n = 0
CAP = re.compile(r"(?:~|about )?\$\d[\d.,]*\s?[MB](?=\s+(?:market\s+)?cap\b)")
F = ["call_reason", "pitch", "pitch_concise", "ol_sum", "val_note", "val_risk", "stage_full", "value_driver"]
for r in D:
    for k in F:
        s = r.get(k)
        if not isinstance(s, str): continue
        t = CAP.sub("{cap}", s)
        if k == "ol_sum": t = re.sub(r"\bour\s+~?\d{1,2}%", "our {ours}", t)
        t = re.sub(r"(?:\bis\s+)?~?\b\d+(?:\.\d+)?x\s+(?=(?:its|the|our)\s)", "vs ", t) if t != s else t   # a ratio to a converted figure would be stale
        if t != s: r[k] = t; n += 1
json.dump(D, open(p, "w"), ensure_ascii=False); print("text tokens:", n, "fields updated")
