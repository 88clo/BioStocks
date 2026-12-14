"""CGEM benchmark text (runbook checklist item): the lead is CLN-978, a CD19xCD3 T-cell engager in refractory autoimmunity,
not an EGFR exon-20 NSCLC drug. Benchmark rewritten against the bars that matter for it."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
B = ("Refractory SLE: autologous CD19 CAR-T gave drug-free remission in all 8 SLE patients of the Erlangen series (Schett, NEJM 2024), "
     "the bar for deep B-cell reset; approved add-ons move response modestly (anifrolumab BICLA 48% vs 32% placebo, TULIP-2; "
     "belimumab SRI-4 ~58% vs 44%, BLISS). A T-cell engager has to approach CAR-T depth without conditioning chemotherapy.")
for r in D:
    if r['ticker'] == 'CGEM':
        r['benchmark'] = B
        r['bench_short'] = 'Refractory SLE: CD19 CAR-T drug-free remission (8/8, Erlangen); anifrolumab BICLA 48% vs 32%.'
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('CGEM benchmark rewritten')
