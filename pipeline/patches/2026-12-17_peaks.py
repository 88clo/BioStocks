"""Peak-sales build clean-up (Dec 17 2026). Log with every change and its source: data/peak-review-2026-12-17.json.

peak_sales is the judged input the model uses (peak review Nov 26 2026 and later patches); the supporting build
(treated / peak_pts x net_price, peak_basis text) had gone stale on 145 names: treated x net_price was more than 25% off
peak_sales. Rule:
  - default: keep peak_sales, set treated = peak_pts = peak_sales / net_price (2 significant figures) and rewrite
    peak_basis to one line "~N patients x $P net = $X peak", plus the judged reason where we wrote one (val_note 'Peak ...').
  - price fixes where net_price was implausible (sourced): PHAR (Joenja US list $548K a year; blended net ~$450K).
  - flagged, not changed (peak needs a human look; listed in the log): implied patients above the stored prevalence or
    near-total penetration (INBX, SMMT, VSTM, ELVN, ALEC).
No peak_sales value is changed, so no call changes. Idempotent: a name already consistent (within 25%) is left alone.
Run: python3 pipeline/patches/2026-12-17_peaks.py [data/data.json]"""
import json, sys, re, math, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
path = sys.argv[1] if len(sys.argv) > 1 else str(root / 'data/data.json')
D = json.load(open(path))
PRICE_FIX = {'PHAR': (450000, 'Joenja US list price $548K a year (BioWorld, Mar 2023: "Pharming sets $548K annual price for newly approved Joenja"); blended US/ex-US net ~$450K',
                      'https://www.bioworld.com/articles/695463-pharming-sets-548k-annual-price-for-newly-approved-joenja')}
FLAG = {'INBX': 'Implied ~1,300-2,700 patients vs ~900 prevalent conventional chondrosarcoma in our data; $400M peak needs ex-US and long duration on therapy. Peak left as judged; review.',
        'SMMT': 'Implied ~26K patients vs 21K EGFR post-TKI prevalence: the $4.2B peak includes indications beyond the stored prevalence. Review prevalence field.',
        'VSTM': 'Implied ~11K patients vs 3,000 stored prevalence: peak covers KRAS G12D pancreatic + NSCLC + CRC, prevalence field covers one. Review prevalence field.',
        'ELVN': 'Implied ~23K patients vs 25K 2L+ CML prevalence: near-total penetration unless 1L is included. Peak looks aggressive; review.',
        'ALEC': 'Stored prevalence 10,000 is not Alzheimer\'s/Parkinson\'s scale (millions); implied 20K patients. Review prevalence field.'}
def sig2(x):
    if x <= 0: return x
    d = 10 ** (int(math.floor(math.log10(x))) - 1)
    return int(round(x / d) * d)
def money(v):
    return f"${v/1e9:.1f}B".replace('.0B', 'B') if v >= 1e9 else f"${round(v/1e6):.0f}M" if v >= 1e6 else f"${round(v/1e3):.0f}K" if v >= 1e3 else f"${v:,.0f}"
def pts(n):
    return f"{n/1e6:.1f}M".replace('.0M', 'M') if n >= 1e6 else f"{n/1e3:.0f}K" if n >= 1e4 else f"{n/1e3:.1f}K".replace('.0K', 'K') if n >= 1e3 else f"{n:,}"
log = {'date': '2026-12-17', 'rule': __doc__.split('\n\n')[1], 'default': [], 'price': [], 'flag': [], 'peak_changes': []}
for r in D:
    t = r.get('ticker')
    if r.get('ta') == 'Acquired / Inactive': continue
    tr, np_, pk = r.get('treated'), r.get('net_price'), r.get('peak_sales')
    if not all(isinstance(x, (int, float)) and x > 0 for x in (tr, np_, pk)): continue
    if t in PRICE_FIX and np_ != PRICE_FIX[t][0]:
        old = np_; np_ = PRICE_FIX[t][0]; r['net_price'] = np_
        log['price'].append({'t': t, 'old': old, 'new': np_, 'why': PRICE_FIX[t][1], 'src': PRICE_FIX[t][2]})
    if abs(tr * np_ / pk - 1) <= 0.25: continue
    n = sig2(pk / np_)
    old = {'treated': tr, 'peak_pts': r.get('peak_pts'), 'peak_basis': r.get('peak_basis')}
    r['treated'] = n; r['peak_pts'] = n
    vn = str(r.get('val_note') or '')
    why = ''
    m = re.match(r'\s*Peak \$[\d.]+[BM]:\s*(.+)', vn)
    if m: why = re.split(r'(?<=[.;])\s', m.group(1))[0].rstrip('.;')
    r['peak_basis'] = f"~{pts(n)} patients x {money(np_)} net = {money(pk)} peak (judged peak; patients implied)" + (f"; {why}" if why else '')
    log['default'].append({'t': t, 'old_treated': tr, 'new_treated': n, 'net_price': np_, 'peak_sales': pk, 'old_ratio': round(tr * r['net_price'] / pk, 2) if False else round(old['treated'] * np_ / pk, 2), 'old_peak_basis': old['peak_basis']})
    if t in FLAG: log['flag'].append({'t': t, 'note': FLAG[t], 'implied_patients': n, 'prevalence': r.get('prevalence')})
for t, note in FLAG.items():
    if not any(f['t'] == t for f in log['flag']):
        r = next((x for x in D if x.get('ticker') == t), None)
        if r: log['flag'].append({'t': t, 'note': note, 'implied_patients': r.get('treated'), 'prevalence': r.get('prevalence')})
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
lp = root / 'data/peak-review-2026-12-17.json'
if log['default'] or log['price'] or not lp.exists():
    json.dump(log, open(lp, 'w'), ensure_ascii=False, indent=1)
print(f"peaks: {len(log['default'])} builds made consistent, {len(log['price'])} price fixes, {len(log['flag'])} flagged, 0 peak_sales changes")
