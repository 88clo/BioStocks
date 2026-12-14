"""Dec 14 2026 monthly run: names that moved 25%+ vs XBI since Nov 30 and were not in the main event check.
Read from the companies' own SEC 8-K/6-K filings (the run's web-search allowance was used up by the main check).
- NMRA (-43%): 8-K Dec 10 (https://www.sec.gov/Archives/edgar/data/1885522/000119312526492673/): resources go to NMRA-215
  (obesity, Ph1 SAD data 1Q27); every other program, including the lead NMRA-511 (V1a antagonist, Alzheimer's agitation),
  is paused pending future funding; a private placement funds operations only into 2Q27. An unfunded, paused Ph1/2 program
  is mostly an option: PoS 15% -> 5%.
- PRQR (-37%): positive full Ph1 AX-0810 data Dec 9 (6-K); the fall is a sell-the-news move, no input change.
- BBOT (-33%): Nov 30 early data (24% ORR in KRAS G12D PDAC for BBO-11818); inputs were re-judged Nov 27, unchanged.
- COGT (-32%, 29% day Dec 8) and PLYX, OKYO, BRVE, DRUG, AVXL, VYGR, ARMP, IRD, CRDF, CGTX, GOSS, VRXA, STRO, VKTX: no
  company filing explains the move; left to the stale scan (price-shock flags hold them out of the book) and listed for the owner."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
for r in D:
    if r['ticker'] == 'NMRA':
        r['pos'] = 0.05; r['probadj_sales'] = r['peak_sales'] * 0.05
        r['val_note'] = 'PoS 5%: Neumora paused NMRA-511 (Alzheimer\'s agitation) on Dec 10 2026 pending future funding and put its money into NMRA-215 (obesity, Ph1); cash lasts only into 2Q27, so the lead is an unfunded option.'
        r['catalyst'] = 'NMRA-215 Ph1 SAD data (obesity) 1Q27'; r['cat_date'] = '2027-03-31'; r['cat_timing'] = '1Q27'
        r['eff_short'] = (r.get('eff_short') or '') + ' Dec 10 2026: NMRA-511 and other programs paused pending funding; focus on NMRA-215.'
        r['inputs_reviewed'] = r['last_verified'] = '2026-12-14'
        r.setdefault('inputs', {})['events'] = 'Dec 10 2026: pipeline paused except NMRA-215; private placement; runway into 2Q27.'
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('patched NMRA')
