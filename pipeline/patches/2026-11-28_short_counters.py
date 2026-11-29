"""Bull cases for the book's shorts (Nov 28 2026): the strongest argument against each short, shown as the counter-argument
in Ideas. For longs the counter-argument is the written scientific risk (sci_risk)."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
C = {
 'RZLT': "Tumor-induced hypoglycemia has no approved drug, interim responders were 7 of 8, and a clean upLIFT readout in mid-December could support a BLA and revive interest in the congenital program.",
 'ABSI': "The 13-week hair-loss interim in December could show real growth; a long-acting anti-prolactin-receptor antibody would be first-in-class in a large cash-pay market, and the AI platform carries pharma partnerships.",
 'TRAX': "Mucosal healing after gluten challenge is the endpoint regulators care about and no celiac drug is approved; a second positive cohort could re-rate the stock, and the same mechanism is in EoE.",
 'SMMT': "Ivonescimab beat pembrolizumab on progression-free survival head-to-head in China (HARMONi-2); if HARMONi-3 or -7 show survival in Western patients it becomes a multi-billion first-line lung cancer franchise.",
 'KRSA': "Brain-shuttle antibodies such as Roche's trontinemab have cleared amyloid faster with less ARIA; if Phase 1 confirms target engagement, partnering interest could re-rate it quickly.",
}
n = 0
for r in D:
    if r['ticker'] in C: r['counter'] = C[r['ticker']]; n += 1
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('short counters:', n)
