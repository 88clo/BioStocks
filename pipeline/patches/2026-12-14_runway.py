"""Dec 14 2026 runway check (scripts/runway_check.py, Sep 30 10-Qs). Only RARE's burn differs materially from ours:
filed operating cash burn ~$70M/quarter vs ~$43M implied, so runway 9.3 -> 5.7 quarters on our $401M cash (XBRL 'current'
tags miss long-term investments, so our cash is kept). ALMS, LENZ, VIR, DNLI and ACRS differ only in the cash tag; MNKD,
ZURA and OBX burn <= 0 from one-off inflows or profits (left alone, as before). RANI raised on Dec 11 (not yet in cash)."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
for r in D:
    if r['ticker'] == 'RARE': r['runway_q'] = 5.7
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('runway patched')
