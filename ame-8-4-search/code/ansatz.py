import numpy as np, sys, time, pickle
from scipy.optimize import minimize
from grad import make
mode=sys.argv[1]; budget=float(sys.argv[2]); seed=int(sys.argv[3])
fg,ns,N=make(8,4); rng=np.random.default_rng(seed)
def shift(v,k):   # cyclic shift of 8 parties
    return np.moveaxis(v.reshape([4]*8),list(range(8)),[(i+k)%8 for i in range(8)]).ravel()
if mode=='phase':
    def F(th):
        psi=np.exp(1j*th)/256; x=np.concatenate([psi.real,psi.imag]); f,g=fg(x)
        gR,gI=g[:N],g[N:]; return f-ns, gR*(-psi.imag)+gI*psi.real
    dim=N
elif mode=='cyc':
    def sym(v): return sum(shift(v,k) for k in range(8))/8
    def F(y):
        v=y[:N]+1j*y[N:]; s=sym(v); x=np.concatenate([s.real,s.imag]); f,g=fg(x)
        gc=g[:N]+1j*g[N:]; gs=sym(gc)          # P is self-adjoint
        return f-ns, np.concatenate([gs.real,gs.imag])
    dim=2*N
t0=time.time(); out=[]
while time.time()-t0<budget:
    y0=rng.uniform(0,2*np.pi,dim) if mode=='phase' else rng.standard_normal(dim)
    r=minimize(F,y0,jac=True,method='L-BFGS-B',options={'maxiter':800,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    out.append(r.fun); print(f"[{time.time()-t0:.0f}s] {mode}: excess {r.fun:.4f} iters {r.nit}",flush=True)
    if r.fun<2.999: pickle.dump(r.x,open(f'{mode}_low_{seed}_{len(out)}.pkl','wb')); print('!!! BELOW 3',flush=True)
print(mode,'all:',np.round(sorted(out),3))
