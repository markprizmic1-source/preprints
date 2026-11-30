import numpy as np, pickle, sys, time
from scipy.optimize import minimize
from grad import make
budget=float(sys.argv[1]); seed=int(sys.argv[2]); fg,ns,N=make(8,4); rng=np.random.default_rng(seed)
e,x=pickle.load(open('bhA.pkl','rb')); v=x[:N]+1j*x[N:]; v/=np.linalg.norm(v); T=v.reshape([4]*8)
t0=time.time(); out=[]
while time.time()-t0<budget:
    perm=rng.permutation(8); U=T.transpose(perm).ravel()
    a=rng.uniform(0.3,0.7); w=np.sqrt(a)*v+np.sqrt(1-a)*np.exp(2j*np.pi*rng.random())*U; w/=np.linalg.norm(w)
    y=np.concatenate([w.real,w.imag]); e0=fg(y)[0]-ns
    r=minimize(fg,y,jac=True,method='L-BFGS-B',options={'maxiter':500,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    out.append(r.fun-ns); print(f"[{time.time()-t0:.0f}s] perm {perm} start {e0:.2f} -> {r.fun-ns:.4f}",flush=True)
    if r.fun-ns<2.999: pickle.dump(r.x,open(f'pmixlow_{seed}_{len(out)}.pkl','wb')); print('!!! BELOW 3',flush=True)
