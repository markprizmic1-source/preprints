#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE record 5538.

usage:  python3 check.py        (run in this folder)
"""
import io, re, contextlib
from collections import Counter
from decode import load_key, decode

key = load_key('key.tsv')
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    tot, types, unknown, doubt, slip = decode(key, 'R5538_transcription.tsv')
rows = [l for l in buf.getvalue().splitlines() if l.strip()]

def kind(v):
    if v == '-': return 'null'
    if v == '?': return 'not read'
    if v.startswith('['): return 'word or name sign'
    if len(v) == 1: return 'letter'
    if len(v) == 2 and v[0] == v[1]: return 'double letter'
    return 'syllable'

occ = Counter()
for s, n in types.items():
    occ[kind(key[s])] += n
print('lines of the letter:', len(rows))
print('cipher signs:', tot['signs'])
for k in ('letter', 'double letter', 'word or name sign', 'null', 'not read'):
    print('  %-18s %4d' % (k, occ[k]))
print('passages in clear:', tot['clear passages'])
print('sign types:', len(types), ' unknown:', len(unknown))
print('doubtful forms:', len(doubt), doubt)
print('slips:', len(slip), slip)
print('key table entries:', len(key), dict(Counter(kind(v) for v in key.values())))
print('nulls by form:', {s: n for s, n in types.items() if key[s] == '-'})
only_clear = [r.split('\t')[0] for r in rows if not re.sub(r'«[^»]*»|[\s\[=]', '', r.split('\t', 1)[1])]
print('lines wholly in clear:', ', '.join(only_clear) or 'none')
