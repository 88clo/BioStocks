"""Dec 14 2026: schedule entries the event check resolved but the text match in 2026-12-14_monthly_events.py missed.
ALMS NDA submitted Dec 9 (8-K); KYTX rolling BLA completed (Nov 12); SYRE SPY002/SPY003 Part A data reported Jun 15 / Sep 8;
OCUL's NDA filing slips into 2027 (rolling submission started Dec 2026). Then re-run normalize_catalysts.py."""
import json, sys, re
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
# the curated next-catalyst line (nc) regenerates schedule entries, so it must follow the new key catalyst
import importlib.util, os
spec = importlib.util.spec_from_file_location('ev', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-14_monthly_events.py'))
src = open(spec.origin).read(); EV = json.loads(src.split("EV = json.loads(r'''")[1].split("''')")[0])
NEWCAT = {t for t, e in EV.items() if (e.get('changes') or {}).get('catalyst')} | {'NMRA', 'ALMS', 'KYTX', 'OCUL'}
for r in D:
    if r['ticker'] in NEWCAT and r.get('catalyst'):
        r['nc'] = ((r.get('cat_timing') or '') + ' ' + r['catalyst']).strip()
FIX2 = [('KYTX', r'KYSA-8', 'done', '1-year SPS data reported (49% T25FW improvement)'), ('PHAT', r'pHalcon-EoE|EoE.*topline', 'done', 'positive Nov 30 2026: histologic response 37.5% vs 6.8%'),
        ('NMRA', r'NMRA-511|agitation', 'done', 'paused Dec 10 2026 pending funding')]
FIX = {'ALMS': (r'NDA submission', 'done', 'submitted Dec 9 2026'), 'KYTX': (r'rolling BLA completion', 'done', 'completed Nov 12 2026'),
       'SYRE': (r'SPY002.*SPY003', 'done', 'Part A data reported Jun 15 and Sep 8 2026'),
       'OCUL': (r'NDA filing', 'move', '2027-06-30')}
for r in D:
    f = FIX.get(r['ticker'])
    if not f: continue
    for c in r.get('cat_sched') or []:
        if c.get('st') != 'done' and re.search(f[0], c.get('e', ''), re.I):
            if f[1] == 'done': c['st'] = 'done'; c['out'] = f[2]
            else: c['e'] = 'AXPAXLI rolling NDA completion (wet AMD; started Dec 2026, completion in 2027)'; c['s'] = '2027-01-01'; c['d'] = f[2]; c['lab'] = '1H27'; c['t'] = '1H27'
for t, pat, st, out in FIX2:
    for r in D:
        if r['ticker'] != t: continue
        for c in r.get('cat_sched') or []:
            if c.get('st') != 'done' and re.search(pat, c.get('e', ''), re.I): c['st'] = 'done'; c['out'] = out
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('catalyst fixes applied')
