#!/usr/bin/env python3
"""Compare my token files with the public project's transcription of the same letter, after the figure rule.
Prints the differences with both decodings. Usage: python3 -I diff_public.py R996"""
import json, re, os, sys, difflib
here = os.path.dirname(os.path.abspath(__file__)); base = os.path.dirname(here)
key = json.load(open(os.path.join(base, 'prior-art-cyphersolver', 'key.json'), encoding='utf-8'))
for line in open(os.path.join(base, 'key_added_here.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t'); key[p[0]] = p[1]
for k in ['86', '98']: key.pop(k, None)
def norm(t):
    t = t.rstrip('?')
    if t in ('r', 'v'): t = '3+'
    if t in ('§',): t = 'ô'
    if t.endswith('*'): t = t[:-1]
    if re.fullmatch(r'\d\d', t) and 85 <= int(t) <= 99:
        n = int(t); t = str(40 + n % 10) if n >= 90 else str(n - 40)
    return t
def toks(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('C:'): out += [t for t in line[2:].split() if t != '/']
    return out
def val(t):
    t0 = norm(t); return key.get(t0, key.get(t0 + '*', '[' + t0 + ']')) or '_'
rec = sys.argv[1]
A = toks(os.path.join(base, 'tokens', rec + '.txt')); B = toks(os.path.join(base, 'prior-art-cyphersolver', 'tx', rec + '.txt'))
a = [norm(t) for t in A]; b = [norm(t) for t in B]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
nd = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    nd += max(i2 - i1, j2 - j1)
    ctx = ' '.join(val(t) for t in A[max(0, i1 - 4):i1])
    print(f'{tag:7} mine {" ".join(A[i1:i2]) or "-":22} = {" ".join(val(t) for t in A[i1:i2]):18} | public {" ".join(B[j1:j2]) or "-":22} = {" ".join(val(t) for t in B[j1:j2]):18} | after: ...{ctx}')
print(rec, 'my groups', len(A), 'public groups', len(B), 'differing groups', nd)

