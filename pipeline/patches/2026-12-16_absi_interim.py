"""Absci (ABSI): positive interim proof-of-concept from the Ph1/2a HEADLINE trial of ABS-201 in pattern hair loss (Dec 15 2026).
Source: 8-K Item 8.01, Ex.99.1, Dec 15 2026
(https://www.sec.gov/Archives/edgar/data/1672688/000167268826000156/exhibit991-26x12x15pr.htm)
- Lowest dose (300 mg): +30.6 hairs/cm2 placebo-adjusted non-vellus target-area hair count (TAHC) and +52.3 hairs/cm2 total hair
  count at 26 weeks; 600 mg and 1,200 mg cohorts "trend" up at earlier time points. Blinded aggregate safety: no treatment-related
  SAEs, mostly mild AEs; half-life >= 65 days (two or three doses a course). Full 26-week PoC data guided for 2Q 2027.
- Against our bar: the thesis said we would cover if the hair-count gain beat placebo by 20% or more (the level that justifies a
  Ph3). The release gives no baseline, but +30.6 hairs/cm2 TAHC at 26 weeks is in the range of MANE's VDPHL01 (+36.4/cm2 at month 6,
  BID) and above the usual ~15-20/cm2 for oral minoxidil/finasteride at six months, so it most likely clears that bar.
- Re-judged odds (PoS): 12% -> 30%. Before, the mechanism had only mouse data (12%, below the ~15% Ph2 base rate). A positive human
  proof of concept on the hard endpoint at 26 weeks lifts it to roughly the odds of a Ph2 asset with good PoC data (25-35%).
  Held at 30%, not higher: interim and small, only the lowest dose read out at 26 weeks, higher doses only "trend" (dose response
  not shown), safety is blinded aggregate, and approval still needs a Ph2b/Ph3 against finasteride/minoxidil and MANE.
- Peak sales unchanged ($2.5B). No call override: the model call follows the new inputs.
Note: our price cache ends Dec 14, before the Dec 15 reaction, so the cap here is pre-data until the next price refresh."""
import json, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
path = sys.argv[1] if len(sys.argv) > 1 else str(root / 'data/data.json')
D = json.load(open(path))
for r in D:
    if r['ticker'] != 'ABSI': continue
    r.update({
        'stage_full': 'ABS-201 Ph1/2a HEADLINE: positive interim PoC (Dec 15 2026; 300 mg +30.6 hairs/cm2 placebo-adjusted TAHC at 26 wks); full 26-wk PoC data 2Q 2027. Endometriosis Ph2 STORYLINE start mid-2027.',
        'efficacy': 'HEADLINE Ph1/2a interim PoC (Dec 15 2026): 300 mg cohort +30.6 hairs/cm2 placebo-adjusted non-vellus TAHC and +52.3 hairs/cm2 total hair count at 26 weeks; 600/1,200 mg trend up at earlier time points. Blinded aggregate safety: no treatment-related SAEs, mostly mild AEs; half-life >= 65 days (2-3 doses a course). Full 26-week data 2Q 2027.',
        'eff_short': 'Interim Ph2a: +30.6 hairs/cm2 placebo-adjusted TAHC at 26 weeks (300 mg); no treatment-related SAEs.',
        'efkey': 'positive interim PoC Dec 15 2026',
        'effsig': 3, 'pos': 0.30,
        'endpoint': 'Placebo-adjusted hair count with a dose response across 300/600/1,200 mg in the full 26-week data (2Q 2027)',
        'catalyst': 'ABS-201 HEADLINE full 26-week proof-of-concept data (2Q 2027)',
        'cat_timing': '2Q 2027', 'cat_date': '2027-06-30', 'cat_mos': 6.5, 'cat_lab': '2Q27',
        'cat_sched': [
            {'t': 'Dec 15', 'e': 'ABS-201 HEADLINE interim PoC: +30.6 hairs/cm2 placebo-adjusted TAHC at 26 wks (300 mg)', 's': '2026-12-15', 'd': '2026-12-15', 'lab': 'Dec 15', 'p': 4, 'st': 'done'},
            {'t': '2Q 2027', 'e': 'ABS-201 HEADLINE full 26-week PoC data (all doses)', 'k': 1, 's': '2027-04-01', 'd': '2027-06-30', 'lab': '2Q27', 'p': 4, 'st': 'up'},
            {'t': 'mid-2027', 'e': 'Endometriosis Ph2 STORYLINE start', 's': '2027-04-01', 'd': '2027-09-30', 'lab': 'mid-27', 'p': 2, 'st': 'up'}],
        'next_cat': {'lab': '2Q27', 'd': '2027-06-30', 's': '2027-04-01', 'e': 'ABS-201 HEADLINE full 26-week PoC data (all doses)', 'k': 1, 'n': 2},
        'nc': '2Q27 ABS-201 HEADLINE full 26-week PoC data',
        'call_reason': 'ABS-201 interim PoC was positive (+30.6 hairs/cm2 placebo-adjusted at 26 wks, 300 mg) and likely clears our 20% bar; odds re-judged to 30%. The question now is dose response and durability in the full 2Q27 data.',
        'pitch': 'Interim Ph2a: +30.6 hairs/cm2 placebo-adjusted at 26 weeks on the lowest dose, in MANE VDPHL01 territory; higher doses only trend and safety is blinded, so the full 2Q27 read decides it.',
        'pitch_concise': 'Positive interim PoC (+30.6 hairs/cm2 at 26 wks, 300 mg); full data 2Q 2027.',
        'ol_sum': 'The Dec 15 interim showed +30.6 hairs/cm2 placebo-adjusted at 26 weeks on the lowest dose, in range of MANE\'s oral minoxidil; dose response and the full 2Q27 data are the test.',
        'ol_sum_hand': 'The Dec 15 interim showed +30.6 hairs/cm2 placebo-adjusted at 26 weeks on the lowest dose, in range of MANE\'s oral minoxidil; dose response and the full 2Q27 data are the test.',
        'ol_me': 'Interim PoC positive (+30.6/cm2); full data 2Q27.', 'ol_me_tone': 'y', 'ol_asof': '2026-12-16',
        'sci_risk': 'Interim and small: only 300 mg read at 26 weeks, higher doses only trend; safety blinded; must beat finasteride/minoxidil and MANE.',
        'val_note': 'PoS 30% (was 12%) after the Dec 15 positive interim PoC; peak $2.5B unchanged. Interim, lowest dose only, dose response not yet shown.',
        'inputs_reviewed': '2026-12-16', 'last_verified': '2026-12-16',
    })
    r['inputs'] = dict(r.get('inputs') or {}, date='2026-12-16', events='Dec 15 2026: positive interim PoC from HEADLINE (8-K Ex.99.1); full 26-week data 2Q 2027.')
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
# the hand thesis (data/theses.json) said "no efficacy data"; bring it up to date
tp = root / 'data/theses.json'
T = json.load(open(tp))
t = T['theses'].setdefault('ABSI', {})
t['th_view'] = 'ABS-201 interim PoC was positive: +30.6 hairs/cm2 placebo-adjusted at 26 weeks on the lowest dose, in range of MANE\'s VDPHL01, but higher doses only trend.'
t['th_miss'] = 'At {cap} the market implies ~{imp} odds that ABS-201 reaches a $2.5B peak; we use {ours}. One interim cohort is not a dose-response, and hair loss is crowded (finasteride, minoxidil, MANE).'
t['th_cat'] = 'Full 26-week PoC data (2Q 2027). We are wrong if the 600/1,200 mg cohorts fail to beat 300 mg or the placebo-adjusted gain falls below ~20 hairs/cm2.'
json.dump(T, open(tp, 'w'), ensure_ascii=False, indent=1)
print('patched ABSI')
