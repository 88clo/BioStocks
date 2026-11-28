"""Card view lines written under the retired rule-based valuation (Nov 28 2026). Many pitches and why-lines quoted the old
formula ("W/AP=0.08x", "Formula ... -> WATCH", "override rule", "12x the weighted peak") or a ratio computed from an old
market cap. The valuation half of those sentences is removed: the card's "What the market misses" line and the Scenarios
section state the price-implied odds and peak sales live from today's numbers. The factual half (the data, the catalyst)
stays. call_reason is set to the same cleaned sentence so every place on the page agrees. Hand-written theses are untouched.
"""
import json, re, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
show = '--show' in sys.argv
D = json.load(open(path)); T = json.load(open(path.replace('data.json', 'theses.json')))['theses']
LEG = re.compile(r"W/AP|W×V|\bWAP\b|W\*V|prob[- ]adj|fNPV|formula|override rule|\{cap\}|\{cash\}|baseline mispriced|weighted peak|"
                 r"peak estimate|\d+(\.\d+)?x\s+(the|our|its)|→\s*(WATCH|LONG|SHORT|HOLD)|minimum per|ratio\s*<|x (?:prob|fair)", re.I)
VAL = re.compile(r"\bcap\b|market cap|valuation|valued at|\bpriced\b|price[sd]? in|implies|overvalued|undervalued|cheap|rich(ly)?\b|"
                 r"trades (at|near|below|above)|\bEV\b|enterprise value|upside|downside to|fair value", re.I)
STANCE = re.compile(r"^(strong\s+)?(long|short|hold|watch|avoid|buy|sell)\b[^:]{0,40}:\s*", re.I)
SPLIT = re.compile(r";\s+|,\s+(?=(?:but|yet|while|though|although|despite)\b)|\s+(?=(?:but|yet|while|though|although|despite)\s)|\s+[—–]\s+")
SENT = re.compile(r"(?<=[a-z0-9%)\]][.])\s+(?=[A-Z])")
def split_top(t):
    """Split into clauses at sentence ends and at ';', 'but', 'yet', dashes - never inside parentheses."""
    prot, depth, buf = [], 0, ''
    for ch in t:
        depth += ch == '('; depth -= ch == ')' and depth > 0
        buf += '\x00' if (depth and ch == ';') else ch
    out = []
    for sent in SENT.split(buf):
        out += SPLIT.split(sent)
    return [o.replace('\x00', ';') for o in out]
def first_fact(r):
    e = re.sub(r"\s+", " ", str(r.get('eff_short') or r.get('efficacy') or '')).strip()
    s = re.split(r"(?<=[.;])\s", e)[0] if e else ''
    return s[:220].rstrip(' ;,.')
def clean(r, t):
    t = re.sub(r"\s+", " ", STANCE.sub('', str(t or ''))).strip()
    if not t or not (LEG.search(t) or VAL.search(t)): return None
    parts = [p.strip(' ,;') for p in split_top(t) if p and p.strip(' ,;')]
    keep = []
    for p in parts:
        p2 = re.sub(r"^(but|yet|while|though|although|despite|and)\s+", "", p, flags=re.I)
        if LEG.search(p2) or VAL.search(p2):
            # keep comma sub-clauses that carry facts, not the valuation (paren-aware)
            subs, depth, buf = [], 0, ''
            for ch in p2:
                depth += ch == '('; depth -= ch == ')' and depth > 0
                if ch == ',' and not depth: subs.append(buf); buf = ''
                else: buf += ch
            subs.append(buf)
            good = [x.strip() for x in subs if len(x.strip()) >= 20 and not (LEG.search(x) or VAL.search(x))]
            if good: keep.append(', '.join(good).rstrip('.'))
            continue
        keep.append(p2.rstrip('.'))
    keep = [re.sub(r"^(with|and|against|so|while|as)\s+", "", k, flags=re.I) for k in keep]
    keep = [k[0].upper() + k[1:] if i == 0 and k else k for i, k in enumerate(keep)]
    out = '; '.join(keep).strip(' ;,.')
    if len(out) < 45:
        f = first_fact(r)
        out = (out + ('; ' if out else '') + f) if f and f.lower() not in out.lower() else out
    out = out.strip(' ;,.')
    if not out: return ''
    return out[0].upper() + out[1:] + '.'
n = 0; samples = []
for r in D:
    if r['ticker'] in T: continue
    new = None
    for f in ('pitch', 'pitch_concise'):
        c = clean(r, r.get(f))
        if c is not None and c != r.get(f):
            if show and f == 'pitch': samples.append((r['ticker'], r.get(f), c))
            r[f] = c; new = new or c
    cr = clean(r, r.get('call_reason'))
    if cr is not None or (new and LEG.search(str(r.get('call_reason') or ''))):
        r['call_reason'] = r.get('pitch') or cr or ''
        new = new or r['call_reason']
    if new: n += 1
if show:
    for t, a, b in samples[:40]: print(t, '\n  OLD', a, '\n  NEW', b)
else:
    json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('pitch cleanup:', n, 'names')
