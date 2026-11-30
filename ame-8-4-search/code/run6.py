import numpy as np, random, sys
from pstab import *; from search import greedy_S, logical_constraints
from logical import solve; from build import full_state, ame_residual
n=int(sys.argv[1]); h=n//2; tries=int(sys.argv[2])
LX,LZ=low_paulis(n,h); rng=random.Random(7); nprng=np.random.default_rng(0)
found=0
for t in range(tries):
    gens=greedy_S(n,h,rng,2*n)
    k,pairs,cls=logical_constraints(gens,n,h,LX,LZ)
    if len(cls)==4**k-1: continue
    f,phi=solve(k,cls,seeds=10,rng=nprng)
    if f<1e-18:
        T=full_state(gens,pairs,phi,n); res=ame_residual(T,n)
        print(f"try {t}: r={len(gens)} k={k} low={len(cls)}/{4**k-1} logical f={f:.1e}  FULL AME residual={res:.2e}",flush=True)
        found+=1
        if found>=3: break
