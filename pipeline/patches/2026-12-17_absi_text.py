"""ABSI: text fields still said 'no efficacy data' after the Dec 15 2026 interim (see 2026-12-16_absi_interim.py):
300 mg ABS-201 +30.6 hairs/cm2 placebo-adjusted TAHC at 26 weeks; higher doses only 'trend'; blinded safety, no
treatment-related SAEs. Source: Absci 8-K Ex.99.1, Dec 15 2026. Odds and call unchanged by this patch (text only)."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
for r in D:
    if r['ticker'] != 'ABSI': continue
    r.update({
        'benchmark': 'AGA bar: ≥20% hair-count gain vs placebo/generics (Ph3-justifying); interim: +30.6 hairs/cm² vs placebo at 300 mg (26 wk); higher doses only trend.',
        'bench_short': 'AGA bar: ≥20% hair-count gain vs pbo; interim +30.6 hairs/cm² at 300 mg, higher doses trend only.',
        'threat': 'AGA incumbents (finasteride, dutasteride, minoxidil) + VDPHL01 (MANE, Ph3, +36.4 hairs/cm² at month 6) — ABS-201 has one low-dose interim.',
        'val_risk': '$1.8B prices ~63% odds on one low-dose interim; full 26-week data 2Q27.',
        'value_driver': 'ABS-201 interim (+30.6 hairs/cm², 300 mg) plus the AI-antibody platform; full data 2Q27 decides it.',
        'diff_detail': 'Low-moderate — anti-PRLR antibody, a novel MoA in AGA; Dec 2026 interim showed +30.6 hairs/cm² at 300 mg with no dose response yet; quarterly dosing vs daily orals.',
    })
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('patched ABSI text')
