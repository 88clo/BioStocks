"""Dec 1 2026 universe review (see the review doc): judged input changes, no-short flags, a pending deal, removals and
area fixes. Each change carries its reason in r.review_note. Usage: python3 pipeline/patches/2026-12-01_universe_review.py
"""
import json
P = 'data/data.json'; D = json.load(open(P))
NOTE = {}
def setf(t, why, **kw):
    for r in D:
        if r['ticker'] == t:
            r.update(kw); r['review_note'] = why; r['inp_review'] = '2026-12-01'; NOTE[t] = why; return
    print('missing', t)
# peak sales / odds changes, each with the reason
setf('SNDX', 'Peak raised: Revuforj $60.7M in Q3 (+90% y/y) plus Niktimvo profit share; menin leader, frontline upside', peak_sales=1.3e9)
setf('KURA', 'Peak cut to its economic share: Komzifti is second to Revuforj in NPM1 and US profits are split 50/50 with Kyowa Kirin', peak_sales=2.0e8)
setf('ELVN', 'Odds and peak raised: Merck paid $6.7B for Terns, so a differentiated CML drug is worth more than we assumed', peak_sales=3.5e9, pos=0.5)
setf('LXEO', 'Odds raised: FDA alignment on an accelerated path using cardiac biomarkers and frataxin expression', pos=0.30)
setf('ENTX', 'Peak cut: osteoporosis is generic-dominated, anabolics are reserved for high-risk patients; Forteo peaked near $1.6B', peak_sales=8.0e8)
setf('PVLA', 'Peak cut: approval is near-certain but microcystic lymphatic malformations support ~$1B, not $1.6B', peak_sales=1.0e9)
setf('AKBA', 'Peak cut: Vafseo is marketed for dialysis anemia but uptake is slow against ESAs', peak_sales=2.5e8)
setf('CHRS', 'Peak cut: Loqtorzi is a small PD-1 in nasopharyngeal cancer', peak_sales=1.2e8)
setf('BCAX', 'Peak and odds cut: petosemtamab (Genmab/Merus) leads EGFR-targeted head and neck; Bicara is second', peak_sales=8.0e8, pos=0.2)
setf('UPB', 'Peak cut: a TSLP-receptor antibody competes with Tezspire; positive Phase 2, but +585% overstated it', peak_sales=1.2e9)
setf('RGNX', 'Peak cut: micro-dystrophin gene therapies split a shrinking ambulatory market after Elevidys safety events', peak_sales=1.0e9)
setf('LENZ', 'Peak cut: the VIZZ launch has been slow; presbyopia drops are a cash-pay market', peak_sales=1.5e8)
setf('CUVL', 'Peak cut: Scenesse is a slow, profitable niche; vitiligo unproven', peak_sales=2.0e8)
setf('AAPG', 'Peak raised: olverembatinib approved in China with a global Phase 3 and a Takeda option; CML is worth more after Merck/Terns', peak_sales=7.0e8)
setf('AGEN', 'Odds raised: 0% recurrence at 32 months in neoadjuvant MSS CRC vs ~20-30% expected with surgery alone (small n)', pos=0.30)
setf('HUMA', 'Odds cut: weak Symvess trauma launch and about two quarters of cash; AV access needs a dilutive raise first', pos=0.15)
setf('GALT', 'Odds cut: the varices signal was secondary and in a subgroup; $12M cash', pos=0.08)
setf('GYRE', 'Odds cut: China-only data; the US path needs its own trial', pos=0.45)
setf('KLRA', 'Odds cut: weaker data and later timing than Structure at a higher price', pos=0.25)
setf('GUTS', 'Odds cut: limited appetite for an endoscopic procedure under anesthesia', pos=0.30)
setf('VOGX', 'Odds cut: Amylyx avexitide leads post-bariatric hypoglycemia in Phase 3; Vogenx needs randomized data', pos=0.08)
setf('PROK', 'Odds cut: autologous cell therapy needing biopsy and injections; unclear mechanism; PROACT-1 decides', pos=0.20)
setf('ADAG', 'Odds cut: shaky response rates; Agenus is moving to the larger neoadjuvant setting', pos=0.10)
setf('NBP', 'Odds cut: zolbetuximab and the CLDN18.2 ADC wave arrive first', pos=0.15)
setf('EIKN', 'Odds cut: unimpressive efficacy even in combination', pos=0.06)
setf('MAIA', 'Odds cut: telomere-targeting data not differentiated enough', pos=0.10)
setf('BDTX', 'Odds cut: Arrivent and others lead in PACC/exon 20 EGFR', pos=0.04)
setf('GERN', 'Odds cut: modest uptake of Rytelo in MDS anemia', pos=0.38)
setf('BHVN', 'Odds cut: good IgG-degrader data, but cash burn is fast relative to $164M cash', pos=0.32)
setf('CADL', 'Odds trimmed: Phase 3 disease-free survival win is real, but adoption of intraprostatic viral injection and a non-survival endpoint add risk', pos=0.55)
setf('NRIX', 'Odds trimmed: BeiGene BTK degrader is ahead', pos=0.40)
setf('RNAC', 'Odds trimmed: cash is the risk in a Phase 3 cell therapy', pos=0.40)
setf('IRWD', 'Odds trimmed: apraglutide needs a confirmatory Phase 3; Linzess is eroding', pos=0.25)
# shorts we will not run: profitable or fast-growing businesses with no negative catalyst, or real data
NS = {'KRYS': 'profitable, growing 30%, buying back stock', 'HALO': 'royalties up 44%; the patent cliff is years away',
      'TGTX': 'Briumvi grows 50%+ with raised guidance', 'KNSA': 'Arcalyst grows 58% and is profitable',
      'ROIV': 'Lisraya approved and the Genevant LNP lawsuit are real upside', 'UTHR': 'two positive IPF Phase 3s plus buybacks',
      'PTGX': 'icotrokinra and rusfertide royalties; a takeover candidate', 'MIRM': 'growing base business and breakthrough designation in PSC',
      'PRAX': 'strong essential-tremor Phase 3', 'ALKS': 'orexin agonist franchise and Avadel revenue', 'AXSM': 'Auvelity label broadened to AD agitation',
      'CYTK': 'aficamten approved and launching; takeover floor', 'MDGL': 'Rezdiffra launch momentum', 'BMRN': 'base business and analyst targets argue against a short',
      'KYMR': 'the oral STAT6 data were a clear win', 'ORKA': 'excellent twice-yearly IL-23 data', 'CORT': 'relacorilant ovarian survival win',
      'PBLS': '72% response in desmoid: rich but real', 'SLS': 'positive Phase 3 survival analysis', 'ATRA': 'strong efficacy; filed',
      'VSTM': 'VS-7375 G12D data competitive though early', 'RXRX': 'fair; FAP is small', 'CBIO': 'PD-1xVEGF follower with cash near half the cap',
      'MGNX': 'below cash', 'PRLD': 'KAT6A degrader is a real option', 'RLAY': 'fair', 'COGT': 'fair after filing', 'XNCR': 'real efficacy',
      'TSHA': 'Rett milestones data; further along than peers', 'DTIL': 'good paired-biopsy data', 'CRVS': 'strong Phase 1 AD data',
      'AQST': 'resubmitted; small and binary', 'SMMT': 'HARMONi-6 and the improving Western survival trend make a short into HARMONi-3 a coin flip',
      'IBRX': 'retail squeeze risk', 'TNGX': 'strong combination data with daraxonrasib', 'OCS': 'early but not overvalued', 'ALEC': None}
for t, why in NS.items():
    if why: setf(t, 'No short: ' + why, no_short=why)
setf('RYTM', 'Pending deal: AstraZeneca offered about $124-134 a share (non-binding, Nov 2026)', deal='AstraZeneca non-binding offer ~$124-134/share (Nov 2026)')
setf('LNTH', 'Being acquired by Curium for about $8B', ta='Acquired / Inactive', deal='Curium ~$8.0B (Q3 2026)')
setf('PTCT', "Moved to neuroscience: votoplam (Huntington's) is the option; Sephience (PKU) is launching; vatiquinone got a CRL", ta='Neurodegeneration',
     indication="Huntington's disease (votoplam); PKU (Sephience, approved); Friedreich ataxia (vatiquinone CRL)")
setf('IAM', 'Moved to HER2+ breast with the other HER2 programs', ta='Cancer GYN')
setf('BCYC', 'Lead program is now the EphA2 bicycle toxin conjugate (BT5528); the Nectin-4 program was deprioritized', drug='BT5528 — EphA2 bicycle toxin conjugate (+ zelenectide pevedotin, Nectin-4, deprioritized)')
n0 = len(D); D = [r for r in D if r['ticker'] != 'RDY']
print('removed', n0 - len(D), '| changed', len(NOTE))
json.dump(D, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
# launch odds for approved products (valParts reads pos_comm for y0=0)
D = json.load(open(P))
for t, pc, why in [('SNDX', 0.75, 'Launch odds raised: seven straight quarters of double-digit Revuforj growth; enterprise value about 1x annualized revenue'),
                   ('KURA', 0.5, 'Launch odds cut to even: Komzifti is second to Revuforj in NPM1'),
                   ('HUMA', 0.15, 'Launch odds cut: weak Symvess trauma launch and about two quarters of cash')]:
    for r in D:
        if r['ticker'] == t: r['pos_comm'] = pc; r['review_note'] = why
json.dump(D, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
# Dec 1 07:30 follow-up: corrections after re-checking Q3 prints
D = json.load(open(P))
for r in D:
    t = r['ticker']
    if t == 'KURA':
        r['pos_comm'] = 0.65; r['review_note'] = 'Correction: Komzifti held the majority of new menin-class starts in R/R NPM1 AML in Q3 ($13.9M, +53% q/q); Revuforj is larger overall because of KMT2A. EV is about $300M.'
    if t == 'SMMT':
        r['pos'] = 0.55; r['review_note'] = 'Odds raised to 55%: HARMONi-6 (HR 0.60 vs a PD-1 + chemo) and the Western OS trend (HR 0.76) make a squamous PFS win more likely than not; FDA still wants survival, so approval is 2028+.'
    if t == 'ASND':
        r['no_short'] = 'profitable grower (Q3 product revenue EUR366M, +89%); $18B prices roughly EUR3.5B of 2030 sales vs the EUR5B target: full, not a short'
json.dump(D, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
