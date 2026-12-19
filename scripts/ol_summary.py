"""One-liners take (Dec 1 2026): one concise, quantitative sentence per company -> data.json `ol_sum`.

Built from the two notes the one-liners page used to show side by side: the quantitative thesis line (pitch_concise) and our
verdict (ol_me, with the review markers stripped). When our verdict is already quantitative it is used alone; otherwise the
first clause of the thesis line carries the numbers and the verdict follows it. A hand-written `ol_sum_hand` always wins.
Usage: python3 scripts/ol_summary.py"""
import json, re, html, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
def clean(s):
    s = html.unescape(str(s or ""))
    s = re.sub(r"[✅⚠️❗]+\s*", "", s)
    s = re.sub(r"\s*(Model ≠ me:.*|I'd (cut|move|keep|raise|lower)[^.]*\.?|Agree:\s*)", lambda m: "" if not m.group(0).lower().startswith("agree") else "", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip(" ;,.")
    return s
def first(s, n=165):
    s = clean(s)
    s = re.split(r"(?<=[.!?])\s", s)[0].strip(" ;,.")
    if len(s) > n and "; " in s: s = s.split("; ")[0]
    if len(s) > n:
        s = s[:n]; s = re.sub(r"[\s,;:(\-–—]+\S*$", "", s) + "…"
    return s
D = json.load(open(root / "data/data.json"))
for r in D:
    if r.get("ol_sum_hand"): r["ol_sum"] = r["ol_sum_hand"]; continue
    me = clean(r.get("ol_me")); pc = first(r.get("pitch_concise") or r.get("pitch") or "")
    quant = bool(re.search(r"\d", me)) and len(me) >= 40
    if quant: s = me
    elif pc and me and me.lower().rstrip(".") not in pc.lower():
        v = re.split(r"[.;]\s", me)[0].strip(" ;,.")
        v = re.sub(r"^(agree|fair or early|limited)$", lambda m: {"agree": "we agree", "limited": "limited upside"}.get(m.group(0).lower(), m.group(0)), v, flags=re.I)
        s = pc + " — " + v[0].lower() + v[1:] if v else pc
    else: s = pc or me
    s = s.strip(" ;,.")
    r["ol_sum"] = (s + ".") if s else ""
json.dump(D, open(root / "data/data.json", "w"), separators=(",", ":"), ensure_ascii=False)
print("ol_sum written for", sum(1 for r in D if r.get("ol_sum")))
# Dec 18 2026: odds quoted as "our N%" become a live token (rendered from r.pos), so the one-liner never goes stale
for r in D:
    if isinstance(r.get("ol_sum"), str): r["ol_sum"] = re.sub(r"\bour\s+~?\d{1,2}%", "our {ours}", r["ol_sum"])
json.dump(D, open(root / "data/data.json", "w"), ensure_ascii=False)
