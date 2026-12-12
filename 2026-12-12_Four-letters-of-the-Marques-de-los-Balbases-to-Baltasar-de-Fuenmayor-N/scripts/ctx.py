#!/usr/bin/env python3
"""Show each occurrence of given tokens in the public transcriptions of all 14 letters (and my token files), with neighbours and values (my key)."""
import json, re, os, sys, glob
here = os.path.dirname(os.path.abspath(__file__)); base = os.path.dirname(here)
pub = json.load(open(os.path.join(base, 'prior-art-cyphersolver', 'key.json'), encoding='utf-8'))
mine = dict(pub)
for line in open(os.path.join(base, 'key_added_here.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t'); mine[p[0]] = p[1]
for k in ['86', '98']: mine.pop(k, None)
def normtok(t):
    t = t.rstrip('?')
    if t in ('r', 'v'): t = '3+'
    if re.fullmatch(r'\d\d', t) and 85 <= int(t) <= 99:
        n = int(t); t = str(40 + n % 10) if n >= 90 else str(n - 40)
    return t
def val(t):
    if t.startswith('#'): return t[1:]
    t0 = normtok(t)
    if t0 in mine: return mine[t0]
    if t0.endswith('.') and t0[:-1] in mine: return mine[t0[:-1]]
    return '[' + t + ']'
want = set(sys.argv[1:])
files = sorted(glob.glob(os.path.join(base, 'prior-art-cyphersolver', 'tx', 'R*.txt'))) + sorted(glob.glob(os.path.join(base, 'tokens', 'R*.txt')))
for f in files:
    C = []
    for line in open(f, encoding='utf-8'):
        if line.startswith('C:'): C += [t for t in line[2:].split() if t != '/']
    tag = ('MINE ' if '/tokens/' in f else 'pub  ') + os.path.basename(f)[:-4]
    for i, t in enumerate(C):
        if t.rstrip('?') in want or normtok(t) in want:
            L = ' '.join(val(x) for x in C[max(0, i - 9):i]); R = ' '.join(val(x) for x in C[i + 1:i + 10])
            print(f'{tag} {t}: {L} <<{val(t)}>> {R}')
            print('        raw:', ' '.join(C[max(0, i - 5):i + 6]))

