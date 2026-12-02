"""Classify additive [8, m/2, >=5]_4 codes (binary dim m) as multisets of 8 coordinate subspaces
(zero / point / line) of F2^m spanning F2^m, each hyperplane containing <=3 of them. Up to GL(m,2) x S8."""
import itertools, sys, time, pickle
import numpy as np
from pynauty import Graph, certificate
m=int(sys.argv[1])
pts=list(range(1,1<<m)); NP=len(pts)
lines=[]; seen=set()
for a in pts:
    for b in pts:
        if a<b:
            L=tuple(sorted((a,b,a^b)))
            if L not in seen: seen.add(L); lines.append(L)
# elements: 0 = zero subspace; 1..NP = points; NP+1.. = lines
elems=[()]+[(p,) for p in pts]+lines
NE=len(elems)
def dot(f,p): return bin(f&p).count('1')&1
inH=np.array([[all(dot(f,p)==0 for p in E) for E in elems] for f in pts],dtype=np.int8)
def cert(config):
    # vertices: points(NP), lines(NL), zero-vertex(1), markers
    NL=len(lines); base=NP+NL+1; nv=base+len(config); adj={}
    for li,L in enumerate(lines): adj[NP+li]=[p-1 for p in L]
    for k,e in enumerate(config):
        if e==0: tgt=NP+NL
        elif e<=NP: tgt=e-1
        else: tgt=NP+(e-NP-1)
        adj[base+k]=[tgt]
    g=Graph(nv,directed=False,adjacency_dict=adj,vertex_coloring=[set(range(NP)),set(range(NP,NP+NL)),{NP+NL},set(range(base,nv))])
    return certificate(g)
def ok(config): return (inH[:,list(config)].sum(1)<=3).all()
def rank(config):
    basis=[]
    for e in config:
        for v in elems[e]:
            for b in basis: v=min(v,v^b)
            if v: basis.append(v)
    return len(basis)
t0=time.time()
level={cert(()):()}
for k in range(1,9):
    new={}
    for c in level.values():
        for e in range(NE):
            nc=tuple(sorted(c+(e,)))
            if not ok(nc): continue
            if k==8 and rank(nc)<m: continue
            cf=cert(nc)
            if cf not in new: new[cf]=nc
    level=new
    print(f'm={m} k={k}: {len(level)} ({time.time()-t0:.0f}s)',flush=True)
pickle.dump((elems,list(level.values())),open(f'codes_m{m}.pkl','wb'))
