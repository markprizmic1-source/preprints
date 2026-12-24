#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE R5536 from transcription.tsv and table.tsv.
usage: python3 check.py   (run in this folder)"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode import load

rows = load('transcription.tsv')
signs = [r for r in rows if r['kind'] == 'sign']
src = collections.Counter(r['source'] for r in signs)
N = len(signs)
print('cipher signs: %d' % N)
names = {'T': 'letters by the table value', 'P': 'letters or groups by a value set at that place', 'G': 'second sign of a two-sign group (a c = ch)',
         'W': 'word signs', 'N': 'nulls', 'F': 'padding (runs of vowel signs)', 'U': 'not read'}
for k in 'TPGWNFU':
    print('  %-52s %4d  (%.1f%%)' % (names[k], src[k], 100.0 * src[k] / N))
read = src['T'] + src['P'] + src['G'] + src['W']
print('signs that carry text: %d; read: %d; not read: %d' % (read + src['U'], read, src['U']))
print('read, of the signs that carry text: %.1f%%' % (100.0 * read / (read + src['U'])))
print('read or explained (text, nulls, padding), of all signs: %d (%.1f%%)' % (N - src['U'], 100.0 * (N - src['U']) / N))
d = sum(r['doubtful'] == '1' for r in signs)
print('doubtful readings among the signs read: %d; read without a doubt mark: %d (%.1f%% of the signs that carry text)' % (d, read - d, 100.0 * (read - d) / (read + src['U'])))
print('lines with cipher: %d' % len({r['line'] for r in signs}))
print('signs in lines seen twice: %d (%.1f%%)' % (sum(r['seen_twice'] == '1' for r in signs), 100.0 * sum(r['seen_twice'] == '1' for r in signs) / N))
print('strokes between groups: %d' % sum(r['kind'] == 'stroke' for r in rows))
tab = load('table.tsv')
cls = collections.Counter(r['class'] for r in tab)
print('labels: %d (letter %d, null %d, word %d, none %d)' % (len(tab), cls['letter'], cls['null'], cls['word'], cls['none']))
uses = collections.Counter(r['label'] for r in signs)
bad = [r['label'] for r in tab if int(r['uses']) != uses[r['label']]]
print('table uses agree with the transcription: %s' % ('yes' if not bad and len(tab) == len(uses) else bad))
ws = collections.Counter(r['value'] for r in signs if r['source'] == 'W')
print('word signs: ' + ', '.join('%s %d' % kv for kv in sorted(ws.items())))
px = collections.Counter(r['value'] for r in signs if r['label'] == 'x-')
print('the label x-: ' + ', '.join('%s %d' % kv for kv in sorted(px.items())))
hom = collections.defaultdict(set)
for r in tab:
    if r['class'] == 'letter':
        hom[r['table_value']].add(r['label'])
print('labels per letter: ' + ', '.join('%s %d' % (k, len(v)) for k, v in sorted(hom.items())))
