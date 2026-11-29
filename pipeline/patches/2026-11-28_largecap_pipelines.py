"""The 20 largest companies held at Watch because the scenarios valued only the lead (Nov 28 2026). Each gets its other
products and programs, judged from first principles (patients x price for the program; odds from stage and evidence;
years to approval), added through r.programs (or r.book_add for an existing business the lead does not cover), and
coverage='complete' so the call can be long, short or watch on the whole company. Values are central estimates for the
monthly review to refine; each val_note says what was added and why.
"""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
P = lambda name, peak, pos, y: dict(name=name, peak=peak, pos=pos, y=y)
CH = {
 'INSM': ([P('ARIKAYCE incl. first-line MAC (ENCORE)', 0.9e9, 0.9, 1), P('TPIP inhaled treprostinil (PAH, PH-ILD)', 2.5e9, 0.5, 3)], None,
          "Added ARIKAYCE (about $450M/yr now; first-line MAC label from ENCORE) and TPIP (Ph3 in PAH and PH-ILD; inhaled treprostinil is a proven class, so odds are moderate). The lead stays Brinsupri."),
 'BNTX': ([P('COVID vaccine franchise (declining)', 1.8e9, 1.0, 0), P('HER2 ADC trastuzumab pamirtecan (with Duality)', 2.0e9, 0.5, 2), P('mRNA cancer vaccines (autogene cevumeran)', 1.5e9, 0.2, 4)], None,
          "Added the declining COVID franchise, the HER2 ADC (late-stage, partnered) and the individualized mRNA vaccines (early, low odds). Most of the value is still the ~$18.6B of cash."),
 'ALNY': ([P('Onpattro, Givlaari, Oxlumo and Leqvio royalties', 1.4e9, 1.0, 0), P('zilebesiran (hypertension, with Roche; Alnylam share)', 2.5e9, 0.4, 4), P('mivelsiran (CAA / Alzheimer’s)', 2.0e9, 0.15, 5)], None,
          "Added the rest of the marketed RNAi portfolio and royalties, zilebesiran (outcomes trial still to read out; Alnylam keeps about half) and mivelsiran (early, low odds). Nucresiran is part of the TTR franchise already in the lead."),
 'ASND': ([], None, "Reviewed: the lead already combines YORVIPATH, navepegritide and SKYTROFA at a $3B peak. No other program large enough to add; coverage complete."),
 'BBIO': ([P('infigratinib (achondroplasia; PROPEL 3 positive Feb 2026, NDA 3Q26)', 1.5e9, 0.85, 1), P('encaleret (ADH1; Ph3 positive)', 0.6e9, 0.85, 1), P('BBP-418 (LGMD2I; Ph3)', 0.5e9, 0.75, 1)], None,
          "Added infigratinib (PROPEL 3 met its primary endpoint, +1.74 cm/yr vs placebo, published in NEJM; launch expected 2027), encaleret and BBP-418. Net debt is already in net cash."),
 'NBIX': ([P('CRENESSITY growth beyond today (CAH)', 1.0e9, 0.8, 2), P('osavampator (MDD adjunct; Ph3)', 2.5e9, 0.4, 3), P('direclidine (M4 agonist, schizophrenia; Ph3)', 2.0e9, 0.4, 3)], None,
          "The model already counts today's INGREZZA and CRENESSITY sales (about $4.5B/yr at the standard multiple; INGREZZA faces an IRA price from 2027). Added CRENESSITY's growth and the two Ph3 programs, osavampator and direclidine, which were not in the number."),
 'JAZZ': ([P('zanidatamab first-line gastroesophageal (HERIZON-GEA-01)', 2.0e9, 0.8, 1), P('dordaviprone (Modeyso, H3 K27M glioma)', 0.4e9, 1.0, 0)], None,
          "The model already counts today's ~$5B/yr of sales (Xywav, Epidiolex, Rylaze, Zepzelca) at the standard multiple, with ~$5.6B of debt netted from cash; generic oxybate erodes the sleep franchise. Added zanidatamab's first-line gastroesophageal label and dordaviprone."),
 'BMRN': ([], None, "Reviewed: the lead already covers VOXZOGO, the Amicus products and the enzyme portfolio at a $5B peak. Coverage complete."),
 'HALO': ([P('device and other royalties (Antares autoinjectors, Elektrofi)', 0.35e9, 0.9, 1)], None,
          "Added the autoinjector business and other delivery royalties. ENHANZE remains the lead."),
 'KRYS': ([P('ophthalmic B-VEC (DEB eye lesions)', 0.15e9, 0.8, 1), P('KB707 inhaled IL-2/IL-12 (NSCLC)', 1.5e9, 0.1, 5)], None,
          "Added the ophthalmic label extension and KB707 (early oncology, low odds). VYJUVEK remains the lead."),
 'PRAX': ([P('relutrigine (SCN2A/SCN8A DEE; registrational)', 1.0e9, 0.55, 2), P('vormatrigine (focal epilepsy)', 2.0e9, 0.45, 3)], None,
          "Added relutrigine and vormatrigine, Praxis's two epilepsy programs behind ulixacaltamide (essential tremor)."),
 'MDGL': ([P('Rezdiffra in compensated cirrhosis (outcomes trial, 2027)', 1.5e9, 0.5, 2)], None,
          "Single product: added only the cirrhosis label expansion, which is not in the MASH peak. GLP-1s (Wegovy is approved in MASH) are the competitive risk."),
 'SYRE': ([P('SPY002 anti-TL1A (half-life extended)', 3.0e9, 0.3, 4), P('SPY003 anti-IL-23 (half-life extended)', 2.0e9, 0.3, 4)], None,
          "Added the TL1A and IL-23 antibodies; combinations are the bull case and are not separately valued. Crowded targets: many entrants share each mechanism."),
 'PTGX': ([P('PN-881 oral IL-17 (early)', 1.0e9, 0.2, 4)], None,
          "Reviewed: the lead already covers the icotrokinra and rusfertide royalties. Added the oral IL-17 program."),
 'ORKA': ([P('ORKA-002 long-acting IL-17A/F', 2.0e9, 0.3, 4)], None,
          "Added the second antibody. Same crowded-target caveat as other half-life-extended immunology programs."),
 'KNSA': ([P('KPL-387 (subcutaneous IL-1R antibody, recurrent pericarditis)', 0.8e9, 0.45, 3)], None,
          "Added the follow-on antibody; it would partly replace ARCALYST, so its peak is the extra, not the whole market."),
 'RYTM': ([], None, "Reviewed: the lead already includes the hypothalamic-obesity label and oral bivamelagon. Coverage complete."),
 'CYTK': ([P('omecamtiv mecarbil (HFrEF; COMET-HF)', 1.5e9, 0.35, 2), P('ulacamten (HFpEF; Ph2)', 2.0e9, 0.15, 5)], None,
          "Added omecamtiv (a second Ph3 after an earlier CRL) and ulacamten (early)."),
 'CORT': ([P('Korlym and the hypercortisolism business (2026 guide $0.9-1.0B; generic pressure)', 0.9e9, 1.0, 0), P('relacorilant in Cushing’s (CRL Dec 2025; path being agreed with FDA)', 0.8e9, 0.4, 2)], None,
          "The lead is Lifyorli (relacorilant, approved in platinum-resistant ovarian cancer). Added the existing Cushing's business (2026 revenue guide $900M-1B) and relacorilant in Cushing's after the December 2025 CRL."),
 'AXSM': ([P('AXS-12 reboxetine (narcolepsy)', 0.4e9, 0.7, 1), P('AXS-14 esreboxetine (fibromyalgia)', 0.5e9, 0.55, 2)], None,
          "Reviewed: the lead covers Auvelity, Symbravo and Sunosi. Added the two late-stage programs."),
}
# Judged sales multiples (Nov 28 2026). The standard 3x assumes a typical branded product: ~45% margin after tax and ~10
# years to loss of exclusivity. A royalty keeps ~90% of revenue, so it is worth more per dollar of sales; a product whose
# profits are shared, or that faces generics soon, is worth less. Each value is a judgement, written in the note.
PSM = {'HALO': (5.0, 'royalty revenue (~90% margin) with patents into the 2030s'),
       'PTGX': (5.0, 'royalty revenue on icotrokinra and rusfertide (~90% margin)'),
       'KRYS': (4.0, 'gene therapy with >90% gross margin and a small specialist field force'),
       'RYTM': (3.5, 'rare-disease pricing and a small field force give higher margins than a typical product'),
       'ASND': (3.5, 'rare-endocrine pricing; high margins at scale'),
       'KNSA': (2.5, 'ARCALYST profits are split with Regeneron, so Kiniksa keeps less per dollar of sales')}
# Launch odds (pos_comm) were unjudged for these approved franchises, so the model used even odds of reaching our peak.
# Judged from each launch's trajectory against our peak (run-rate today vs peak, growth, competition).
PC = {'ASND': (0.75, 'YORVIPATH is launching strongly; company run-rate ~$1.7B against a $3B peak'),
      'BBIO': (0.55, 'Attruby is taking share, but a $6.4B peak needs a large slice of a tafamidis-led market facing generics later this decade'),
      'BMRN': (0.70, 'run-rate ~$4.1B against a $5B peak; VOXZOGO faces oral competition (infigratinib) from 2027'),
      'HALO': (0.70, 'royalties growing (Darzalex Faspro, Vyvgart Hytrulo, Opdivo Qvantig); patent disputes over rival enzymes are the risk'),
      'KRYS': (0.55, 'run-rate ~$0.5B against $1.26B in a small DEB population'),
      'MDGL': (0.50, 'strong early uptake, but GLP-1s now treat MASH too'),
      'PTGX': (0.60, 'icotrokinra royalties are just starting; oral convenience against established injectables'),
      'KNSA': (0.70, 'run-rate ~$1.1B against $1.8B, with steady growth in recurrent pericarditis'),
      'RYTM': (0.45, 'run-rate ~$0.4B against $2.7B; most of the peak depends on the hypothalamic-obesity launch'),
      'CYTK': (0.50, 'aficamten is early in launch against mavacamten'),
      'CORT': (0.40, 'Lifyorli is newly launched in platinum-resistant ovarian cancer; a $3B peak needs label expansion'),
      'AXSM': (0.45, 'run-rate ~$1.0B against $4B; the peak needs new labels (Alzheimer\u2019s agitation)'),
      'INSM': (0.60, 'Brinsupri is launching well in bronchiectasis; $7.65B is an ambitious peak')}
n = 0
for r in D:
    if r['ticker'] in PC:
        r['pos_comm'], why = PC[r['ticker']]; r['val_note_pc'] = f"Launch odds {int(r['pos_comm']*100)}%: {why}."
    if r['ticker'] in PSM:
        m, why = PSM[r['ticker']]; r['ps_mult'] = m
        r['val_note_psm'] = f'Sales multiple {m}x: {why}.'
    c = CH.get(r['ticker'])
    if not c: continue
    progs, book_add, note = c
    if progs: r['programs'] = progs
    if book_add: r['book_add'] = True
    r['coverage'] = 'complete'
    if r.get('val_note_psm'): note = note + ' ' + r.pop('val_note_psm')
    if r.get('val_note_pc'): note = note + ' ' + r.pop('val_note_pc')
    r['val_note'] = ('Whole company valued (Nov 28 2026): ' + note + (' ' + r['val_note'] if r.get('val_note') and 'Whole company valued' not in r['val_note'] else ''))[:900]
    n += 1
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('large-cap pipelines:', n)
