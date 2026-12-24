#!/usr/bin/env python3
"""Recounts every number in the paper from readings.txt (Python 3, no packages)."""
import re
SMALL = set('le la les de de_la à_la des du et en à un une'.split())
def level(t): return 'U' if t[0]=='#' else 'L' if t[-1]=='*' else 'C' if t[-1]=='?' else 'S'
cards, cur = {}, None
for l in open('readings.txt', encoding='utf-8'):
    l = l.strip()
    if l.startswith('['): cur = l[1:-1]; cards[cur] = []
    elif l and not l.startswith('# ') and cur: cards[cur] += l.split(': ',1)[1].split()
tot = dict(S=0,C=0,U=0,L=0); W=[0,0]
def show(n,c,w):
    N = c['S']+c['C']+c['U']; r = c['S']+c['C']
    print(f"{n}: {N} shorthand units; firm {c['S']} ({100*c['S']/N:.1f}%), context {c['C']}, not read {c['U']}; "
          f"read {r} ({100*r/N:.1f}%); longhand {c['L']}; content words read {w[0]} of {w[1]} ({100*w[0]/w[1]:.1f}%)")
for n,ts in cards.items():
    c = dict(S=0,C=0,U=0,L=0); w=[0,0]
    for t in ts:
        k = level(t); c[k]+=1
        if k!='L' and t.rstrip('?').lower() not in SMALL: w[1]+=1; w[0]+= k!='U'
    show(n,c,w)
    for k in c: tot[k]+=c[k]
    W=[W[0]+w[0],W[1]+w[1]]
show('All five',tot,W)
