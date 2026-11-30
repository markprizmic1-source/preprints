import numpy as np, pickle, sys, time
from grad import run, make
from build import full_state, ame_residual
src=sys.argv[1]; idx=int(sys.argv[2]); eps=float(sys.argv[3]); maxit=int(sys.argv[4])
keep=pickle.load(open(src,'rb')); f,gens,pairs,phi=keep[idx]
T=full_state(gens,pairs,phi,8); r0=ame_residual(T,8)
N=4**8; x0=np.concatenate([T.ravel().real,T.ravel().imag])
rng=np.random.default_rng(idx); x0=x0+eps*rng.standard_normal(2*N)/np.sqrt(N)
t=time.time(); res,r=run(8,4,0,False,maxit,x0=x0)
print(f"{src}[{idx}] logical f={f:.1f} start residual={r0:.2f} eps={eps}: final excess {res:.4e} iters {r.nit} {time.time()-t:.0f}s",flush=True)
