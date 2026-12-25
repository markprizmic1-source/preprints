#!/usr/bin/env python3
"""Recount every number quoted for R9521, f. 92v. Run: python3 check.py"""
import re, collections, os
here = os.path.dirname(os.path.abspath(__file__))
vals = {}
for l in open(os.path.join(here, 'values.tsv'), encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.rstrip('\n').split('\t'); vals[p[0]] = (p[1], p[2])
lines = [l for l in open(os.path.join(here, 'f92v_cipher.txt'), encoding='utf8') if l.strip() and not l.startswith('#')]
c = collections.Counter(); src = collections.Counter(); openg = []; unsure = []; ctx = []
for l in lines:
    body = re.sub(r'\{[^}]*\}', lambda m: ' ' + ' '.join('CLEAR' for _ in m.group(0)[1:-1].split()) + ' ', l.split(' ', 1)[1])
    for t in body.split():
        if t == '~': c['nulls'] += 1; continue
        if t == 'CLEAR': c['clear words'] += 1; continue
        q = t.startswith('?'); t = t.lstrip('?')
        sign = len(t) == 1 and t.isupper()
        c['tokens'] += 1; c['single signs' if sign else 'code groups'] += 1
        if sign:
            if q: c['signs unsure'] += 1; unsure.append(t)
            else: c['signs read'] += 1
            continue
        v, s = vals.get(t, ('', 'open'))
        if s == 'open': c['groups open'] += 1; openg.append(t)
        elif s == 'C': c['groups context only'] += 1; ctx.append(t)
        elif q: c['groups unsure'] += 1; unsure.append(t)
        else: c['groups read'] += 1; src[s] += 1
read = c['groups read'] + c['signs read']
print('cipher lines:', sum(1 for l in lines if re.search(r'(^| )[a-zA-Z?]', re.sub(r'\{[^}]*\}', '', l.split(' ', 1)[1]))))
for k in ['tokens', 'code groups', 'single signs', 'nulls', 'clear words', 'groups read', 'signs read', 'groups unsure', 'signs unsure', 'groups context only', 'groups open']:
    print(f'{k}: {c[k]}')
print('groups read by source:', dict(src))
print(f'read: {read} of {c["tokens"]} = {100*read/c["tokens"]:.1f}%')
print(f'not counted as read: {c["tokens"]-read} = {c["groups unsure"]+c["signs unsure"]} unsure + {c["groups context only"]} context only + {c["groups open"]} open')
print('open:', openg, '| context only:', ctx, '| unsure:', unsure)
print('different code groups:', len({t.lstrip("?") for l in lines for t in re.sub(r"\{[^}]*\}", "", l.split(" ",1)[1]).split() if t != "~" and not (len(t.lstrip("?"))==1 and t.lstrip("?").isupper())}))

# --- f. 92r: code groups valued from the alignment with the chancery text ---
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(here, 'f92r_alignment.tsv'), encoding='utf8') if not l.startswith('#') and l.strip()]
a = collections.Counter(r[5] for r in rows)
print(f'f. 92r groups valued from the alignment: {len(rows)}; agree with a published table: {a["yes"]}; in neither table: {a["new"]} {[r[0] for r in rows if r[5]=="new"]}; differ: {a["differs"]} {[r[0] for r in rows if r[5]=="differs"]}')
al = [l for l in open(os.path.join(here, 'alphabet.tsv'), encoding='utf8') if not l.startswith('#') and l.strip()]
print('single-sign labels:', len(al))
