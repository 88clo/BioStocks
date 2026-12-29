"""Build data/outreach.json for the ECM › CFO outreach page (Dec 7 2026).
Inputs: data/outreach-contacts.json (401 covered companies: confirmed finance contact, LinkedIn link, first note, background from SEC bios),
data/outreach-parked-contacts.json (parked companies: who signs the latest 10-Q/10-K as principal financial officer, from EDGAR),
data/parked-data.json (why parked, call, area), data/outreach-progress-snapshot.json (Sent/Connected ticks, used only when the page cannot reach its database)."""
import json, pathlib, urllib.parse, re
root = pathlib.Path(__file__).resolve().parents[1]; D = root / 'data'
C = json.load(open(D / 'outreach-contacts.json')); C = C if isinstance(C, list) else C['rows']
PN = json.load(open(D / 'outreach-parked-contacts.json'))
PK = json.load(open(D / 'parked-data.json'))
SNAP = json.load(open(D / 'outreach-progress-snapshot.json'))
CG = json.load(open(D / 'outreach-congrats.json'))  # ticker -> recent milestone to congratulate on (None: nothing recent)
# Dec 28 2026 (owner): no congratulations when the stock is in a slump (down 25%+ in a month, or 50%+ in three without a real rebound this month), since it can read wrong
PXM = {x['ticker']: (x.get('r1m'), x.get('r3m')) for x in json.load(open(D / 'data.json'))}
def mood_off(t):
    m1, m3 = PXM.get(t, (None, None))
    return (m1 is not None and m1 <= -0.25) or (m3 is not None and m3 <= -0.5 and (m1 or 0) < 0.1)
def _poss(co): return co + ("'" if co.endswith("s") else "'s")
ROLE_MV = {'new', 'join', 'promo', 'named', 'upcoming', 'upcoming_interim', 'expanded', 'spin'}
def short_note(r):
    """Dec 28 2026 (owner's wording): who we are first, then one congratulation on a verified recent milestone written as
    indication + phase (no trial names, abbreviations), plus the new CFO role for recent moves. Under 200 characters."""
    fi, co, m = r.get('fi'), r.get('co'), CG.get(r['t'])
    if not fi: return ''
    if mood_off(r['t']): m = None; r = dict(r, mv=None, note='')
    if m: m = m[4:] if m.lower().startswith('the ') else m
    role = r.get('mv') in ROLE_MV or 'congrats on the new' in (r.get('note') or '')
    rl = 'new ' + ('CFO ' if 'CFO' in (r.get('ti') or '') else '') + 'role'
    cg = (' Congrats on ' + rl + ' and ' + m + '!') if (m and role) else (' Congrats on ' + m + '!') if m else (' Congrats on ' + rl + '!') if role else ''
    for who in ("I'm a biotech investor at Enavate ($600M fund, NYC)", "I'm a biotech investor at Enavate (NYC)", "I invest in biotech at Enavate"):
        n = 'Hi ' + fi + ', ' + who + ' and been following ' + _poss(co) + ' progress.' + cg + ' Happy to stay in touch.'
        if len(n) <= 200: return n
    return n
CR = {'STRONG BUY': 0, 'LONG': 1, 'WATCH': 2, 'HOLD': 3, 'AVOID': 4, 'SHORT': 5, 'STRONG SHORT': 6}
TA = {r['ta']: (r['area'], r['area_i'], r['ta_i'], r['ta_label']) for r in C}
def first(n):
    n = re.sub(r'\(.*?\)', '', n or '').strip()
    p = [x for x in n.split() if not re.match(r'^[A-Z]\.$', x) and x not in ('Dr.', 'Mr.', 'Ms.')]
    return p[0] if p else n
rows = []
for r in C:
    x = {'t': r['ticker'], 'co': r.get('nick') or r['company'], 'nm': r['name'], 'ti': r['title'], 'fi': r['first'], 'note': r['note'], 'ch': r['chars'],
         'u': r['url'], 'uk': r['url_kind'], 'ar': r['area'], 'ai': r['area_i'], 'ta': r['ta'], 'tl': r['ta_label'], 'tai': r['ta_i'],
         'rk': r['rank'], 'er': r.get('er'), 'call': r.get('call')}
    for k, v in (('mv', r.get('move')), ('md', r.get('move_d')), ('src', r.get('src')), ('no', r.get('noout')), ('br', r.get('bg_roles')), ('be', r.get('bg_edu')),
                 ('bf', r.get('bg_fun')), ('bs', r.get('bio_src')), ('bfm', r.get('bio_form'))):
        if v: x[k] = v
    ins = [s for s in (r.get('ins1'), r.get('ins2'), r.get('ins3')) if isinstance(s, str) and s.strip()]
    if ins: x['ins'] = ins
    rows.append(x)
for p in PK['rows']:
    c = PN.get(p['ticker'], {}); area, ai, tai, tl = TA.get(p['ta'], ('Other', 8, 9, p['ta'] or 'Other'))
    nm = c.get('name'); co = p.get('nick') or p['name']
    q = (nm + ' ' + co) if nm else ('CFO ' + co)
    x = {'t': p['ticker'], 'co': co, 'nm': nm or '', 'ti': c.get('title') or ('Finance lead not found in filings' if not nm else ''), 'fi': first(nm) if nm else '',
         'note': '', 'ch': 0, 'u': c.get('li') or ('https://www.linkedin.com/search/results/people/?keywords=' + urllib.parse.quote(q)), 'uk': c.get('li_kind') or 'search',
         'ar': area, 'ai': ai, 'ta': p['ta'], 'tl': tl, 'tai': tai, 'rk': CR.get(p.get('call'), 3), 'er': None, 'call': p.get('call'),
         'pk': p.get('reason') or 'parked', 'mc': p.get('mc')}
    if c.get('url'): x['src'] = 'Signs the ' + (c.get('form') or 'latest filing') + ' filed ' + (c.get('d') or '') + ' (SEC).'; x['bs'] = c['url']; x['bfm'] = c.get('form')
    if not nm: x['src'] = 'No finance officer found in the latest filing; the button searches LinkedIn for the CFO.'
    rows.append(x)
out = {'asof': '2026-12-07', 'n_cov': len(C), 'n_pk': len(PK['rows']), 'rows': rows, 'snap': SNAP}
for x in rows:
    x['n2'] = short_note(x); x['c2'] = len(x['n2'])
# Dec 28 2026: owner-reviewed notes override the generated short note
HN = json.load(open(D / 'outreach-notes-hand.json')) if (D / 'outreach-notes-hand.json').exists() else {}
for x in rows:
    if (HN.get(x['t']) or {}).get('n2'): x['n2'] = HN[x['t']]['n2']; x['c2'] = len(x['n2'])
# Dec 28 2026: campaigns (data/outreach-campaigns.json, from scripts/plan_outreach_campaigns.py): which campaign and note variant
# each company is in; variant B carries its own plain note (n3)
CP = json.load(open(D / 'outreach-campaigns.json')) if (D / 'outreach-campaigns.json').exists() else {}
for x in rows:
    a = (CP.get('assign') or {}).get(x['t'])
    if a: x['cp'] = a['c']; x['cv'] = a['v']
    if a and a['v'] == 'B' and (CP.get('notes_b') or {}).get(x['t']): x['n3'] = CP['notes_b'][x['t']]; x['c3'] = len(x['n3'])
if CP: out['camp'] = CP.get('campaigns', [])
(D / 'outreach.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('outreach.json', len(rows), 'rows', (D / 'outreach.json').stat().st_size // 1024, 'KB')
