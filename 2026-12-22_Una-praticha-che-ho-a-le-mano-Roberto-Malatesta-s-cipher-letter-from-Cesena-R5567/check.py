#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE record 5567.

usage:  python3 check.py        (run in this folder)
"""
import io, contextlib
from collections import Counter
from decode import load_key, decode, kind

key = load_key('key.tsv')
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    tot, types, unknown, doubt, slip = decode(key, 'R5567_transcription.tsv')
rows = [l for l in buf.getvalue().splitlines() if l.strip()]

print('lines of the letter:', len(rows))
print('cipher signs:', tot['signs'])
for k in ('letter', 'syllable', 'word sign', 'null'):
    print('  %-10s %4d' % (k, tot[k]))
print('passages in clear:', tot['clear passages'])
print('sign types:', len(types), ' unknown:', len(unknown))
print('doubtful forms:', len(doubt), doubt)
print('slips:', len(slip), slip)
import re as _re
only_clear = [r.split('\t')[0] for r in rows if not _re.sub(r'«[^»]*»|[\s\[]', '', r.split('\t', 1)[1])]
print('lines wholly in clear:', ', '.join(only_clear))
print('key table entries:', len(key), dict(Counter(kind(v) for v in key.values())))
print('key entries not used in the letter:', sorted(s for s in key if s not in types))
print('the c-sign numbers of the sheet:', [s for s, v in key.items() if v == 'c'],
      ' d:', [s for s, v in key.items() if v == 'd'])
print('uses of 5 and 6 (d) for c, marked as slips:', [x for x in slip if x[1] in ('5', '6')])
