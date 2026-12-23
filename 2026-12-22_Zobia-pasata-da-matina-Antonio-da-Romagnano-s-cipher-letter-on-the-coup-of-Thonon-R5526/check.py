#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE record 5526.

usage:  python3 check.py        (run in this folder)
"""
import collections, io, contextlib
from decode import load_key, decode

key = load_key('key.tsv')
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    tot, use, unk, marks = decode(key, 'R5526_transcription.tsv')
lines = [l for l in buf.getvalue().splitlines() if l.strip()]

def kind(v):
    if v == '[NULL]': return 'null'
    if v.startswith('['): return 'name sign'
    if len(v) == 1: return 'letter'
    if v in ('bb','cc','dd','ff','ll','mm','nn','pp','rr','ss','tt'): return 'double letter'
    if len(v) == 2: return 'syllable'
    return 'word sign'

occ = collections.Counter()
for s, n in use.items():
    occ[kind(key[s])] += n

print('lines of the letter (with the subscription):', len(lines))
print('cipher signs:', tot['signs'], ' in', tot['groups'], 'groups (writer\'s words)')
for k in ('letter', 'syllable', 'double letter', 'word sign', 'name sign', 'null'):
    print('  %-14s %4d' % (k, occ[k]))
print('  sum           ', sum(occ.values()))
print('passages in clear:', tot['clear'])
print('doubtful forms (?):', tot['doubtful'], ' slips (!):', tot['slip'], ' signs without a value:', tot['unknown'])
print('sign types used:', len(use))

kk = collections.Counter(kind(v) for v in key.values())
print('key entries:', len(key), dict(kk))
print('letters with signs in the key:', ''.join(sorted({v for v in key.values() if len(v) == 1})))
print('key signs used in the letter:', sum(1 for s in key if s in use), 'of', len(key))
print('  by kind:', dict(collections.Counter(kind(key[s]) for s in key if s in use)))

print('marked signs:')
for n, m, s, v in marks:
    print('  line %s %s %s = %s' % (n, m, s, v))

# weekday, Julian calendar
def jdn_julian(y, m, d):
    a = (14 - m) // 12; y2 = y + 4800 - a; m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
w = jdn_julian(1462, 7, 12) % 7
print('12 July 1462 (Julian) was a', days[w])
back = (w - 3) % 7 or 7
print('the Thursday before it: %d July 1462' % (12 - back))
