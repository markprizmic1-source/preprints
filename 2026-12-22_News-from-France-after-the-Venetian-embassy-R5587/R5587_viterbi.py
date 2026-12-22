#!/usr/bin/env python3
"""Viterbi decode of a sign transcription in which some labels may cover more than one cipher sign.
Each label gets a small set of candidate letters; an Italian 4-gram model picks one per occurrence.
Usage: python3 viterbi.py ct.txt cands.tsv quad.bin"""
import sys, struct, math
A = "abcdefghilmnopqrstuxz"; ix = {c: i for i, c in enumerate(A)}; N = 21
q = struct.unpack('%df' % (N**4), open(sys.argv[3], 'rb').read())
cand = {}
for ln in open(sys.argv[2], encoding='utf-8'):
    if not ln.strip() or ln.startswith('#'): continue
    k, v = ln.rstrip('\n').split('\t')[:2]
    cand[k] = v.split(',')
lines = []
for ln in open(sys.argv[1], encoding='utf-8'):
    if ln.startswith('L') and '\t' in ln:
        lab, rest = ln.split('\t', 1)
        import re as _re
        rest = _re.sub(r'\{[^}]*\}', ' ', rest)
        lines.append((lab, rest.split()))
toks = []  # (line, token)
for lab, ts in lines:
    for t in ts:
        if t.startswith('{') or t.endswith('}') or t in ('/', '.'):
            continue
        toks.append((lab, t))
# Viterbi over states = last 3 letters
from collections import defaultdict
V = {('', '', ''): (0.0, [])}
for lab, t in toks:
    opts = cand.get(t, ['?'])
    NV = {}
    for st, (sc, path) in V.items():
        for o in opts:
            if o == '?' or o == '-':
                ns = st; add = 0.0 if o == '-' else -3.0
            else:
                a, b, c = st
                if a and b and c and all(x in ix for x in (a, b, c)):
                    add = q[((ix[a]*N+ix[b])*N+ix[c])*N+ix[o]]
                else:
                    add = -2.0
                ns = (b, c, o)
            s2 = sc + add
            if ns not in NV or NV[ns][0] < s2:
                NV[ns] = (s2, path + [o])
    V = NV
best = max(V.values(), key=lambda x: x[0])
print('SCORE', round(best[0], 1), 'per-sign', round(best[0]/len(toks), 3))
# print by line
i = 0; out = defaultdict(str)
for (lab, t), o in zip(toks, best[1]):
    out[lab] += (o if o not in ('-',) else '') 
for lab, _ in lines:
    print(lab, out[lab])
