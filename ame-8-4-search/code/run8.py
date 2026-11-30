import numpy as np, random, sys, time, pickle
from search import greedy_S, logical_constraints
from logical import solve
from build import full_state, ame_residual
LX=np.load('low8_X.npy'); LZ=np.load('low8_Z.npy')
seed=int(sys.argv[1]); budget=float(sys.argv[2]); maxr=int(sys.argv[3]); nseeds=int(sys.argv[4])
rng=random.Random(seed); nprng=np.random.default_rng(seed)
t0=time.time(); best=(np.inf,None); log=[]
while time.time()-t0<budget:
    gens=greedy_S(8,4,rng,maxr)
    k,pairs,cls=logical_constraints(gens,8,4,LX,LZ)
    free=4**k-1-len(cls)
    if free<2**k-1: log.append((len(gens),k,len(cls),None)); continue
    f,phi=solve(k,cls,seeds=nseeds,rng=nprng,maxiter=2000)
    log.append((len(gens),k,len(cls),f))
    if f<best[0]:
        best=(f,(gens,pairs,phi)); print(f"[{time.time()-t0:.0f}s] new best f={f:.3e} r={len(gens)} k={k} low={len(cls)}",flush=True)
    if f<1e-16:
        T=full_state(gens,pairs,phi,8); res=ame_residual(T,8)
        print("!!! candidate, FULL residual",res,flush=True)
        pickle.dump((gens,pairs,phi),open(f'cand_{seed}_{len(log)}.pkl','wb'))
pickle.dump((log,best),open(f'log8_{seed}_{maxr}.pkl','wb'))
fs=[x[3] for x in log if x[3] is not None]
print(f"seed {seed} maxr {maxr}: {len(log)} groups, solved {len(fs)}, best {min(fs) if fs else None:.3e}, median {np.median(fs) if fs else None:.3e}")
