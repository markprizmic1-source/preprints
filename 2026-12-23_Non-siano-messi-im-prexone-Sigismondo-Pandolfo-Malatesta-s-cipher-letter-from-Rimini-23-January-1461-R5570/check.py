#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE R5570 from transcription.tsv and table.tsv.
usage: python3 check.py   (run in this folder)"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode import load
allrows = load('transcription.tsv'); tab = load('table.tsv')
rows = [r for r in allrows if r['source'] != 'F']   # F: the figures 1461, written in clear inside line 28
N = len(rows); src = collections.Counter(r['source'] for r in rows)
letter = [r for r in rows if r['line'].startswith('L')]; slip = [r for r in rows if r['line'].startswith('S')]
print('cipher signs: %d (letter, lines 2-29: %d in %d lines; slip: %d in %d lines)' % (N, len(letter), len({r['line'] for r in letter}), len(slip), len({r['line'] for r in slip})))
names = {'K': 'letters, doubles and con by the sheet value', 'W': 'the t sign standing alone for et', 'C': 'word signs of the sheet',
         'S': 'value set by sense against the sheet value', 'N': 'nulls', 'U': 'not read'}
for k in 'KWCSNU': print('  %-48s %4d  (%.1f%%)' % (names[k], src[k], 100.0 * src[k] / N))
text = N - src['N']; read = text - src['U']
print('signs that carry text: %d; read: %d (%.1f%%); not read: %d' % (text, read, 100.0 * read / text, src['U']))
d = sum(r['doubtful'] == '1' and r['source'] not in 'NU' for r in rows)
dn = sum(r['doubtful'] == '1' and r['source'] == 'N' for r in rows)
print('doubtful readings among the signs read: %d; read without a doubt mark: %d (%.1f%% of the signs that carry text)' % (d, read - d, 100.0 * (read - d) / text))
print('doubtful nulls: %d' % dn)
cls = collections.Counter(r['class'] for r in tab)
print('labels: %d (%s)' % (len(tab), ', '.join('%s %d' % kv for kv in sorted(cls.items()))))
uses = collections.Counter(r['label'] for r in allrows)
bad = [r['label'] for r in tab if int(r['uses']) != uses[r['label']]]
print('table uses agree with the transcription: %s' % ('yes' if not bad and len(tab) == len(uses) else bad))
ws = collections.Counter(r['value'] for r in rows if r['source'] == 'C')
print('word signs: ' + ', '.join('%s %d' % kv for kv in sorted(ws.items())))
hom = collections.defaultdict(set)
for r in tab:
    if r['class'] == 'letter': hom[r['value']].add(r['label'])
print('letters with signs: %d; signs per letter: %s' % (len(hom), ', '.join('%s %d' % (k, len(v)) for k, v in sorted(hom.items()))))
nl = collections.Counter(r['label'] for r in rows if r['source'] == 'N')
print('the t sign (trident): as t %d, alone for et %d' % (sum(r['label']=='psi' and r['source']=='K' for r in rows), src['W']))
print('nulls by sign: ' + ', '.join('%s %d' % kv for kv in nl.most_common()))
print('doubtful places: ' + ', '.join('%s.%s %s' % (r['line'], r['pos'], r['label']) for r in rows if r['doubtful'] == '1'))
print('not read: ' + ', '.join('%s.%s %s' % (r['line'], r['pos'], r['label']) for r in rows if r['source'] == 'U'))
