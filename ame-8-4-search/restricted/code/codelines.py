"""Classify additive quaternary [8,3,d>=5] codes = multisets of 8 lines (codelines) in PG(5,2) spanning PG(5,2)
with every hyperplane containing at most 3 codelines (counted with multiplicity), up to PGammaL = GL(6,2).
Isomorph rejection via nauty canonical labels of the incidence structure (points, all lines, codeline-markers)."""
import itertools, sys, time, pickle
import numpy as np
from pynauty import Graph, certificate
pts=list(range(1,64))                     # nonzero vectors of F2^6
lines=[]; lineset={}
for a in pts:
    for b in pts:
        if a<b:
            L=tuple(sorted((a,b,a^b)))
            if L not in lineset: lineset[L]=len(lines); lines.append(L)
NL=len(lines); print('lines',NL)
# hyperplanes: functionals f (nonzero); line in H_f iff f(p)=0 for all p in line
def dot(f,p): return bin(f&p).count('1')&1
inH=np.array([[all(dot(f,p)==0 for p in L) for L in lines] for f in pts],dtype=np.int8)   # 63 x 651
# base graph: 63 point vertices + 651 line vertices; codeline markers attached
def cert(config):   # config: tuple of line indices (multiset)
    nv=63+NL+len(config)
    adj={}
    for li,L in enumerate(lines):
        adj[63+li]=[p-1 for p in L]
    for k,li in enumerate(config):
        adj[63+NL+k]=[63+li]
    g=Graph(nv,directed=False,adjacency_dict=adj,vertex_coloring=[set(range(63)),set(range(63,63+NL)),set(range(63+NL,nv))])
    return certificate(g)
def ok(config):
    cnt=inH[:,list(config)].sum(1)
    return (cnt<=3).all()
def rank(config):
    vecs=[p for li in config for p in lines[li]]
    basis=[]
    for v in vecs:
        for b in basis:
            v=min(v,v^b)
        if v: basis.append(v)
    return len(basis)
t0=time.time()
level={(0,): None} if False else {}
# start: one line (all equivalent)
level={cert((0,)):(0,)}
for k in range(2,9):
    new={}
    for c in level.values():
        for li in range(NL):
            if li<c[-1] and False: continue
            nc=tuple(sorted(c+(li,)))
            if not ok(nc): continue
            if k==8 and rank(nc)<6: continue
            cf=cert(nc)
            if cf not in new: new[cf]=nc
    level=new
    print(f'k={k}: {len(level)} inequivalent configurations ({time.time()-t0:.0f}s)',flush=True)
pickle.dump(list(level.values()),open('codes835.pkl','wb'))
