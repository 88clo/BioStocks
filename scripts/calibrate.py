"""Learn from history (Nov 27 2026, PM review: 'learn from historical lessons over time', no fixed formulas).
Reads the graded catalyst post-mortems (data/postmortems.json, built from frozen weekly expectations) and scores two
forecasters on every resolved event with a clear outcome:
  - ours: pe, our probability of a good outcome;
  - the market's: pm = -dn / (up - dn), the probability at which the price is fair given the moves we expected
    (if the price already balanced a good and a bad outcome, that is the odds it was paying for).
Brier score (mean squared error of a probability, lower = better) for each, overall and by event type and stage.
The weight on our view in the scenarios is set by relative accuracy (inverse Brier), shrunk toward 50/50 by a prior worth
PRIOR events, so a handful of readouts cannot swing it: w = (n*w_hat + PRIOR*0.5) / (n + PRIOR).
Also writes plain-language lessons: where we were over- or under-confident (our average pe vs how often it came good).
Writes data/calibration.json; the page reads w. Run monthly (and whenever post-mortems are rebuilt)."""
import json, pathlib, datetime as dt, collections
root = pathlib.Path(__file__).resolve().parents[1]
PRIOR = 20
pm_ = json.load(open(root / 'data/postmortems.json'))
ev = [e for e in pm_.get('events', []) if e.get('outcome') in ('good', 'bad') and not e.get('dup')]
rows = []
for e in ev:
    x = e.get('expected') or e
    pe, up, dn = x.get('pe'), x.get('up'), x.get('dn')
    if pe is None: continue
    pmk = x.get('pm')
    if pmk is None and up and dn and up > 0 and dn < 0: pmk = -dn / (up - dn)
    y = 1.0 if e['outcome'] == 'good' else 0.0
    rows.append({'t': e.get('t'), 'ty': x.get('ty') or e.get('ty') or 'other', 'stage': e.get('stage') or '', 'pe': pe, 'pm': pmk, 'fw': x.get('fw'), 'y': y,
                 'src': e.get('src') or 'weekly', 'osrc': e.get('outcome_src') or 'price'})
def brier(L, k): 
    v = [(r[k] - r['y']) ** 2 for r in L if r.get(k) is not None]
    return (sum(v) / len(v), len(v)) if v else (None, 0)
bo, n = brier(rows, 'pe'); bm, nm = brier([r for r in rows if r['pm'] is not None], 'pm')
# Dec 28 2026: the weight on our view compares us with the market on the SAME events (head to head). It used to set our Brier on
# all our events against the market's on the subset it had, which mixed different questions (26 vs 21 events).
_hh = [r for r in rows if r['pm'] is not None]
if _hh:
    bo, n = brier(_hh, 'pe'); bm, nm = brier(_hh, 'pm')
if bo is not None and bm is not None and n:
    w_hat = (1 / max(bo, 1e-4)) / ((1 / max(bo, 1e-4)) + (1 / max(bm, 1e-4)))
    w = (n * w_hat + PRIOR * 0.5) / (n + PRIOR)
else:
    w_hat, w = None, 0.5
by = collections.defaultdict(list)
for r in rows: by[r['ty']].append(r)
types, lessons = [], []
for ty, L in sorted(by.items(), key=lambda kv: -len(kv[1])):
    a, _ = brier(L, 'pe'); b, _ = brier([r for r in L if r['pm'] is not None], 'pm')
    mp = sum(r['pe'] for r in L) / len(L); hit = sum(r['y'] for r in L) / len(L)
    types.append({'type': ty, 'n': len(L), 'our_avg_p': round(mp, 3), 'came_good': round(hit, 3), 'brier_ours': a and round(a, 4), 'brier_market': b and round(b, 4)})
    if len(L) >= 5 and abs(mp - hit) >= 0.15:
        lessons.append('%s: we gave %d%% on average and %d%% came good (%d events): we were %s; shade new %s odds %s.' % (
            ty, round(mp * 100), round(hit * 100), len(L), 'over-confident' if mp > hit else 'under-confident', ty, 'down' if mp > hit else 'up'))
# Dec 18 2026: Brier by forecaster - ours (pe), the price's (pm) and the odds framework's (fw, event-level, frozen before the
# event once r.pos_fw exists) - each on every event it has, and on the events all of them have (the fair head-to-head).
def bs(L, k):
    v = [(r[k] - r['y']) ** 2 for r in L if r.get(k) is not None]
    return {'brier': round(sum(v) / len(v), 4) if v else None, 'n': len(v)}
both = [r for r in rows if r.get('pm') is not None]; allx = [r for r in both if r.get('fw') is not None]
by_source = {'ours': bs(rows, 'pe'), 'market': bs(rows, 'pm'), 'framework': bs(rows, 'fw'),
             'head_to_head_ours_market': {'n': len(both), 'ours': bs(both, 'pe')['brier'], 'market': bs(both, 'pm')['brier']},
             'head_to_head_all_three': {'n': len(allx), 'ours': bs(allx, 'pe')['brier'], 'market': bs(allx, 'pm')['brier'], 'framework': bs(allx, 'fw')['brier']},
             'by_event_source': {k: sum(1 for r in rows if r['src'] == k) for k in ('weekly', 'precat', 'backfill')},
             'by_outcome_source': {k: sum(1 for r in rows if r['osrc'] == k) for k in ('manual', 'text', 'price')}}
# Dec 28 2026 (PM review): our odds are no longer averaged with the price's. Instead they are corrected by OUR OWN record:
# for each stage, the log-odds gap between how often our events came good and what we said, shrunk toward zero by
# n / (n + 20) and capped at +/-0.3 (rates clamped to 10-90%). The page applies it to the lead's odds (calibration-data.shift).
import math
def _lg(x): x = min(.9, max(.1, x)); return math.log(x / (1 - x))
_MAP = {'Ph1 readout': ['Phase 1'], 'Ph2 readout': ['Phase 1/2', 'Phase 2'], 'Ph3 readout': ['Phase 2/3', 'Phase 3'],
        'PDUFA': ['Filed'], 'FDA decision': ['Filed'], 'Filing / acceptance': ['Filed']}
_acc = {}
for ty, L in by.items():
    for st in _MAP.get(ty, []):
        a_ = _acc.setdefault(st, [0, 0.0, 0.0]); a_[0] += len(L); a_[1] += sum(r['pe'] for r in L); a_[2] += sum(r['y'] for r in L)
shift = {}
for st, (n_, sp, sy) in _acc.items():
    g = (_lg(sy / n_) - _lg(sp / n_)) * n_ / (n_ + PRIOR)
    shift[st] = {'s': round(max(-.3, min(.3, g)), 3), 'n': n_, 'ours': round(sp / n_, 3), 'came_good': round(sy / n_, 3)}
out = {'w': round(w, 3), 'n': n, 'brier_ours': bo and round(bo, 4), 'brier_market': bm and round(bm, 4), 'w_raw': w_hat and round(w_hat, 3),
       'prior_events': PRIOR, 'shift': shift, 'blend': 'off (Dec 28 2026): w is reported only; values use our own odds', 'by_source': by_source, 'by_type': types, 'lessons': lessons, 'built': dt.date.today().isoformat(),
       'basis': ('%d resolved events: our Brier %.3f vs the market\'s %.3f.' % (n, bo, bm)) if n and bo is not None and bm is not None else
                'No resolved events with a clear outcome yet: our PoS and the market\'s implied PoS are weighted equally until the record builds.'}
json.dump(out, open(root / 'data/calibration.json', 'w'), indent=1)
print('calibration: w=%.2f from %d resolved events' % (w, n))
# how many gradeable events the schedule holds by the end of Q1 2027 (binary, about the lead, one per name per 10 days)
import sys; sys.path.insert(0, str(root / 'scripts')); from catalyst_rules import binary, about_lead
today = dt.date.today().isoformat(); up = {}
for r in json.load(open(root / 'data/data.json')):
    for x in r.get('cat_sched') or []:
        d = str(x.get('d') or '')[:10]
        if 'done' in str(x.get('st') or '') or not d or not (today <= d <= '2027-03-31') or not binary(x) or not about_lead(r, x.get('e')): continue
        if any(abs((dt.date.fromisoformat(d) - dt.date.fromisoformat(o)).days) <= 10 for o in up.get(r['ticker'], [])): continue
        up.setdefault(r['ticker'], []).append(d)
k = sum(len(v) for v in up.values())
print('scheduled binary lead events to Mar 31 2027: %d across %d names -> about %d gradeable events by then if most resolve clearly (now %d)' % (k, len(up), n + int(k * 0.7), n))
