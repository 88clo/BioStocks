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
         'note': '', 'ch': 0, 'u': 'https://www.linkedin.com/search/results/people/?keywords=' + urllib.parse.quote(q), 'uk': 'search',
         'ar': area, 'ai': ai, 'ta': p['ta'], 'tl': tl, 'tai': tai, 'rk': CR.get(p.get('call'), 3), 'er': None, 'call': p.get('call'),
         'pk': p.get('reason') or 'parked', 'mc': p.get('mc')}
    if c.get('url'): x['src'] = 'Signs the ' + (c.get('form') or 'latest filing') + ' filed ' + (c.get('d') or '') + ' (SEC).'; x['bs'] = c['url']; x['bfm'] = c.get('form')
    if not nm: x['src'] = 'No finance officer found in the latest filing; the button searches LinkedIn for the CFO.'
    rows.append(x)
out = {'asof': '2026-12-07', 'n_cov': len(C), 'n_pk': len(PK['rows']), 'rows': rows, 'snap': SNAP}
(D / 'outreach.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('outreach.json', len(rows), 'rows', (D / 'outreach.json').stat().st_size // 1024, 'KB')
