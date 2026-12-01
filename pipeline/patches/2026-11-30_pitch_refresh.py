"""Pitch refresh (Nov 30 2026). Facts re-verified for the four pitched names; theses rewritten as the pitch states them.
SMMT cash includes AstraZeneca's $2.0B equity investment (completed Oct 5 2026; Summit Q3 8-K: $629.8M + $2.0B).
Usage: python3 pipeline/patches/2026-11-30_pitch_refresh.py [data/data.json]
"""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path)); tp = path.replace('data.json', 'theses.json'); T = json.load(open(tp))
F = {'SMMT': {'cash': 2629800000.0, 'last_verified': '2026-11-30',
              'pitch_concise': "FDA rejected ivonescimab (Nov 13): survival missed and 93% of progression events came from China; it asked for a new global trial. HARMONi-3 is now the US case (squamous primary analysis ~YE26, non-squamous 1H27); ~$2.6B cash after AstraZeneca's $2B at $18.36."},
     'MLYS': {'last_verified': '2026-11-30',
              'pitch_concise': "Two positive pivotals (−9.1 and −7.9 mmHg placebo-adjusted) and a Dec 22 PDUFA; the stock is ~2x cash because AstraZeneca's Baxfendy (approved May 18) launched slowly (~1,400 starts by Q2). The debate is class uptake, not approval."},
     'NTLA': {'last_verified': '2026-11-30',
              'pitch_concise': "HAELO: 87% fewer attacks, 62% attack- and therapy-free after one dose; priority review, PDUFA Mar 10 2027, no adcom. $615M cash plus up to $400M OrbiMed loan funds into 2028; enterprise value under $1B."},
     'ABSI': {'last_verified': '2026-11-30',
              'pitch_concise': "No efficacy data yet: single-dose safety and a ~65-day half-life in 32 adults. The 13-week hair-loss interim (Dec 2026) is early for hair biology (approved drugs read at ~6 months); 26-week data early 2027."}}
TH = {'SMMT': {'th_view': "Short: the FDA rejected ivonescimab (Nov 13) for a survival miss and China-heavy data, and asked for a new global trial; the US case now rests on HARMONi-3, yet the company is still worth {cap}.",
               'th_cat': "HARMONi-3 squamous primary progression analysis with an early survival look (~YE2026), non-squamous in 1H 2027. We would cover if squamous shows a survival hazard ratio of 0.75 or better in a Western-weighted population."},
      'MLYS': {'th_cat': "FDA decision Dec 22 2026, then launch metrics and AstraZeneca's Baxfendy sales as the class read-across. We are wrong if the label restricts use for potassium, or if Baxfendy sales stay flat through mid-2027."}}
n = 0
for r in D:
    if r.get('ticker') in F:
        r.update(F[r['ticker']]); n += 1
for k, v in TH.items():
    T['theses'].setdefault(k, {}).update(v)
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':')) if '--compact' in sys.argv else json.dump(D, open(path, 'w'), ensure_ascii=False)
json.dump(T, open(tp, 'w'), ensure_ascii=False, indent=1)
print('pitch refresh: updated', n, 'companies,', len(TH), 'theses')
