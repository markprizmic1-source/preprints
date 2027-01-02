#!/usr/bin/env python3
"""Try all 26^4 = 456,976 settings of the four rows; then the same search on shuffled copies."""
import sys, numpy as np
T = np.full((26,26,26), .05)
for l in open("trigrams.tsv"):
    k, v = l.split(); T[tuple(ord(c)-97 for c in k)] += int(v)
T = np.log(T/T.sum())
n = np.array([int(x) for l in open("telegram.txt") if l[0] != "#" for x in l.split()])
S = np.stack(np.meshgrid(*[np.arange(26)]*4, indexing="ij"), -1).reshape(-1, 4).astype(np.int16)
def search(n):
    r, q = (n-1)//26, (n-1) % 26
    sc = np.zeros(len(S))
    for i in range(len(n)-2):
        a, b, c = ((S[:, r[j]] + q[j]) % 26 for j in (i, i+1, i+2))
        sc += T[a, b, c]
    return sc
name = lambda s: "".join(chr(65+x) for x in s)
sc = search(n); o = np.argsort(-sc)[:30]
for i in o[:5]: print(name(S[i]), round(sc[i], 1))
print("ZWUP", round(sc[((S == [25,22,20,15]).all(1))][0], 1))
o2 = max((sc[i], name(S[i])) for i in np.argsort(-sc)[:3000] if list(S[i][:3]) != [25,22,20]); print("best with another first, second or third row:", o2[1], round(o2[0],1))
rng = np.random.default_rng(1919); N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
x = [search(rng.permutation(n)).max() for _ in range(N)]
print(f"{N} shuffled copies: best {max(x):.1f}, mean {np.mean(x):.1f}, sd {np.std(x):.1f}")
