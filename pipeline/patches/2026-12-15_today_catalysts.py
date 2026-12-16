"""Dec 15 2026 (Today page review): catalyst and one-liner text that the page showed out of date.
- IVA: the two Q4 2026 NATiV3 topline entries were still 'up' after the Dec 9/14 delay (topline not delivered; biopsy re-read,
  timing 2027). Marked done so the lead event is the Q1 2027 update; the Dec 14 'NOT delivered' entry stays.
- CTY: ASH data Dec 12 2026 (company release): FXI knockdown 61/79/88% at 15/50/150 mg in healthy volunteers, 95% at 300 mg in
  adults with inherited thrombosis risk (7 of 8), ~6 months' durability after one dose, no serious AEs; no bleeding or VTE
  outcomes. The one-liner still described only the first healthy-volunteer cohorts.
  https://www.morningstar.com/news/globe-newswire/9894866/city-therapeutics-presents-phase-1-data-for-city-fxi-and-nonclinical-data-for-city-tfr2-at-ash
Checked, not changed: PRAX Dec 27 is relutrigine's PDUFA (extended from Sep 27; company release), a different drug from the
lead ulixacaltamide (PDUFA Jan 29 2027): the page now labels non-lead events. RGNX: both Q4 2026 events are real (sura-vec
pivotal topline with AbbVie; RGX-202 pre-BLA meeting, BLA Q1 2027, Q3 2026 release); the key flag on sura-vec stays."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
for r in D:
    if r['ticker'] == 'IVA':
        for c in r.get('cat_sched', []):
            if c.get('st') == 'up' and c.get('lab') == '4Q26' and 'NATiV3' in c.get('e', '') and 'topline' in c.get('e', ''):
                c['st'] = 'done'; c.pop('k', None); c['e'] += ' (not delivered; delayed to 2027)'
        nx = [c for c in r['cat_sched'] if c.get('st') == 'up' and c.get('k')]
        if nx: c = nx[0]; r['next_cat'] = {'lab': c['lab'], 'd': c['d'], 's': c['s'], 'e': c['e'], 'k': 1, 'n': sum(1 for x in r['cat_sched'] if x.get('st') == 'up')}
    if r['ticker'] == 'CTY':
        t = ('$1.5B for a factor XI siRNA with only Phase 1 knockdown data (88% in healthy volunteers, 95% at 300 mg in inherited-risk '
             'adults, ~6 months per dose; ASH Dec 12) and no bleeding or clotting outcomes, while antibody rivals are years ahead.')
        r['ol_sum'] = r['ol_sum_hand'] = t
        r['eff_short'] = 'Ph1 (ASH Dec 12 2026): FXI knockdown 61/79/88% at 15/50/150 mg in healthy volunteers, 95% at 300 mg in inherited-risk adults; ~6 months per dose; no bleeding/VTE endpoints.'
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('patched IVA CTY')
