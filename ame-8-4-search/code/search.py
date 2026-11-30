import numpy as np, sys, time, random
from pstab import *
def greedy_S(n,h,rng,maxr,tries=4000):
    """random greedy abelian group on 2n qubits with min pair weight >= h+1"""
    nq=2*n; gens=[]; els_x=np.zeros(1,dtype=np.uint64); els_z=np.zeros(1,dtype=np.uint64)
    t=0
    while len(gens)<maxr and t<tries:
        t+=1
        g=rng.getrandbits(2*nq)
        if any(sp(g,s,nq) for s in gens): continue
        gx,gz=unpack(g,nq)
        cx=els_x^np.uint64(gx); cz=els_z^np.uint64(gz)
        if (pweight(cx,cz,n)<h+1).any(): continue   # includes identity check (g in S gives weight 0)
        gens.append(g); els_x=np.concatenate([els_x,cx]); els_z=np.concatenate([els_z,cz])
    return gens
def logical_constraints(gens,n,h,LX,LZ):
    nq=2*n
    # centralizer membership of all low paulis
    ok=np.ones(len(LX),dtype=bool)
    for g in gens:
        gx,gz=unpack(g,nq); ok&= (popcount((LX&np.uint64(gz))^(LZ&np.uint64(gx)))&1)==0
    X=LX[ok]; Z=LZ[ok]
    pairs=logical_symplectic_basis(gens,nq)
    k=len(pairs)
    a=np.zeros(len(X),dtype=np.int64); b=np.zeros(len(X),dtype=np.int64)
    for j,(Xb,Zb) in enumerate(pairs):
        zx,zz=unpack(Zb,nq); xx,xz=unpack(Xb,nq)
        aj=popcount((X&np.uint64(zz))^(Z&np.uint64(zx)))&1   # commutation with Zbar -> X-part
        bj=popcount((X&np.uint64(xz))^(Z&np.uint64(xx)))&1   # commutation with Xbar -> Z-part
        a|=aj<<j; b|=bj<<j
    cls=set(zip(a.tolist(),b.tolist()))
    cls.discard((0,0))   # would mean P in S: impossible by weight; keep check
    assert not ((a==0)&(b==0)).any(), "low-weight element of S?"
    return k,pairs,cls
if __name__=='__main__':
    n=int(sys.argv[1]); h=n//2; seeds=int(sys.argv[2]); maxr=int(sys.argv[3]) if len(sys.argv)>3 else 2*n
    t0=time.time(); LX,LZ=low_paulis(n,h); print('low paulis',len(LX),f'{time.time()-t0:.1f}s',flush=True)
    rng=random.Random(1)
    from collections import Counter
    stats=Counter()
    for s in range(seeds):
        gens=greedy_S(n,h,rng,maxr)
        k,pairs,cls=logical_constraints(gens,n,h,LX,LZ)
        stats[(len(gens),k,len(cls),4**k-1)]+=1
    for key,c in sorted(stats.items()): print('r=%d k=%d low-classes=%d of %d : %d samples'%(key[0],key[1],key[2],key[3],c))
