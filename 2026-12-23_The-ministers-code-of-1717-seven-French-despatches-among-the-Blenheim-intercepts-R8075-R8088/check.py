#!/usr/bin/env python3
"""Recount every number given in the paper on the ministers' code of 1717.

usage:  python3 check.py        (run in this folder)
"""
import collections
from decode import load_table, load_runs

t = load_table('table.tsv')
runs = load_runs('transcription.tsv')

print('table entries:', len(t))
src = collections.Counter(s for v, s in t.values())
print('  by source:', dict(sorted(src.items())))
print('  nulls:', sorted(n for n, (v, s) in t.items() if v == 'NULL'))
print('  not read:', sorted(n for n, (v, s) in t.items() if v == '?'))
print('  doubtful (value ends in ?):', sorted(n for n, (v, s) in t.items() if v.endswith('?') and v != '?'))

order = []
per = collections.OrderedDict()
for (rec, run), lines in runs.items():
    if rec not in per:
        per[rec] = collections.Counter()
    c = per[rec]
    c['runs'] += 1
    c['lines'] += len(lines)
    for ln in lines:
        for n in ln:
            c['groups'] += 1
            if n not in t:
                c['not in table'] += 1
            elif t[n][0] == '?':
                c['not read'] += 1
            elif t[n][0] == 'NULL':
                c['null'] += 1
            else:
                c['read'] += 1
                c['read from ' + ('context' if t[n][1] == 'C' else 'gloss or key')] += 1

tot = collections.Counter()
print()
print('%-6s %5s %6s %7s %6s %5s %8s %11s %13s' % ('record', 'runs', 'groups', 'read', 'nulls', 'not', 'not in', 'read from', 'read from'))
print('%-6s %5s %6s %7s %6s %5s %8s %11s %13s' % ('', '', '', '', '', 'read', 'table', 'context', 'gloss or key'))
for rec, c in per.items():
    print('%-6s %5d %6d %7d %6d %5d %8d %11d %13d' % (rec, c['runs'], c['groups'], c['read'], c['null'], c['not read'],
          c['not in table'], c['read from context'], c['read from gloss or key']))
    tot.update(c)
print('%-6s %5d %6d %7d %6d %5d %8d %11d %13d' % ('all', tot['runs'], tot['groups'], tot['read'], tot['null'], tot['not read'],
      tot['not in table'], tot['read from context'], tot['read from gloss or key']))
unread = tot['not read'] + tot['not in table']
print('groups without a value: %d of %d (%.1f%%)' % (unread, tot['groups'], 100.0 * unread / tot['groups']))
used = {n for lines in runs.values() for ln in lines for n in ln}
print('distinct numbers used:', len(used), ' of them in the table:', len(used & set(t)),
      ' table values used:', len({n for n in used if n in t and t[n][0] not in ('?', 'NULL')}))
print('distinct numbers not in the table:', sorted(used - set(t)))
print('table entries not used in these seven letters:', len(set(t) - used))
