"""Immunic (IMUX): both relapsing-MS Phase 3s failed (Dec 8 2026). Missed by the Dec 14 weekly run, which ranked IMUX #1.
Source: 8-K Ex.99.1, Dec 8 2026 (https://www.sec.gov/Archives/edgar/data/1280776/000119380526001583/e665951_ex99-1.htm)
- ENSURE-1 (HR 0.88, 95% CI 0.70-1.11, p=0.269) and ENSURE-2 (HR 0.87, 0.70-1.10, p=0.245) missed time to first relapse
  at 72 weeks; secondaries consistent with no meaningful effect; no new safety signals. No NDA; relapsing MS and the ENSURE /
  EMPhASIS extensions discontinued. Progressive MS (CALLIPER OLE, planned PROTECT-MS Ph3) "under review"; comprehensive
  strategic review; capital preservation; runway guidance to follow. IMU-856: strategic alternatives. 19.99% of Gliomic.
- Stock $7.70 -> $1.08 (Dec 8), $0.76 Dec 11. Sep 30: cash $132.0M, total liabilities $32.0M; ~$30M/quarter burn before cuts.
  Share count 42.5M (common + pre-funded, matches Q3 weighted basic 42.8M) is right; the 22.9M $8.73 warrants are not in it
  and expire 30 days after topline, worthless.
Inputs: lead -> progressive MS (Ph3 not started, under review; same drug just failed in relapsing MS): efficacy 1,
differentiation 2, PoS 0.04, peak $0.5B.
Call: AVOID by judgement (call_override, approved by the PM Dec 14 2026). Left alone the model treats a failed company
trading below cash as a cash-backed long (as with ZURA). Here what common holders get depends on a strategic review that has
not reported: Q4 burn, trial close-out and wind-down costs, a possible reverse merger. We have no edge on that. Remove the
override once the review reports and the cash left for shareholders can be estimated."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
for r in D:
    if r['ticker'] != 'IMUX': continue
    r.update({
        'indication': 'Progressive MS (Ph3 PROTECT-MS under review). Relapsing MS discontinued after both Ph3s failed (Dec 8 2026)',
        'ind_short': 'Progressive MS (under review); relapsing MS failed',
        'lot': 'Progressive MS',
        'stage': 'Phase 2',
        'stage_full': 'Relapsing MS: Ph3 ENSURE-1/2 FAILED (Dec 8 2026), discontinued. Progressive MS: Ph2 CALLIPER done; Ph3 PROTECT-MS not started, under review',
        'efficacy': 'Ph3 ENSURE-1/2 (relapsing MS, n=2,221) FAILED Dec 8 2026: time to first relapse HR 0.88 (p=0.269) and 0.87 (p=0.245); secondaries consistent with no meaningful effect; no new safety signals. Ph2 CALLIPER (progressive MS): ~20-24% reduction in 24-week confirmed disability worsening (Ph2, not confirmed).',
        'eff_short': 'Both relapsing-MS Ph3s failed (HR 0.88 / 0.87, p=0.27 / 0.25; Dec 8 2026). Progressive MS rests on a Ph2 CALLIPER signal (~20% less disability worsening), now under review.',
        'efkey': 'Ph3 failed Dec 8 2026',
        'effsig': 1, 'diffscore': 2, 'diff': 'Low',
        'diff_detail': 'Low: the same oral DHODH drug just failed two 1,100-patient relapsing-MS Ph3s; the progressive-MS signal is a Ph2 effect weaker than the BTK class (tolebrutinib).',
        'pos': 0.04, 'peak_sales': 0.5e9, 'probadj_sales': 0.02e9, 'peak_pts': 5000,
        'peak_basis': 'Progressive-MS option only, if the company runs PROTECT-MS at all: ~5,000 x $100K = $0.5B',
        'catalyst': 'Strategic review outcome, PROTECT-MS go/no-go and updated cash runway (timing not given; expect by the 10-K, ~Mar 2027)',
        'cat_timing': 'Q1 2027', 'cat_date': '2027-03-31', 'cat_mos': 3.5, 'cat_lab': '1Q27',
        'cat_sched': [
            {'t': 'Dec 8', 'e': 'ENSURE-1/2 Ph3 topline (relapsing MS): both FAILED', 's': '2026-12-08', 'd': '2026-12-08', 'lab': 'Dec 8', 'p': 4, 'st': 'done'},
            {'t': '1Q27', 'e': 'Strategic review outcome, PROTECT-MS go/no-go, cash runway update', 's': '2027-01-01', 'd': '2027-03-31', 'lab': '1Q27', 'p': 3, 'st': 'up'}],
        'next_cat': {'lab': '1Q27', 'd': '2027-03-31', 's': '2027-01-01', 'e': 'Strategic review outcome, PROTECT-MS go/no-go, cash runway update', 'k': 0, 'n': 1},
        'nc': '1Q27 Strategic review outcome and PROTECT-MS go/no-go', 'sc': 'Strategic',
        'sci_risk': 'Lead failed in relapsing MS; progressive MS is a Ph2 signal on the same drug, and the company may not fund the Ph3.',
        'val_risk': 'Trades at ~0.3x Sep 30 net cash (~$100M), but Q4 burn, wind-down costs and the review outcome decide what is left for shareholders.',
        'value_driver': 'Cash left after the strategic review; the progressive-MS program is an option only.',
        'call_override': 'AVOID',
        'call_reason': 'Both relapsing-MS Ph3s failed Dec 8 2026 (stock -90%). Lead discontinued; what is left is cash whose use depends on a strategic review that has not reported. No edge until it does.',
        'pitch': 'Both ENSURE Ph3s failed (HR 0.88 / 0.87); relapsing MS discontinued. Avoid until the strategic review says how much cash reaches shareholders.',
        'pitch_concise': 'Both ENSURE Ph3s failed; avoid until the strategic review reports.',
        'val_note': 'ENSURE-1/2 failed Dec 8 2026. Value is ~$100M net cash at Sep 30 less Q4 burn and wind-down costs, plus a small progressive-MS option.',
        'verdict': 'Unattractive', 'mktaware': 5,
        'hf_verdict': None, 'hf_bull': None, 'hf_bear': None, 'hf_risk': None, 'hf_wrong': None,
        'ol_me': 'Ph3s failed; cash depends on the strategic review.', 'ol_me_tone': 'r', 'ol_asof': '2026-12-14',
        'ol_sum': 'Both relapsing-MS Phase 3s failed on Dec 8 and the stock fell 90%; the price is below cash, but how much cash reaches shareholders depends on a strategic review that has not reported.',
        'ol_sum_hand': 'Both relapsing-MS Phase 3s failed on Dec 8 and the stock fell 90%; the price is below cash, but how much cash reaches shareholders depends on a strategic review that has not reported.',
        'last_verified': '2026-12-14', 'inputs_reviewed': '2026-12-14',
    })
    r['inputs'] = dict(r.get('inputs') or {}, date='2026-12-14', events='Dec 8 2026: ENSURE-1/2 failed; relapsing MS discontinued; strategic review. Feb-2026 warrants ($8.73) expire 30d after topline, out of the money.')
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('patched IMUX')
