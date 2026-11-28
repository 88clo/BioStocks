"""APMD re-judged on the published Phase 3 data; BLTE marked as fully valued (single asset). Nov 28 2026."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path)); n = 0
CH = {
 'APMD': dict(peak_sales=5.0e8, pos=0.80,
   eff_short="Ph3 SynAIRgy (n=646, published AJRCCM): AHI -3.3 vs +0.7 events/h pbo at W26 (difference -4.0, p=0.001; topline geometric-mean change -55.6% vs -19.1%); pooled with LunAIRo -39% vs -13%. AE discontinuation 21% vs 3% (insomnia, dry mouth, GI).",
   val_note="Peak $500M, PoS 80% (Nov 28 2026, was $1.2B / 85%): the published effect is modest in absolute terms (-4 AHI events/h vs placebo) and 21% stopped for side effects. Of ~6-8M diagnosed US patients, about half fail or refuse CPAP; a pill with this profile reaches perhaps 150K patients at ~$3K net, plus ex-US. GLP-1s cover the obese majority. Two positive Ph3s keep approval likely; atomoxetine's heart-rate and blood-pressure effects are the label risk. The company will likely need to raise to launch."),
 'BLTE': dict(coverage='single',
   val_note="Fully valued: a single asset (tinlarebant: Stargardt NDA, PDUFA Feb 12 2027, priority review; geographic atrophy Ph3 PHOENIX). DRAGON cut lesion growth 36% with no visual-acuity benefit yet; mechanism-related visual effects (delayed dark adaptation, xanthopsia, night vision) led 4 of 69 to stop. Competition: City Therapeutics' RBP4 siRNA (Ph1, data mid-2027) and Alkeus' gildeuretinol. Scarcity value is real (Biogen paid $5.6B for Apellis, Astellas ~$5.9B for Iveric)."),
}
for r in D:
    for k, v in CH.get(r['ticker'], {}).items():
        if r.get(k) != v: r[k] = v; n += 1
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('apmd/blte:', n, 'fields')
