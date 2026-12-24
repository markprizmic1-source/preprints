#!/usr/bin/env python3
"""Recount every number given in the paper on DECODE R5527 from transcription.tsv and spans.tsv.
usage: python3 check.py   (run in this folder)
A sign is one token of transcription.tsv. The strokes | and / and the bracketed note on a faint clear word are not signs."""
import csv, collections, os
here = os.path.dirname(os.path.abspath(__file__))
def load(n): return list(csv.DictReader(open(os.path.join(here, n), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
SKIP = {'|', '/', '[faintclear]'}
def signs(s): return [t for t in s.split() if t not in SKIP]
lines = {r['line']: r['tokens'] for r in load('transcription.tsv')}
spans = load('spans.tsv')
tot = {k: len(signs(v)) for k, v in lines.items()}
N = sum(tot.values()); print('lines: %d; signs: %d' % (len(lines), N))
by = collections.Counter(); per = collections.defaultdict(collections.Counter); bad = []
for r in spans:
    if (' ' + lines[r['line']] + ' ').count(' ' + r['tokens'] + ' ') != 1: bad.append((r['line'], r['tokens']))
    n = len(signs(r['tokens'])); by[r['status']] += n; per[r['line']][r['status']] += n
print('every listed run found exactly once in its line: %s' % ('yes' if not bad else bad))
filler = by['filler']; body = N - filler; unread = by['unread']; doubt = by['doubtful']; read = body - unread
print('line 22 (filler): %d signs; lines 1-21: %d signs' % (filler, body))
print('in runs not read: %d (%.1f%%); in runs that give words: %d (%.1f%%)' % (unread, 100.0*unread/body, read, 100.0*read/body))
print('of those, in runs read with a doubt mark: %d; read without one: %d (%.1f%% of lines 1-21)' % (doubt, read - doubt, 100.0*(read-doubt)/body))
print('unread runs: %d in %d lines' % (sum(r['status']=='unread' for r in spans), len({r['line'] for r in spans if r['status']=='unread'})))
full = [k for k in lines if k != 'L22' and per[k]['unread'] == 0]
print('lines with no unread run: %d of 21 (%s)' % (len(full), ', '.join(full)))
print('unread signs by line: ' + ', '.join('%s %d/%d' % (k, per[k]['unread'], tot[k]) for k in lines if per[k]['unread']))
w = collections.Counter(t for v in lines.values() for t in signs(v))
names = [('ET','si/se'),('NOI','non'),('SV','la S. V.'),('PHIO','ambasatori'),('ARMATA','armata'),('LL','denari'),('QUE','que'),('COMO','como'),('ZHONG','per'),('q3','che'),('po','pace'),('co','con, in clear'),('TT.','con, the cipher sign')]
print('word signs: ' + ', '.join('%s %d' % (n, w[t]) for t, n in names))
print('distinct sign labels: %d' % len(w))
