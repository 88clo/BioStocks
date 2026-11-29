"""Re-judged: the 9 names whose hand-written view disagreed with the model, plus the names at the top of the pitch view
(MLTX, XNCR, ACHV, RGNX). Nov 28 2026. Each change has its reason in val_note; inp_review is cleared."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path)); T = json.load(open(path.replace('data.json', 'theses.json')))
P = lambda name, peak, pos, y: dict(name=name, peak=peak, pos=pos, y=y)
CH = {
 'CELC': dict(pos_comm=0.70, programs=[P('gedatolisib, PIK3CA-mutant cohort (VIKTORIA-1)', 1.5e9, 0.5, 1)], coverage='complete',
   val_note="Launch odds 70% (was the 50% default): a 76% cut in progression or death (HR ~0.24) in PIK3CA wild-type HR+/HER2- breast cancer with no direct wild-type competitor; weekly IV dosing is the drag. Added the PIK3CA-mutant cohort, which reads out separately."),
 'PGEN': dict(peak_sales=1.2e9, pos_comm=0.60, net_income=35.8e6,
   val_note="Peak $1.2B (was $1.8B): recurrent respiratory papillomatosis is rare (roughly 15-20K US adults), so the peak is patients actually treated x a gene-therapy price. Launch odds 60%. Net income updated to Q3's +$35.8M, so the stall case is valued as a profitable product."),
 'KYMR': dict(peak_sales=10.0e9, pos=0.65, programs=[P('KT-579 oral IRF5 degrader (lupus)', 2.0e9, 0.15, 5)], coverage='complete',
   val_note="Peak $10B (was $5.4B), PoS 65%: KT-621 is an oral STAT6 degrader with dupilumab-class efficacy in BROADEN2 (EASI -72% vs -27%). Dupixent sells about $14B a year across atopic dermatitis, asthma, COPD and EoE; a once-daily pill that matches it can take a large share of a market still growing. Ph3 and long-term safety are the risks. Added KT-579."),
 'AMPH': dict(ps_mult=2.0,
   val_note="Sales multiple 2x (was the standard 3x): an injectable-generics business with BAQSIMI facing rebate and 340B erosion, an open FDA warning letter and $613M of debt earns well below a typical branded product's margin."),
 'RANI': dict(pos=0.05,
   val_note="PoS 5% (was 11%): oral delivery of peptides by device has a long history of failure, there is bioavailability data but no weight-loss data, and cash covers well under a year, so most outcomes include heavy dilution first."),
 'OCS': dict(peak_sales=0.6e9, pos=0.20,
   val_note="Peak $600M (was $1.2B), PoS 20%: acute optic neuritis is a short treatment course for about 20K US cases a year, and neuroprotection has repeatedly failed to turn biomarker signals into approvals."),
 'TSHA': dict(pos=0.50,
   val_note="PoS 50% (was 45%): all 12 Part A patients gained at least one milestone with no dose-limiting toxicity, and the FDA has agreed a single-arm pivotal path; Neurogene's NGN-401 is the competitor."),
 'HRTX': dict(deal="Agreed to sell its assets to CorMedix (Nov 9 2026); value to holders depends on debt payoff and costs",
   val_note="Pending sale to CorMedix: the price tracks the deal terms, not our scenarios, so no directional call."),
 'EBS': dict(ps_mult=1.5,
   val_note="Sales multiple 1.5x (judged): government biodefense contracts plus declining OTC NARCAN, with net debt, are worth well below a growing branded product per dollar of sales."),
 'MLTX': dict(peak_sales=1.5e9, pos=0.70,
   val_note="Peak $1.5B (was $2.2B), PoS 70%: VELA-1 met every endpoint, but VELA-2 missed the composite primary (HiSCR75 delta 9%, p=0.053) on a high placebo response, though it was significant on the treatment-policy analysis; FDA feedback supported filing, and the BLA went in Sep 30. Week-52 response (67% HiSCR75) has no placebo arm. Sonelokimab would be the third IL-17 drug in HS, so its share is smaller than the leaders'; psoriatic arthritis (IZAR-1 positive) adds some."),
 'XNCR': dict(programs=[P('XmAb942 anti-TL1A (ulcerative colitis)', 2.0e9, 0.15, 5), P('royalties (Ultomiris, Monjuvi; to verify after any monetization)', 0.15e9, 1.0, 0)], coverage='complete',
   val_note="Added XmAb942 (TL1A, a crowded target) and the royalty stream (check whether part has been sold). The lead, XmAb819, is early with a small, toxic dataset."),
 'ACHV': dict(val_note="Re-checked: the June CRL was manufacturing and labeling only; ORCA-2 and ORCA-3 efficacy stands (abstinence 32.6% vs 7.0% at weeks 9-12). Peak $1.04B reflects a generic-varenicline market where better tolerability must earn the premium."),
 'RGNX': dict(programs=[P('sura-vec (ABBV-RGX-314) wet AMD, AbbVie partnership (RGNX share)', 1.5e9, 0.45, 2)], coverage='complete',
   val_note="Added sura-vec, the AbbVie-partnered wet AMD gene therapy with pivotal toplines due; RGNX shares US profits. The class-level safety scrutiny after Elevidys deaths is the main risk to RGX-202's accelerated approval."),
}
n = 0
for r in D:
    c = CH.get(r['ticker'])
    if not c: continue
    for k, v in c.items():
        if k == 'val_note': r['val_note'] = 'Re-judged Nov 28 2026: ' + v
        else: r[k] = v
    r.pop('inp_review', None); r['inp_review_done'] = '2026-11-28'; n += 1
# MLTX hand-written view: honest about the controlled data
th = T['theses'].get('MLTX')
if th: th['th_view'] = "Sonelokimab's two Ph3s were significant on the treatment-policy analysis (VELA-2 missed the composite, p=0.053, on a high placebo), 67% reached HiSCR75 at week 52 without a placebo arm, and the BLA went in on Sep 30."
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(T, open(path.replace('data.json', 'theses.json'), 'w'), ensure_ascii=False, indent=1)
print('re-judged:', n)
