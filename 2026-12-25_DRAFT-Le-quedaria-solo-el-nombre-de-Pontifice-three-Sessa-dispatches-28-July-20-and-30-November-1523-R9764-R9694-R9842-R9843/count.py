#!/usr/bin/env python3
"""Recount the word shares of the three Sessa letters of 1523 (R9764 = R9694, R9843, R9842).
Input: readings.tsv (record, row, reading). [x] = unread word; word? = tentative; plain = read."""
import sys, collections
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1] if len(sys.argv) > 1 else 'readings.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]
tot = collections.OrderedDict()
for rec, row, text in rows:
    t = tot.setdefault(rec, dict(rows=0, words=0, firm=0, tent=0, unread=0, full=0))
    t['rows'] += 1
    ws = text.split()
    u = sum(1 for w in ws if w.startswith('['))
    q = sum(1 for w in ws if w.endswith('?'))
    t['words'] += len(ws); t['unread'] += u; t['tent'] += q; t['firm'] += len(ws) - u - q
    t['full'] += (u == 0 and q == 0)
print('record  runs  words  firm  tentative  unread  firm%  firm+tent%  runs_fully_firm')
for rec, t in tot.items():
    print(f"{rec}  {t['rows']:4d}  {t['words']:5d}  {t['firm']:4d}  {t['tent']:9d}  {t['unread']:6d}  {100*t['firm']/t['words']:5.1f}  {100*(t['firm']+t['tent'])/t['words']:9.1f}  {t['full']}/{t['rows']}")
