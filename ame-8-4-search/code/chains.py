import numpy as np, random, sys, time, pickle
from scipy.optimize import minimize
from search import greedy_S, logical_constraints
from logical import solve
from build import full_state
from grad import make
seed=int(sys.argv[1]); budget=float(sys.argv[2]); maxr=int(sys.argv[3])
LX=np.load('low8_X.npy'); LZ=np.load('low8_Z.npy')
rng=random.Random(seed); nprng=np.random.default_rng(seed); fg,ns,N=make(8,4)
t0=time.time(); res=[]
while time.time()-t0<budget:
    gens=greedy_S(8,4,rng,maxr); k,pairs,cls=logical_constraints(gens,8,4,LX,LZ)
    if 4**k-1-len(cls)<2**k-1: continue
    f,phi=solve(k,cls,seeds=4,rng=nprng,maxiter=1000)
    T=full_state(gens,pairs,phi,8,rng=nprng); x=np.concatenate([T.ravel().real,T.ravel().imag])
    e0=fg(x)[0]-ns
    x=x+0.5*nprng.standard_normal(2*N)/np.sqrt(2*N)
    r=minimize(fg,x,jac=True,method='L-BFGS-B',options={'maxiter':500,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    e=r.fun-ns; res.append((f,e0,e))
    print(f"[{time.time()-t0:.0f}s] logical f={f:.0f} stab-excess={e0:.0f} -> {e:.4f}",flush=True)
    if e<3.5: pickle.dump((e,r.x),open(f"floor_{seed}_{len(res)}.pkl","wb"))
    if e<2.999: print("!!! BELOW 3",flush=True)
pickle.dump(res,open(f'chains_{seed}.pkl','wb'))
