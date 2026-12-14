"""Dec 14 2026: put this month's outcome and read-through sentences into `efficacy` (the card's full text).
eff_short is derived from efficacy by scripts/concise_text.py, so text appended only to eff_short is lost on the next run.
Sources: EV in 2026-12-14_monthly_events.py (eff_short_append) and ADD in 2026-12-14_readthrough.py. Idempotent.
Also replaces RZLT's hand one-liner, which still called upLIFT a failed Phase 3 (it met its primary on Nov 13)."""
import json, sys, os, re
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '2026-12-14_monthly_events.py')).read()
EV = json.loads(src.split("EV = json.loads(r'''")[1].split("''')")[0])
ADD = {t: (e.get('changes') or {}).get('eff_short_append') for t, e in EV.items() if (e.get('changes') or {}).get('eff_short_append')}
rt = open(os.path.join(here, '2026-12-14_readthrough.py')).read()
for t, s in re.findall(r"'(\w+)': \"(Read-through:[^\"]+)\"", rt): ADD[t] = s
ADD['NMRA'] = 'Dec 10 2026: NMRA-511 and the other programs paused pending funding; resources go to NMRA-215 (obesity).'
D = json.load(open(path)); n = 0
for r in D:
    s = ADD.get(r['ticker'])
    if s and s[:40] not in (r.get('efficacy') or ''):
        r['efficacy'] = ((r.get('efficacy') or '').rstrip() + ' ' + s).strip(); n += 1
    if r['ticker'] == 'RZLT':
        r['ol_sum'] = r['ol_sum_hand'] = ('upLIFT met its primary in tumor hyperinsulinism (13 of 16 halved IV glucose, Nov 13 2026) and the FDA invited a '
                                         'congenital-HI BLA; the question is whether a ~$150M peak justifies the cap.')
        r['ol_me'] = r['call_reason'] = 'upLIFT worked; the cap still prices more than a small-orphan peak supports.'
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('efficacy text appended for', n, 'names')
# One-liners (Areas, Ideas) that this month's events made wrong; facts only, no prices.
OL = {
 'CABA': 'All RESET trials paused (Dec 14 2026) after a fatal ICANS case in myositis; guidance withdrawn until the root cause and the FDA view are known.',
 'IVA': 'NATiV3 biopsy reads could not be reliably interpreted (Dec 9 2026); topline slips into 2027 with cash only to mid-2027 and a debt tranche at risk.',
 'ACRV': 'ACR-368 missed its interim bar and was stopped (Dec 9 2026); what is left is cash and an early WEE1/PKMYT1 program.',
 'EPRX': 'The Ph2b interim hit its primary at 120 mg, but placebo closed the gap by week 24 (46% vs 33% remission); a Phase 3 is still needed.',
 'SLGL': 'The Gorlin Phase 3 met its primary (53% fewer new facial BCCs, p=0.0135) but missed the key secondary; NDA planned Q2 2027.',
 'MBX': 'Canvuparatide works (63% vs 31%) and the monthly GLP-1/GIP MBX 4291 showed up to 10.6% weight loss at 12 weeks; a $400M raise followed.',
 'NMRA': 'NMRA-511 and the rest of the pipeline are paused pending funding (Dec 10 2026); cash reaches only 2Q27 and goes to the NMRA-215 obesity program.',
 'WVE': 'The 2026 exon-53 filing is off and Duchenne moved to partnering; value now rests on RNA editing and the INHBE obesity program.',
 'ALMS': 'NDA for envudeucitinib in psoriasis submitted Dec 9 2026 on two Phase 3s that beat apremilast; the company cut a third of staff to focus on it.',
 'ZBIO': 'The IgG4-related disease Phase 3 cut flare risk 56% (HR 0.44), with a May 27 2027 PDUFA; the lupus Phase 2 missed (Dec 1 2026).',
}
D = json.load(open(path))
for r in D:
    if r['ticker'] in OL: r['ol_sum'] = r['ol_sum_hand'] = OL[r['ticker']]
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('one-liners updated', len(OL))
