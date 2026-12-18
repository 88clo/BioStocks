"""Daily triage follow-up, Dec 18 2026 (tier-1 items from data/daily-triage.json not yet in our inputs).
Already reflected before this patch (checked, no change): XENE (MDD Ph3, 12-17 patch), ABSI (interim, 12-16), RZLT, KYTX, MLTX,
ERAS, HRMY, RYTM, GYRE, ARWR, ORKA (12-17 sweep/text refresh), PDSB (PIPE milestone, immaterial), CABA (RESET pause,
monthly refresh 12-14: odds 12%, catalyst = 1Q27 root-cause/restart plan).

- CUVL: CUV105 (non-registration Ph3, SCENESSE + NB-UVB in vitiligo) missed Dec 16: no significant T-VASI/F-VASI difference
  vs NB-UVB alone at Day 140/224 (T-VASI50 16.9% vs 14.0% at D140); well tolerated; board decision on the vitiligo program
  Jan 2027; final data mid-2027. Our value never included vitiligo (peak $200M = EPP only, launch odds 30%), so odds and peak
  are unchanged; the stock (-35%) now trades at about its $174M cash. Source:
  https://www.sec.gov/Archives/edgar/data/1290877/000149315226056944/
- ANNX: ARCHER II (vonaprument, GA) did not reach the Month-15 threshold, cleared efficacy futility and safety; continues
  masked to Month 24, topline 3Q27 (Dec 15). GA is not in our value (lead = tanruprubart in GBS, $1.8B peak, 53%); text and
  the stale "$788M cap" in the pitch fixed. Source: https://www.sec.gov/Archives/edgar/data/1528115/000119312526497468/
- CGEM (short): CLN-049 (FLT3xCD3) R/R AML at 12 ug/kg: CR/CRh 26.3% (5/19), ORR 52.6% (10/19), responses independent of
  FLT3 expression, low CRS (ASH, Dec 13). CLN-049 is not in our value; it is a risk to the short, noted in the call reason.
  Source: https://www.sec.gov/Archives/edgar/data/1789972/000119312526495209/
- AAPG: ASH Dec 14: lisaftoclax + olverembatinib in venetoclax-resistant R/R AML (n=33) ORR 30% in the AZA triplet cohort;
  pediatric newly diagnosed Ph+ ALL with olverembatinib + blinatumomab (n=40) CR/CRh/CRi 100%, MFC-MRD-negative 100% at D48.
  Supportive, outside the valued CML lead; efficacy text only. Source: https://www.sec.gov/Archives/edgar/data/2023311/000121390026129474/
- MSLE: Hercules senior secured facility up to $60M (Dec 15): $10M funded at closing, +$5M to Mar 31 2027, $25M on milestones,
  $20M at lender approval; interest-only to Dec 31 2028. Cash +$10M and debt +$10M (net cash unchanged); runway 6.0 -> ~7.1
  quarters on the funded amount. Source: https://www.sec.gov/Archives/edgar/data/1421642/000110465926137316/
- PDSB (hold): $10.98M milestone closing of the PIPE (Dec 16), completing it; cash +~$10.3M net (est., ~6% fees), runway
  3.6 -> ~6.0 quarters at the current burn; share count not updated (shares issued not stated in the release).
  Source: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=PDSB&type=8-K
- CAPR (hold): Kristi Elliott (COO/CSO) named interim CEO Dec 11 after the second CRL; text only.
  Source: https://www.sec.gov/Archives/edgar/data/1133869/000110465926136787/
"""
import json, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
path = sys.argv[1] if len(sys.argv) > 1 else str(root / 'data/data.json')
TODAY = '2026-12-18'
D = json.load(open(path)); n = 0
for r in D:
    t = r['ticker']
    if t == 'CUVL':
        eff = r.get('efficacy') or ''
        if 'CUV105' not in eff:
            r['efficacy'] = eff + ' CUV105 (vitiligo, non-registration Ph3) missed Dec 16 2026: no significant T-VASI/F-VASI difference vs NB-UVB alone at Day 140/224.'
        r['eff_short'] = 'SCENESSE is the only approved EPP drug (profitable niche); CUV105 vitiligo add-on Ph3 missed Dec 16 2026 (no significant VASI gain vs NB-UVB alone).'
        for e in r.get('cat_sched') or []:
            if 'CUV105' in (e.get('e') or ''):
                e.update({'st': 'done', 'out': 'Missed: no significant VASI benefit vs NB-UVB alone (Dec 16 2026)', 'd': '2026-12-16', 's': '2026-12-16', 'lab': 'Dec 16'})
            if 'CUV107' in (e.get('e') or '') and e.get('st') == 'late':
                e.update({'st': 'und', 'out': 'pivotal start not confirmed; vitiligo program under board review (Jan 2027)'})
        if not any('board decision' in (e.get('e') or '') for e in r.get('cat_sched') or []):
            r.setdefault('cat_sched', []).insert(0, {'t': 'Jan 27', 'e': 'Board decision on the SCENESSE vitiligo program after CUV105', 's': '2027-01-01', 'd': '2027-01-31', 'lab': "Jan '27", 'p': 2, 'st': 'up'})
        r['next_cat'] = {'lab': "Jan '27", 'd': '2027-01-31', 's': '2027-01-01', 'e': 'Board decision on the SCENESSE vitiligo program after CUV105', 'k': 0, 'n': 3}
        r['nc'] = "Jan '27 Board decision on the vitiligo program"; r['cat_lab'] = "Jan '27"
        r['call_reason'] = 'Vitiligo (CUV105) missed Dec 16, but our value was EPP only; at ~cash the profitable EPP franchise is priced at little.'
        r['ol_sum'] = r['ol_sum_hand'] = 'Vitiligo missed (Dec 16) and the stock fell 35% to about cash; we never valued vitiligo, so the profitable EPP franchise is now nearly free.'
        r['ol_me'] = 'EPP franchise near cash; vitiligo option gone.'
        r['pitch'] = 'Scenesse is the sole approved EPP drug and profitable; after the vitiligo miss the stock is about its $174M cash, so the EPP business is priced near zero; bitopertin is the threat.'
        r['inputs_reviewed'] = TODAY; n += 1
    elif t == 'ANNX':
        r['call_reason'] = 'Long: tanruprubart is the first drug to beat placebo in Guillain-Barré (Ph3, n=241); GA (ARCHER II) missed Month 15 but continues to Month 24, and GA was never in our value.'
        r['pitch'] = 'Single-infusion tanruprubart improved EQ-VAS at week 1 (p=0.0089) in Ph3 n=241; US BLA guided Q4 2026. The GA readout slipped to 3Q27 after missing Month 15, which we did not value.'
        r['val_note'] = 'Value is GBS only; ARCHER II (GA) missed the Month-15 threshold Dec 15 2026, continues to Month 24 (3Q27) and is an unvalued option.'
        r['inputs_reviewed'] = TODAY; n += 1
    elif t == 'CGEM':
        r['call_reason'] = 'Short: CLN-978 lupus/RA signals are early and the company is worth well above its {cash} of cash; risk: CLN-049 R/R AML ORR 52.6% (CR/CRh 26%) at ASH.'
        ex = r.get('efficacy') or ''
        if 'CLN-049' not in ex:
            r['efficacy'] = ex + ' CLN-049 (FLT3xCD3) R/R AML, ASH Dec 2026: 12 ug/kg ORR 52.6% (10/19), CR/CRh 26.3%, low CRS.'
        r['inputs_reviewed'] = TODAY; n += 1
    elif t == 'AAPG':
        ex = r.get('efficacy') or ''
        if 'ASH 2026' not in ex:
            r['efficacy'] = ex + ' ASH 2026: lisaftoclax+olverembatinib in venetoclax-resistant R/R AML (n=33) ORR 30% (AZA triplet); pediatric Ph+ ALL with blinatumomab (n=40) CR/CRh/CRi 100%.'
        r['inputs_reviewed'] = TODAY; n += 1
    elif t == 'MSLE':
        if not r.get('debt'):
            r['cash'] = (r.get('cash') or 0) + 10e6; r['debt'] = 10e6
            r['runway_q'] = 7.1
        r['val_note'] = 'Hercules facility up to $60M (Dec 15 2026): $10M funded, $5M more to Mar 2027, $45M on milestones/lender approval.'
        r['inputs_reviewed'] = TODAY; n += 1
    elif t == 'PDSB':
        if 'PIPE completed' not in (r.get('val_note') or ''):
            r['cash'] = (r.get('cash') or 0) + 10.3e6; r['runway_q'] = 6.0
            r['val_note'] = 'PIPE completed Dec 16 2026 ($10.98M milestone closing; cash added net of est. fees).'
        r['inputs_reviewed'] = TODAY; n += 1
    elif t == 'CAPR':
        vn = r.get('val_note') or ''
        if 'interim CEO' not in vn:
            r['val_note'] = vn + ' Kristi Elliott (COO/CSO) became interim CEO Dec 11 2026.'
        r['inputs_reviewed'] = TODAY; n += 1
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
# stories: CUVL had no story; add one (<=48 chars per line)
sp = root / 'data/stories.json'
if sp.exists():
    S = json.load(open(sp))
    S['rows']['CUVL'] = {'hook': 'Profitable EPP drug priced at about cash', 'proof': 'Only approved EPP therapy; ~$60-90M sales', 'risk': "Disc's bitopertin wins EPP approval",
                         'src': ['https://www.sec.gov/Archives/edgar/data/1290877/000149315226056944/']}
    S['rows'].setdefault('ANNX', {})['risk'] = 'US filing slips or FDA wants a 2nd trial'
    json.dump(S, open(sp, 'w'), ensure_ascii=False, indent=1)
print('patched', n, 'names')
