# collect near-miss stabilizer states (lowest f) for warm starts
import numpy as np, random, sys, time, pickle
from search import greedy_S, logical_constraints
from logical import solve
from build import full_state, ame_residual
LX=np.load('low8_X.npy'); LZ=np.load('low8_Z.npy')
seed=int(sys.argv[1]); budget=float(sys.argv[2]); maxr=int(sys.argv[3])
rng=random.Random(seed); nprng=np.random.default_rng(seed); t0=time.time(); keep=[]
while time.time()-t0<budget:
    gens=greedy_S(8,4,rng,maxr); k,pairs,cls=logical_constraints(gens,8,4,LX,LZ)
    if 4**k-1-len(cls)<2**k-1: continue
    f,phi=solve(k,cls,seeds=6,rng=nprng,maxiter=1500)
    if f<=12.5: keep.append((f,gens,pairs,phi))
print(len(keep),'near-misses with f<=12'); pickle.dump(keep,open(f'near_{seed}.pkl','wb'))
