#!/usr/bin/env python3
"""Recount every number quoted for DECODE 9526, f. 147v l. 5 to f. 148r l. 26. Run: python3 check.py"""
import collections, os
here = os.path.dirname(os.path.abspath(__file__))
vals = {}
for l in open(os.path.join(here, 'values.tsv'), encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.rstrip('\n').split('\t'); vals[p[0]] = (p[1], p[2])
lines = [l.split() for l in open(os.path.join(here, 'cipher_f147v_f148r.txt'), encoding='utf8') if l.strip() and not l.startswith('#')]
c = collections.Counter(); src = collections.Counter(); openg = collections.Counter(); ctx = collections.Counter(); unsure = []
groups = set(); cipher_lines = 0
for l in lines:
    has = False
    for t in l[1:]:
        if t == 'N': c['nulls'] += 1; continue
        if t == '/': c['stop signs'] += 1; continue
        if t.startswith('{'): c['clear words unsure' if '?' in t else 'clear words read'] += 1; continue
        has = True; c['tokens'] += 1
        q = t.endswith('?'); k = t.rstrip('?')
        if k.startswith('='):
            c['single signs'] += 1
            if q: c['signs unsure'] += 1; unsure.append(t)
            else: c['signs read'] += 1
            continue
        c['code groups'] += 1; groups.add(k)
        v, s = vals.get(k, ('', 'open'))
        if s == 'open': c['groups open'] += 1; openg[k] += 1
        elif s == 'C': c['groups context only'] += 1; ctx[k] += 1
        elif q: c['groups unsure'] += 1; unsure.append(t)
        else: c['groups read'] += 1; src[s] += 1
    cipher_lines += has
read = c['groups read'] + c['signs read']
print('transcription lines:', len(lines), '| lines with cipher:', cipher_lines)
for k in ['tokens', 'code groups', 'single signs', 'nulls', 'stop signs', 'clear words read', 'clear words unsure', 'groups read', 'signs read', 'groups unsure', 'signs unsure', 'groups context only', 'groups open']:
    print(f'{k}: {c[k]}')
print('groups read by source:', dict(sorted(src.items())))
print(f'read: {read} of {c["tokens"]} = {100*read/c["tokens"]:.1f}%')
print(f'not counted as read: {c["tokens"]-read} = {c["groups unsure"]+c["signs unsure"]} unsure + {c["groups context only"]} context only + {c["groups open"]} open')
print(f'read or valued from context: {read + c["groups context only"]} of {c["tokens"]} = {100*(read + c["groups context only"])/c["tokens"]:.1f}%')
print('open:', dict(openg), '| different:', len(openg))
print('context only:', dict(ctx), '| different:', len(ctx))
print('unsure groups:', [u for u in unsure if not u.startswith('=')])
print('different code groups:', len(groups))
bysrc = collections.Counter(s for k, (v, s) in vals.items())
print('values used, by source:', dict(sorted(bysrc.items())), '| total', len(vals))
dec = [l for l in open(os.path.join(here, 'f150r_decipherment.txt'), encoding='utf8') if l.strip() and not l.startswith('#')]
print('words in the chancery text as read (without the heading):', len(dec[-1].split()))
