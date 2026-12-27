#!/usr/bin/env python3
"""Recounts every number in the paper from transcription.tsv and key.tsv."""
import csv, random
key = {r['written']: r['stands_for'] for r in csv.DictReader(open('key.tsv', encoding='utf8'), delimiter='\t')}
rows = list(csv.DictReader(open('transcription.tsv', encoding='utf8'), delimiter='\t'))
def decode(s):
    out, i, pairs = '', 0, []
    while i < len(s):
        if s[i:i+2] in key:
            out += key[s[i:i+2]]; pairs.append(s[i:i+2]); i += 2
        else:
            out += s[i]; i += 1
    return out, pairs
cip = [r for r in rows if r['kind'] == 'cipher']
allp = []
for r in cip:
    d, p = decode(r['written']); allp += p
    print(r['written'], '->', d, 'pairs', p, 'agrees' if d == r['reading'] else 'DISAGREES')
n = sum(len(r['written']) for r in cip)
print('cipher words', len(cip), '| clear cipher letters', n, '| pairs', len(allp), '| letters in pairs', 2*len(allp), '| plain letters', n - 2*len(allp))
print('vowel letters in the cipher words', sum(c in 'aeiou' for r in cip for c in r['written']))
print('use of each pair', {k: allp.count(k) for k in key if k in allp})
print('damaged letters read from outline', sum(r['kind'] == 'damaged' for r in rows))
random.seed(1); N = 200000; ge = both = 0
for _ in range(N):
    d = [decode(''.join(random.sample(r['written'], len(r['written'])))) for r in cip]
    ge += sum(len(x[1]) for x in d) >= len(allp)
    both += [x[0] for x in d] == [r['reading'] for r in cip]
print(f'shuffles of the letters inside each word: {N}; with {len(allp)} or more pairs: {ge} ({100*ge/N:.3f}%); giving both readings: {both}')
