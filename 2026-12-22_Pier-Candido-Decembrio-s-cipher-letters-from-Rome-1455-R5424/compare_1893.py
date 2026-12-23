#!/usr/bin/env python3
"""Align the decode of R5523 with the text printed by F. Gabotto in 1893 (p. 262, n. 103) and count agreements.
usage: python3 compare_1893.py key.tsv R5523_transcription.tsv gabotto1893.txt [-v]"""
import sys, unicodedata
from collections import defaultdict
from decode import load_key, load, decode, base
key = load_key(sys.argv[1]); lines = load(sys.argv[2])
raw = open(sys.argv[3], encoding='utf-8').read()
g = ''.join(c for c in unicodedata.normalize('NFD', raw.lower()) if 'a' <= c <= 'z').replace('j', 'i').replace('v', 'u')
units = []  # (line, letter, sign labels)
for lab, toks in lines:
    for v, idx in decode(toks, key):
        v = v.strip('[]')
        if v in ('', '.'):
            continue
        units.append((lab, v, '+'.join(base(toks[i]) for i in idx), any(toks[i].startswith('[') for i in idx)))
s = [u[1] for u in units]
n, m = len(s), len(g)
D = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1): D[i][0] = i
for j in range(1, m + 1): D[0][j] = j
for i in range(1, n + 1):
    for j in range(1, m + 1):
        D[i][j] = min(D[i-1][j-1] + (s[i-1] != g[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
i, j, al = n, m, []
while i or j:
    if i and j and D[i][j] == D[i-1][j-1] + (s[i-1] != g[j-1]): al.append((i-1, j-1)); i -= 1; j -= 1
    elif i and D[i][j] == D[i-1][j] + 1: al.append((i-1, None)); i -= 1
    else: al.append((None, j-1)); j -= 1
al.reverse()
same = sum(1 for a, b in al if a is not None and b is not None and s[a] == g[b])
diff = [(a, b) for a, b in al if a is not None and b is not None and s[a] != g[b]]
extra = [a for a, b in al if b is None]; missing = [b for a, b in al if a is None]
if __name__ == '__main__':
    print('letters in the decode', n, '| letters printed', m)
    print('same letter', same, '| other letter', len(diff), '| in the cipher only', len(extra), '| in print only', len(missing))
    ok = defaultdict(int); tot = defaultdict(int)
    for a, b in al:
        if a is None: continue
        tot[units[a][2]] += 1
        if b is not None and s[a] == g[b]: ok[units[a][2]] += 1
    if '-v' in sys.argv:
        for lab in sorted(tot, key=lambda x: -tot[x]): print('  %-8s %s  %d of %d' % (lab, key.get(lab, 'u'), ok[lab], tot[lab]))
    # differences in context
    k = 0; ops = []
    while k < len(al):
        a, b = al[k]
        if a is not None and b is not None and s[a] == g[b]: k += 1; continue
        k0 = k
        while k < len(al) and not (al[k][0] is not None and al[k][1] is not None and s[al[k][0]] == g[al[k][1]]): k += 1
        ca = [x for x, _ in al[max(0, k0-8):k+8] if x is not None]; cb = [y for _, y in al[max(0, k0-8):k+8] if y is not None]
        ops.append((''.join(s[x] for x in ca), ''.join(g[y] for y in cb)))
    print('differences (cipher | print):')
    for a, b in ops: print('  %-34s | %s' % (a, b))
