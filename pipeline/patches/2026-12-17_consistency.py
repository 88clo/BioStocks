"""Consistency fixes found by scripts/consistency_check.py (Dec 17 2026). Idempotent; run against data/data.json
(and data/theses.json, data/drug-aliases.json). A log of every change goes to data/consistency-fixes-2026-12-17.json.

1. Launch odds judged (pos_comm) where the launch data supports it:
   - REPL Tudriqev: accelerated approval Aug 2026 (after two CRLs; 10-3 AdCom), first patients Oct 6 2026, >15 institutions
     prescribing and >70% of 200 priority accounts engaged; consensus sales ~$29M FY3/27 and ~$173M FY3/28; analysts see
     ~$600M-$1B US peak (our $696M is inside it); WAC $450K/course; IGNYTE-3 confirmatory OS interim 2H27, final 2030.
     Launch odds of reaching our peak: 60% (early demand is strong and the peak is mid-range of the Street; the
     confirmatory trial and a single-arm label are the risk). The works value stays below the $2.6B cap: the market is
     paying for a peak well above the Street's range, which the card states as 'price above our best case'.
     Sources: tikr.com (Replimune launch update, Nov 2026); stocktwits.com (approval, WAC, peak range, IGNYTE-3 timing).
   - LEGN Carvykti: run-rate ~$2.8B (4 x $710M quarter) against our $4.65B peak, growing each quarter and supply-limited;
     launch odds 75%.
   Other approved names keep the 50% default until judged (listed in data/consistency.json, check launch_odds).
2. Stale numbers in free text: caps, cash and peaks quoted in pitches, notes and theses that no longer match the live
   inputs are rewritten to the live value (and cap/cash multiples in the same sentence recomputed). Our-peak quotes in
   hand theses become the {oursales} token, which the page fills live. Quotes that are dated, someone else's estimate or a
   before/after change are left and listed in data/consistency-ok.json.
3. COGT: bezuclastinib (Ekitna) was approved Nov 24 2026 in GIST with sunitinib; NonAdvSM (PDUFA Dec 30 2026) and AdvSM
   (Jun 29 2027) are pending and carry most of the value, so the stage stays Filed and the stage text says so.
4. Truncated stored text (cut mid-clause or ending in an ellipsis) is trimmed back to the last complete clause.
5. Split numbers ('n=2, 221') are joined ('n=2,221').
6. Leads listed twice under another name: VSTM VS-7375, ACRS ATI-052, FHTX the EP300 degrader -> data/drug-aliases.json."""
import json, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
path = sys.argv[1] if len(sys.argv) > 1 else str(root / 'data/data.json')
D = json.load(open(path)); IDX = {r['ticker']: r for r in D}
THp = root / 'data/theses.json'; THJ = json.load(open(THp)); TH = THJ['theses']
LOG = []
def log(t, field, old, new, why): LOG.append({'t': t, 'field': field, 'old': old, 'new': new, 'why': why})
def fm(v): return ('$%.1fB' % (v / 1e9)).replace('.0B', 'B') if v >= 1e9 else '$%dM' % round(v / 1e6)

# 1. launch odds
for t, pc, why in [('REPL', 0.60, 'Tudriqev launch: strong early demand, peak inside the Street range ($600M-$1B), confirmatory risk'),
                   ('LEGN', 0.75, 'Carvykti run-rate ~$2.8B vs $4.65B peak, growing and supply-limited')]:
    r = IDX[t]
    if r.get('pos_comm') != pc: log(t, 'pos_comm', r.get('pos_comm'), pc, why); r['pos_comm'] = pc
IDX['REPL']['val_note'] = 'Launch odds 60%: Tudriqev launched Oct 2026 (first patients Oct 6; >15 centers prescribing); Street peak ~$600M-$1B US vs our $696M; IGNYTE-3 confirmatory OS interim 2H27.'
IDX['LEGN']['val_note'] = IDX['LEGN'].get('val_note') or 'Launch odds 75%: Carvykti run-rate ~$2.8B against a $4.65B peak, still growing.'

# 2. stale numbers in text. (ticker, field, kind) chosen from the check; the rest are waived in consistency-ok.json
NUM = r"\$\s?(\d+(?:\.\d+)?)\s?([BbMm])\b"
PAT = {
    'cap': [NUM + r"(\s+(?:market\s+)?cap\b)", r"(\b(?:market\s+)?cap(?:italization)?\s+(?:of\s+|is\s+|at\s+)?(?:~|about\s)?)" + NUM, r"(\bAt\s+(?:~|about\s)?)" + NUM + r"(?=\s*(?:\(|,|with|vs|against|the|on))"],
    'cash': [NUM + r"(\s+(?:of\s+)?(?:net\s+)?cash\b)", r"(\b(?:net\s+)?cash\s+(?:of\s+|is\s+)?(?:~|about\s)?)" + NUM],
    'peak': [NUM + r"(\s+(?:US\s+|WW\s+|global\s+)?peak\b)", r"(\bpeak(?:\s+sales)?\s+(?:of\s+|is\s+|at\s+)?(?:~|about\s)?)" + NUM],
}
def v(a, b): return float(a) * (1e9 if b.lower() == 'b' else 1e6)
def fix_text(s, kind, live, tol, token=None):
    """rewrite every adjacency-matched quote of `kind` that is off by more than tol"""
    for p in PAT[kind]:
        def rep(m):
            g = m.groups()
            if g[0] and g[0][0].isdigit(): num, unit, rest = g[0], g[1], g[2]; pre = ''
            else: pre, num, unit = g[0], g[1], g[2]; rest = ''
            if abs(v(num, unit) / live - 1) <= tol: return m.group(0)
            new = token or fm(live)
            return (pre + new + rest) if pre else (new + rest)
        s = re.sub(p, rep, s, flags=re.I)
    return s
def fix_ratios(s, r):
    """recompute 'cap is N.Nx cash' style multiples and 'cash is N% of the cap' in sentences that quote both"""
    mc, cash = r.get('mc'), r.get('cash')
    if not (mc and cash): return s
    out = []
    for sent in re.split(r'(?<=[.;])\s+', s):
        if re.search(r'cap', sent, re.I) and re.search(r'cash', sent, re.I):
            sent = re.sub(r'\b(\d+(?:\.\d+)?)x(\s+(?:its\s+|the\s+)?(?:\$[\d.]+[BM]\s+)?(?:of\s+)?(?:net\s+)?cash)', lambda m: ('%.1fx' % (mc / cash)) + m.group(2), sent)
            sent = re.sub(r'\((\d+(?:\.\d+)?)x(\s+\$[\d.]+[BM]\s+cash)', lambda m: '(' + ('%.1fx' % (mc / cash)) + m.group(2), sent)
            sent = re.sub(r'(cash is\s+)(\d+)%(\s+of\s+(?:the\s+)?(?:\$[\d.]+[BM]\s+)?cap)', lambda m: m.group(1) + '%d%%' % round(100 * cash / mc) + m.group(3), sent)
            sent = re.sub(r'(cash is\s+)(\d+(?:\.\d+)?)x(\s+the\s+(?:\$[\d.]+[BM]\s+)?cap)', lambda m: m.group(1) + ('%.1fx' % (cash / mc)) + m.group(3), sent)
        if re.search(r'cash', sent, re.I) and isinstance(r.get('runway_q'), (int, float)):
            sent = re.sub(r'(~?)(\d+(?:\.\d+)?)(\s+quarters)', lambda m: m.group(1) + ('%.1f' % r['runway_q']).rstrip('0').rstrip('.') + m.group(3), sent, count=1)
        out.append(sent)
    return ' '.join(out)
FIX = {  # ticker: [(field, kind)]
    'CRSP': [('value_driver', 'cap')], 'AUTL': [('pitch', 'cap')], 'SLBT': [('val_risk', 'cash'), ('pitch', 'cap')], 'IBRX': [('val_risk', 'cap')],
    'AKTS': [('val_risk', 'cap')], 'PYXS': [('pitch', 'cap')], 'CBIO': [('pitch', 'cap')], 'GLSI': [('val_risk', 'cash')],
    'STRO': [('value_driver', 'cash')], 'HURA': [('val_risk', 'cash')], 'NTHI': [('pitch', 'cash')], 'LGVN': [('val_risk', 'cap'), ('pitch', 'cap')],
    'CNXU': [('pitch', 'cash')], 'VRCA': [('val_note', 'cash'), ('val_risk', 'cash')], 'LENZ': [('pitch', 'cap')], 'EPRX': [('pitch', 'cap')],
    'ELOX': [('val_risk', 'cash')], 'UPB': [('pitch', 'cap')], 'ATYR': [('pitch', 'cap')], 'TLSA': [('val_risk', 'cash')], 'CABA': [('pitch', 'cap')],
    'ALMS': [('pitch', 'cap')], 'MBX': [('pitch', 'cash')], 'GUTS': [('pitch', 'cap'), ('pitch', 'cash')], 'VRXA': [('pitch', 'cap')],
    'IAM': [('pitch', 'cap')], 'LYCA': [('pitch', 'cap')], 'CTY': [('val_risk', 'cap'), ('pitch', 'cap'), ('pitch', 'cash')], 'RTSN': [('ol_sum', 'cash')],
    'GERN': [('pitch', 'peak')], 'MLYS': [('pitch', 'peak'), ('pitch', 'cap')], 'ENTX': [('val_note', 'peak')], 'CING': [('val_note', 'peak')],
}
TOL = {'cap': .3, 'cash': .4, 'peak': .3}
LIVE = {'cap': 'mc', 'cash': 'cash', 'peak': 'peak_sales'}
for t, items in FIX.items():
    r = IDX.get(t)
    if not r: continue
    for field, kind in items:
        old = str(r.get(field) or ''); live = r.get(LIVE[kind])
        if not old or not live: continue
        new = fix_ratios(fix_text(old, kind, live, TOL[kind]), r)
        if new != old: r[field] = new; log(t, field, old, new, f'stale {kind} quote -> live {fm(live)}')
# hand theses: our-peak quotes become the live token
for t in ('MLYS', 'OCUL', 'FDMT', 'NTLA', 'MLTX'):
    th = TH.get(t, {}); r = IDX[t]
    for k in ('th_miss', 'th_view'):
        old = th.get(k)
        if not old: continue
        new = fix_text(old, 'peak', r['peak_sales'], .3, token='{oursales}')
        if new != old: th[k] = new; log(t, k, old, new, 'our peak quote -> {oursales} (filled live)')

# 2b. hand rewrites where a ratio or a second number also went stale
def setf(t, k, new, why):
    r = IDX[t]
    if r.get(k) != new: log(t, k, r.get(k), new, why); r[k] = new
r = IDX['MLYS']
if r.get('pitch') and '0.5x the' in r['pitch']:
    setf('MLYS', 'pitch', re.sub(r'is 0\.5x the \$[\d.]+[BM] peak', 'is about 1x our %s peak' % fm(r['peak_sales']), r['pitch']), 'cap-to-peak multiple matched to the live peak')
r = IDX['SLBT']
if r.get('val_risk', '').startswith('Micro-cap ($25M'):
    setf('SLBT', 'val_risk', 'Micro-cap (%s, ~%s cash): not a real blood-cancer play.' % (fm(r['mc']), fm(r['cash'])), 'cap and cash to live')
r = IDX['ENTX']
if '~150K patients at ~$9K' in str(r.get('val_note')):
    setf('ENTX', 'val_note', str(r['val_note']).replace('~150K patients at ~$9K', '~%dK patients at ~$9K' % round(r['peak_sales'] / 9000 / 1000)), 'patient count matched to the live peak')

# 3. COGT
r = IDX['COGT']; sf = r.get('stage_full') or ''
if 'approved Nov 24' not in sf:
    new = 'Bezuclastinib: GIST (with sunitinib) approved Nov 24 2026 as Ekitna; NonAdvSM PDUFA Dec 30 2026 and AdvSM PDUFA Jun 29 2027 (accepted Sep 15 2026, no AdCom planned) pending and carry most of the value. Cash and marketable securities $792.3M at Jun 30 2026, pro forma $865.9M after $73.6M ATM; funds operations into late 2028.'
    log('COGT', 'stage_full', sf, new, 'GIST approval Nov 24 2026 (Fierce Pharma); stage stays Filed for the pending indications'); r['stage_full'] = new

# 4. truncated text -> last complete clause
def trim(s):
    """drop a trailing ellipsis or unclosed parenthesis and the half-clause before it; keep everything complete"""
    s1 = re.sub(r'\s*(?:…|\.\.\.)$', '', s.rstrip())
    if s1.count('(') > s1.count(')'): s1 = s1[:s1.rfind('(')]
    else:
        cut = max(s1.rfind('; '), s1.rfind(' — '), s1.rfind(', '))
        if cut > len(s1) * .5: s1 = s1[:cut]
    s1 = s1.rstrip(' ,;:—-')
    return s1 + ('' if s1.endswith(('.', ')')) else '.')
HAND_TRIM = {  # where the last clause boundary would drop the data point itself
    'AUPH': lambda s: re.sub(r'\s+and preliminary but deprioritized signals in lupus nephritis…$', '.', s),
    'DTIL': lambda s: re.sub(r'\s+—\s+direct proof-of-mechanism…$', '.', s),
    'CNXU': lambda s: re.sub(r'\s+to compress timelines vs PMA/de…$', '.', s),
    'JBIO': lambda s: re.sub(r'\s+—\s+faster, deeper…$', '.', s),
}
TR = {'AUTL': 'eff_short', 'CLLS': 'eff_short', 'CCCC': 'eff_short', 'OLMA': 'peak_basis', 'FHTX': 'eff_short', 'NTHI': 'eff_short', 'CNXU': 'eff_short',
      'SABS': 'eff_short', 'JBIO': 'eff_short', 'AUPH': 'eff_short', 'ELOX': 'eff_short', 'CABA': 'eff_short', 'ELDN': 'eff_short', 'AVTX': 'eff_short',
      'ARTV': 'eff_short', 'AVIR': 'eff_short', 'DTIL': 'eff_short', 'PCVX': 'eff_short', 'BEAM': 'peak_basis'}
for t, k in TR.items():
    r = IDX.get(t)
    if not r or not r.get(k): continue
    old = r[k]
    if not (old.rstrip().endswith(('…', '...')) or old.count('(') > old.count(')') or re.search(r'\s[a-z]{1,2}$', old.rstrip())): continue
    new = HAND_TRIM[t](old) if t in HAND_TRIM else trim(old)
    if new != old: r[k] = new; log(t, k, old, new, 'truncated text trimmed to the last complete clause')

# 5. split numbers
for r in D:
    for k in ('efficacy', 'eff_short'):
        s = r.get(k)
        if isinstance(s, str) and re.search(r'(?:n\s?=\s?|~)\d{1,3}, \d{3}\b', s):
            new = re.sub(r'((?:n\s?=\s?|~)\d{1,3}), (\d{3})\b', r'\1,\2', s); log(r['ticker'], k, s, new, 'split number joined'); r[k] = new

# 6. aliases
ALp = root / 'data/drug-aliases.json'; txt = ALp.read_text(); AL = json.loads(txt); add_ = []
for t, nm in (('VSTM', 'VS-7375'), ('ACRS', 'ATI-052'), ('FHTX', 'Selective EP300 degrader')):
    if t not in AL: add_.append('"%s":[%s]' % (t, json.dumps(nm, ensure_ascii=False))); log(t, 'drug-aliases', None, nm, 'lead listed twice under another name')
if add_: ALp.write_text(txt.rstrip()[:-1] + ',\n ' + ','.join(add_) + '}\n')

json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(THJ, open(THp, 'w'), ensure_ascii=False, indent=1)
lp = root / 'data/consistency-fixes-2026-12-17.json'
prev = json.load(open(lp)) if lp.exists() else []
json.dump(prev + LOG if LOG else prev, open(lp, 'w'), ensure_ascii=False, indent=1)
print('consistency patch:', len(LOG), 'changes')
