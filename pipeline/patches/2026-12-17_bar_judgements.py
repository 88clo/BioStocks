"""PM-approved judgements from the Dec 17 2026 benchmark review (data/benchmark-review-2026-12-17.json).
The bar in BCG-unresponsive NMIBC is now J&J's Inlexzo (TAR-200, gemcitabine intravesical system), approved Sep 9 2025:
82% complete response (n=83, CIS +/- papillary). Source: https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-gemcitabine-intravesical-system-non-muscle-invasive-bladder-cancer
The desmoid bar is now two gamma-secretase inhibitors: nirogacestat (Ogsiveo, DeFi ORR 41%, PFS HR 0.29) and varegacestat
(IMNM, RINGSIDE Ph3 ORR 56% vs 9%, PFS HR 0.16, n=156; PDUFA Apr 28 2027).
Source: https://www.businesswire.com/news/home/20260530890115/en/Immunome-Announces-Detailed-Phase-3-RINGSIDE-Data-for-Varegacestat-in-Adults-with-Progressing-Desmoid-Tumors-at-the-2026-ASCO-Annual-Meeting

- TARA (TARA-002): odds 40% -> 33%. Its BCG-unresponsive cohort (63% any-time CR, 43% at 12 months) now trails an
  approved 82%, so a BCG-unresponsive single-arm BLA is weaker; the case rests on BCG-naive (72% any-time, ~55% at 12 months)
  where BCG shortage leaves room. Peak $850M kept: BCG-naive is the larger slice and the data there are unchanged.
- PBLS (zolucatetide): peak $2.55B -> $1.25B. A third entrant in desmoid behind nirogacestat (approved) and varegacestat
  (PDUFA Apr 2027) takes a minority share; 72% single-arm ORR (13/18) is promising but untested against a randomized bar.
  The other Wnt-driven tumors (ACP, ameloblastoma, SPN, APC-mutant CRC) stay as options, not in the base peak.
- RLMD (NDV-01): peak $937M -> $650M and differentiation 4 -> 3. Inlexzo is an approved intravesical gemcitabine;
  NDV-01 (gemcitabine/docetaxel) shows a 94-96% CR on small numbers (n=23-51), and CG Oncology is ~2 years ahead.
- CGON (cretostimogene): peak $2.7B -> $2.2B (~-20%). 75.5% CR in BCG-unresponsive is no longer best (Inlexzo 82%);
  PIVOT-006 in intermediate risk (HR 0.32) remains the main value.
No call_override; calls follow the model."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
def setpk(r, peak):
    r['peak_sales'] = peak
    if r.get('net_price'):
        n = peak / r['net_price']; n = float(f"{n:.2g}")
        r['treated'] = int(n); r['peak_pts'] = int(n)
    if r.get('pos') is not None: r['probadj_sales'] = round(peak * r['pos'])
U = {
 'TARA': dict(pos=0.33,
   call_reason='Case rests on BCG-naive (72% any-time CR, ~55% at 12 mo); BCG-unresponsive 43% at 12 mo trails approved Inlexzo 82%, so odds 33%.',
   val_note='Approval odds 33%: BCG-unresponsive 12-month CR 43% now trails Inlexzo\'s approved 82%; the BCG-naive cohort (BCG shortage) carries the case.',
   val_risk='Below the BCG-unresponsive bar (Inlexzo 82% CR); needs BCG-naive data to carry a BLA.',
   ol_me='BCG-naive is the case; unresponsive trails Inlexzo.'),
 'PBLS': dict(peak=1.25e9, diffscore=None,
   peak_basis='Third entrant in desmoid behind nirogacestat (approved) and varegacestat (PDUFA Apr 2027) at a minority share, plus early Wnt-tumor options: ≈{n} patients × $170K = $1.25B',
   val_note='Peak $1.25B (was $2.55B): desmoid now has two gamma-secretase inhibitors (Ogsiveo ORR 41%; varegacestat ORR 56%, HR 0.16); other Wnt tumors are options, not base case.',
   val_risk='$3.6B prices a franchise; desmoid alone supports ~$1.25B peak as the third entrant.',
   ol_me='Third desmoid entrant priced as a franchise; Ph3 reads 2029.'),
 'RLMD': dict(peak=6.5e8, diffscore=3,
   val_note='Peak $650M (was $937M): Inlexzo is an approved intravesical gemcitabine (82% CR); NDV-01 adds docetaxel with 94% CR on small numbers.',
   val_risk='Approved Inlexzo and CGON ahead; NDV-01 data are small (n=23-51); Ph3 execution and funding.',
   peak_basis='NDV-01 in BCG-unresponsive and intermediate-risk NMIBC behind Inlexzo and cretostimogene: ≈{n} patients × $27K = $650M'),
 'CGON': dict(peak=2.2e9,
   val_note='Peak $2.2B (was $2.7B): 75.5% CR in BCG-unresponsive no longer leads (Inlexzo 82%); intermediate-risk PIVOT-006 (HR 0.32) is the main value.',
   val_risk='$7B prices an NMIBC backbone; BCG-unresponsive is now second to Inlexzo.',
   peak_basis='cretostimogene in intermediate-risk NMIBC (PIVOT-006) plus BCG-unresponsive behind Inlexzo: ≈{n} patients × $180K = $2.2B',
   value_driver='Intermediate-risk PIVOT-006 (recurrence HR 0.32) and 75.5% CR with ~28-mo DOR in BCG-unresponsive (Inlexzo 82% leads); funded to 2029.'),
}
for r in D:
    u = U.get(r['ticker'])
    if not u: continue
    if 'pos' in u: r['pos'] = u['pos']; r['probadj_sales'] = round((r.get('peak_sales') or 0) * u['pos'])
    if 'peak' in u: setpk(r, u['peak'])
    if u.get('diffscore'): r['diffscore'] = u['diffscore']
    for k in ('call_reason', 'val_note', 'val_risk', 'ol_me', 'value_driver'):
        if u.get(k): r[k] = u[k]
    if u.get('peak_basis'):
        r['peak_basis'] = u['peak_basis'].replace('{n}', f"{int(r.get('treated') or 0):,}")
    r['inputs_reviewed'] = '2026-12-17'
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
# stories: TARA's risk line reflects the new bar
try:
    S = json.load(open('data/stories.json'))
    t = S['rows'].get('TARA')
    if t: t['risk'] = 'Unresponsive 43% at 12 mo vs Inlexzo 82%'
    j = S['rows'].get('RLMD')
    if j: j['risk'] = 'Inlexzo approved; CG Oncology ~2 years ahead'
    json.dump(S, open('data/stories.json', 'w'), ensure_ascii=False, indent=1)
except FileNotFoundError: pass
try:
    T = json.load(open('data/theses.json'))
    th = T['theses'].get('PBLS')
    if th and '$4.1B' in str(th.get('th_view')):
        th['th_view'] = 'Pair short vs IMNM: priced as a franchise for a desmoid drug whose Ph3 reads in 2029, two years after IMNM is approved.'
        json.dump(T, open('data/theses.json', 'w'), ensure_ascii=False, indent=1)
except FileNotFoundError: pass
print('patched TARA PBLS RLMD CGON')
