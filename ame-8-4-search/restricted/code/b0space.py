import sys, pickle, itertools, numpy as np
from phasesat2 import support_from_cols, blocks
lines=[]; seen=set()
for a in range(1,64):
    for b in range(a+1,64):
        L=tuple(sorted((a,b,a^b)))
        if L not in seen: seen.add(L); lines.append(L)
codes=pickle.load(open('codes835.pkl','rb'))
def gf2_rank_rows(rows):  # rows as python ints
    basis=[]
    for r in rows:
        for b in basis: r=min(r,r^b)
        if r: basis.append(r)
    return basis
def analyze(i):
    cols=[(lines[li][0],lines[li][1]) for li in codes[i]]; C=support_from_cols(cols,8); pos={x:j for j,x in enumerate(C)}
    bl,_=blocks(C,8); eqs=[]
    for B in bl:
        rs=[sum(1<<pos[x] for x in row) for row in B]
        cs=[sum(1<<pos[B[r][c]] for r in range(4)) for c in range(4)]
        for t in (1,2,3): eqs.append(rs[0]^rs[t]); eqs.append(cs[0]^cs[t])
    E=gf2_rank_rows(eqs); dimL=len(C)-len(E)
    # gauge: local indicator functions mod 2 (and constant)
    G=[]
    G.append(sum(1<<j for j in range(len(C))))
    for q in range(8):
        for s in range(4):
            G.append(sum(1<<pos[x] for x in C if (x>>(2*q))&3==s))
    dimG=len(gf2_rank_rows(G))
    return dimL,dimG
for i in [0,1,5,100,777,1578]:
    print('code',i,'dim L (b0 space) / dim gauge:',analyze(i),flush=True)
