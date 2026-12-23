#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE R3759, from the data files
alone, and check that the read flags follow from the word list.

usage:  python3 check.py        (run in this folder)
"""
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode import load_table, load_transcription, load_words

# the short words that count as read whatever their count (see words.tsv)
SHORT = set('a ab ac ad an at de e ex et in ne ob per pro sub cum quam quod que qui quia nos uos te se si ut non tam hoc '
            'hec est sunt eo ea id is me mi nobis uobis eius ibi ubi sic iam uel nec seu sed aut dum ccc mccc'.split())


def accepted(word, count):
    return (len(word) >= 4 and count >= 3) or word in SHORT or (len(word) == 3 and count >= 50)


table = load_table('table.tsv')
toks = [r for r in load_transcription('transcription.tsv') if r['source'] != 'X']
words = load_words('words.tsv')

# 1. the word list: each word's flag follows the rule
bad_rule = [i for i, (w, c, ok) in words.items() if accepted(w, c) != ok]
# 2. the words are made of the signs' letters, in order
built = collections.OrderedDict()
for r in toks:
    if r['letters']:
        ids = r['wordids'].split('.')
        assert len(ids) == len(r['letters']), (r['line'], r['pos'])
        for ch, w in zip(r['letters'], ids):
            built[int(w)] = built.get(int(w), '') + ch
bad_words = [i for i, w in built.items() if words[i][0] != w]
missing = sorted(set(words) - set(built))
# 3. each sign's read flag follows from its words
bad_read = []
for r in toks:
    v = r['reading']
    if v.startswith('<') or v.startswith('['):
        should = False
    elif not r['letters']:
        should = True
    else:
        should = all(words[int(w)][2] for w in r['wordids'].split('.'))
    if should != (r['read'] == '1'):
        bad_read.append((r['line'], r['pos']))
print('checks: word rule %s, words from letters %s, read flags %s' % (
    'ok' if not bad_rule else bad_rule[:5], 'ok' if not (bad_words or missing) else (bad_words[:5], missing[:5]),
    'ok' if not bad_read else bad_read[:5]))

N = len(toks)
R = sum(r['read'] == '1' for r in toks)
R0 = sum(r['read_before'] == '1' for r in toks)
print()
print('signs in lines 1-42: %d' % N)
print('read: %d (%.1f%%)   not read: %d' % (R, 100.0 * R / N, N - R))
print('read before the last pass: %d (%.1f%%)' % (R0, 100.0 * R0 / N))
print('first counted as read in the last pass: %d   counted before, not now: %d' % (
    sum(r['read'] == '1' and r['read_before'] == '0' for r in toks),
    sum(r['read'] == '0' and r['read_before'] == '1' for r in toks)))

src = collections.Counter(r['source'] for r in toks)
srcr = collections.Counter(r['source'] for r in toks if r['read'] == '1')
names = {'K': "Gabbrielli's key 4", 'K3': "Gabbrielli's key 3", 'L': 'value found in this letter',
         'P': 'reading of one place (before the last pass)', 'M': 'reading of one place (last pass)',
         'C': 'code word', 'U': 'sign with no value'}
print()
print('%-4s %-45s %6s %6s' % ('src', '', 'signs', 'read'))
for k in ['K', 'K3', 'L', 'P', 'M', 'C', 'U']:
    print('%-4s %-45s %6d %6d' % (k, names[k], src[k], srcr[k]))
print('%-4s %-45s %6d %6d' % ('', 'all', N, R))
print("value from Gabbrielli's keys (K, K3): %d signs, %d read" % (src['K'] + src['K3'], srcr['K'] + srcr['K3']))
print('readings of one place (P, M): %d signs, %d read' % (src['P'] + src['M'], srcr['P'] + srcr['M']))

print()
code = collections.Counter(r['sign'] for r in toks if r['source'] == 'C')
print('code words:', dict(code))
print('signs with no value:', sorted((r['sign'], 'L%s' % r['line']) for r in toks if r['source'] == 'U'))
distinct = {r['sign'] for r in toks}
print('distinct sign labels used: %d' % len(distinct))

tsrc = collections.Counter(s for (v, s) in table.values())
print('table entries: %d   by source: %s' % (len(table), dict(sorted(tsrc.items()))))
print('words: %d   accepted: %d' % (len(words), sum(ok for (w, c, ok) in words.values())))

print()
per = collections.OrderedDict()
for r in toks:
    L = int(r['line'])
    a, b, c = per.get(L, (0, 0, 0))
    per[L] = (a + (r['read'] == '1'), b + 1, c + (r['read_before'] == '1'))
print('per line (read / signs, read before the last pass):')
print(' '.join('L%d:%d/%d(%d)' % (L, a, b, c) for L, (a, b, c) in per.items()))
