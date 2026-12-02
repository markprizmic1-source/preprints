import sys, pickle, math
from fractions import Fraction
from collections import Counter
m=int(sys.argv[1])
src=open('classm.py').read().split('t0=time.time()')[0].replace('m=int(sys.argv[1])',f'm={m}')
exec(src)
from pynauty import autgrp
def graph(config):
    NL=len(lines); base=NP+NL+1; nv=base+len(config); adj={}
    for li,L in enumerate(lines): adj[NP+li]=[p-1 for p in L]
    for k,e in enumerate(config):
        tgt=NP+NL if e==0 else (e-1 if e<=NP else NP+(e-NP-1)); adj[base+k]=[tgt]
    return Graph(nv,directed=False,adjacency_dict=adj,vertex_coloring=[set(range(NP)),set(range(NP,NP+NL)),{NP+NL},set(range(base,nv))])
_,reps=pickle.load(open(f'codes_m{m}.pkl','rb'))
GL=1
for i in range(m): GL*=(2**m-2**i)
mass=Fraction(0)
for c in reps:
    gens,g1,g2,orb,norb=autgrp(graph(c))
    order=round(g1*10**g2)
    mult=1
    for v in Counter(c).values(): mult*=math.factorial(v)
    # zero-vertex is fixed; graph aut = Stab_GL(config) x (marker perms within equal elements)
    assert order%mult==0
    mass+=Fraction(GL, order//mult)
print(f'm={m} mass {mass}')
with open(f'm{m}elems.txt','w') as f:
    f.write(f'{len(elems)} {len(pts)} {m}\n')
    for E in elems:
        mask=0
        for hi,h in enumerate(pts):
            if all(bin(h&p).count('1')%2==0 for p in E): mask|=1<<hi
        vs=list(E)+[0]*(3-len(E))
        f.write(f'{mask} {len(E)} {vs[0]} {vs[1]} {vs[2]}\n')
