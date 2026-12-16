"""Dec 14 2026 read-through from this month's events onto other covered names.
- CABA (Dec 14 8-K): all RESET trials paused after a fatal ICANS case in a myositis patient given rese-cel (autologous CD19
  CAR-T). KYTX's miv-cel is the same class (autologous CD19 CAR-T) and its SPS BLA is under FDA review: expect closer safety
  review, a possible advisory committee or REMS, and slower uptake in a non-cancer population. The filed SPS data still
  make approval likely: PoS 0.88 -> 0.80.
- IVA (Dec 9): NATiV3 biopsy reads "cannot be reliably interpreted". ALT's MASH Phase 3 also rests on histology; no value
  change (the IVA problem looks trial-specific), but the risk is noted on the card.
Usage: python3 pipeline/patches/2026-12-14_readthrough.py [data/data.json]"""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
ADD = {
 'KYTX': "Read-through: Cabaletta paused all RESET trials (Dec 14 2026) after a fatal ICANS case with its autologous CD19 CAR-T in myositis; expect closer FDA safety review of miv-cel's SPS BLA and slower uptake outside cancer.",
 'ALT': "Read-through: Inventiva's NATiV3 biopsy reads proved uninterpretable (Dec 9 2026), a reminder that MASH Phase 3s rest on noisy histology reads.",
}
for r in D:
    t = r['ticker']
    if t in ADD and ADD[t][:30] not in (r.get('eff_short') or ''):
        r['eff_short'] = ((r.get('eff_short') or '') + ' ' + ADD[t]).strip()
    if t == 'KYTX' and 'PoS 0.88 -> 0.80' not in (r.get('val_note') or ''):
        r['pos'] = 0.80; r['probadj_sales'] = r['peak_sales'] * 0.80
        r['val_note'] = ((r.get('val_note') or '') + ' Dec 14 2026: PoS 0.88 -> 0.80 on read-through from the fatal ICANS case that paused Cabaletta\'s autologous CD19 CAR-T trials; the FDA will look harder at neurotoxicity in a non-cancer population.').strip()
        r['inputs_reviewed'] = '2026-12-14'
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('read-through applied')
# Deciding endpoints for names entering the book or the top 15 on Dec 14 2026 (runbook: write `endpoint` on entry).
D = json.load(open(path))
EP = {'ALMS': 'FDA acceptance (~Feb 2027) and approval (~4Q27) of the envudeucitinib psoriasis NDA on two Ph3s that beat apremilast; then share against deucravacitinib and the oral IL-23R peptide icotrokinra',
      'TARA': 'ADVANCED-2 12-month complete response in BCG-unresponsive CIS holding near 40-50% with clean safety (43% at 12 months, KM 49% on Nov 30 2026), enough for a single-arm BLA in mid-2028'}
for r in D:
    if r['ticker'] in EP and not r.get('endpoint'): r['endpoint'] = EP[r['ticker']]
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('endpoints written')
