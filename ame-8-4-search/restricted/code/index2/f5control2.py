import random, numpy as np
from ortools.sat.python import cp_model
def span_basis(vs):
    basis=[]
    for v in vs:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    return basis
def model(Z,tl=60):
    w=len(span_basis(Z)); basis=[]
    for s in Z:
        if len(span_basis(basis+[s]))>len(basis): basis.append(s)
    lut={}
    for e in range(1<<w):
        v=0
        for kk in range(w):
            if (e>>kk)&1: v^=basis[kk]
        lut[v]=e
    E=[lut[z] for z in Z]; M=cp_model.CpModel(); N=1<<w; Q=N//4
    b=[M.NewBoolVar('') for _ in range(N)]; a=[M.NewIntVar(-Q,Q,'') for _ in Z]
    par=[bin(i).count('1')&1 for i in range(N)]
    for y in range(N): M.Add(Q+sum((ai if not par[e&y] else -ai) for ai,e in zip(a,E))==N*b[y])
    M.Add(sum(b)==Q)
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=1
    return w,sv.StatusName(sv.Solve(M))
rng=random.Random(1)
for trial in range(4):
    u,v=rng.randrange(1,2048),rng.randrange(1,2048)
    while v==u: v=rng.randrange(1,2048)
    Z=[u,v,u^v]+[rng.randrange(1,2048) for _ in range(rng.choice([0,5,30,60]))]
    Z=list(dict.fromkeys(Z)); print(len(Z), model(Z))
# quarter-density via non-subgroup: bent-type: g = indicator of {y: y1y2+y3y4 ... } density 1/4? use AND of two linear: Fourier support {0,u,v,u^v}
