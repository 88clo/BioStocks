"""Deciding endpoint for the book and pitch names (Nov 28 2026): the result that actually gets the drug approved and paid
for, written before the event (the Compass lesson: we underwrote response rate when the market underwrote survival)."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
EP = {
 'RGNX': "Accelerated approval on micro-dystrophin expression, then the confirmatory functional result; after Elevidys deaths, the safety record matters as much as expression",
 'UPB': "Ph3 exacerbation-rate reduction vs placebo in severe asthma, with dosing every three to six months as the commercial edge",
 'ACHV': "Approval on resubmission (the CRL was manufacturing and labeling only), then scripts against cheap generic varenicline",
 'KYTX': "BLA acceptance and approval in stiff-person syndrome on functional improvement; durability without chronic immunosuppression is what payers will pay for",
 'VNDA': "Quimilza approval (Dec 12) and BYSANTI uptake; sales, not approvals, decide the value",
 'IRWD': "STARS-2 confirmatory Ph3 in short bowel syndrome: reduction in parenteral support vs placebo",
 'GPCR': "Weight loss and tolerability vs injectable GLP-1s at 36-52 weeks; an oral small molecule must match on efficacy with lower discontinuation",
 'PHAT': "Prescription growth and net price in erosive esophagitis against generic PPIs; exclusivity protection",
 'CADL': "FDA agreement on the assay and filing path, then BLA on the randomized Ph3's disease-free survival",
 'OCUL': "NDA filing and approval of AXPAXLI on non-inferior vision vs aflibercept with fewer injections (durability is the whole case)",
 'NTLA': "Approval (PDUFA Mar 10), then uptake of a one-time edit against convenient chronic prophylaxis; long-term safety of in vivo editing",
 'MLTX': "BLA acceptance and approval; then share in HS as the third IL-17 drug. The controlled week-16 delta, not week-52 open data, sets the label",
 'MPLT': "Randomized Ph2 symptom change (PANSS-type scale) vs placebo; schizophrenia has high placebo response, so effect size and dropouts decide it",
 'NRIX': "CLL-306 Ph3 progression-free survival vs pirtobrutinib; durability in BTK-resistant patients",
 'RNAC': "AURORA Ph3 MG-ADL change vs placebo, against FcRn and complement drugs already approved",
 'RZLT': "upLIFT Ph3 hypoglycemia-event reduction (mid-December), then BLA",
 'ABSI': "Hair-count change vs placebo at the 13-week interim in androgenetic alopecia (a small, early read)",
 'TRAX': "Mucosal healing in celiac disease after gluten challenge (Ph1b cohort 2)",
 'SMMT': "Overall survival in a Western randomized trial (HARMONi-3/7); the FDA's CRL turned on survival in a mostly Chinese population",
 'KRSA': "Phase 1 safety and target engagement (early; no efficacy read)",
 'APMD': "Approval (PDUFA Feb 28), then real-world persistence: the effect is about 4 AHI events/hour vs placebo and 21% stopped for side effects",
 'BLTE': "Approval on lesion growth (PDUFA Feb 12); then whether the geographic-atrophy Ph3 (PHOENIX) works, which carries most of the valuation",
 'TARS': "XDEMVY growth (scripts, net price); the Ph2 toplines in ocular rosacea and Lyme prevention are options",
 'KYMR': "Ph3 EASI-75 and IGA vs placebo at week 16 and long-term safety of an oral degrader; dupilumab-class efficacy is the bar",
 'CELC': "Launch uptake in PIK3CA wild-type and the PIK3CA-mutant sNDA (PDUFA Jun 25 2027) on progression-free survival",
}
n = 0
for r in D:
    if r['ticker'] in EP: r['endpoint'] = EP[r['ticker']]; n += 1
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('deciding endpoints:', n)
