#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE R5554 from transcription.tsv and key.tsv.
usage: python3 check.py"""
import collections
from decode import load, key, dec
rows = load('transcription.tsv'); k = key()
ciph = [r for r in rows if r['kind'] == 'cipher']; clear = [r for r in rows if r['kind'] == 'clear']
toks = [t for r in ciph for t in r['tokens'].split()]
print('lines: %d; paragraphs: %d' % (len({r['line'] for r in rows}), len({r['para'] for r in rows})))
print('cipher words: %d; clear passages: %d' % (len(ciph), len(clear)))
print('cipher signs: %d; not read: %d; read: %d (%.1f%%)' % (len(toks), toks.count('X'), len(toks) - toks.count('X'), 100.0 * (len(toks) - toks.count('X')) / len(toks)))
bad = [r for r in ciph if dec(r['tokens'], k) != r['reading']]
print('cipher words whose reading is exactly what the key gives: %d of %d' % (len(ciph) - len(bad), len(ciph)))
for r in bad: print('   differs: line %s %s -> %s, reading %s' % (r['line'], r['tokens'], dec(r['tokens'], k), r['reading']))
d = [r for r in ciph if r['doubt'] == '1']
print('cipher words marked doubtful: %d; without a doubt mark: %d (%.1f%%)' % (len(d), len(ciph) - len(d), 100.0 * (len(ciph) - len(d)) / len(ciph)))
print('clear passages marked doubtful or partly unread: %d of %d' % (sum(r['doubt'] == '1' for r in clear), len(clear)))
use = collections.Counter(t for t in toks if t != 'X')
kinds = {r['sign']: r['kind'] for r in load('key.tsv')}
print('signs in the key: %d (single %d, two-digit %d); all used: %s; signs used but not in the key: %s' % (len(k), sum(v == 'single' for v in kinds.values()), sum(v == 'pair' for v in kinds.values()), all(s in use for s in k), sorted(set(use) - set(k)) or 'none'))
print('uses: ' + ', '.join('%s=%s %d' % (s, k[s], n) for s, n in use.most_common()))
vals = collections.Counter(k.values()); print('plain letters with more than one sign: %s' % ([v for v, n in vals.items() if n > 1] or 'none'))
