import numpy as np, pickle, sys, time, os
from grad import make
from scipy.optimize import minimize
from build import full_state
state=sys.argv[1]; budget=float(sys.argv[2]); seed=int(sys.argv[3])
fg,ns,N=make(8,4)
def opt(x0,maxit):
    r=minimize(fg,x0,jac=True,method='L-BFGS-B',options={'maxiter':maxit,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); return r.fun-ns,r.x
rng=np.random.default_rng(seed)
if os.path.exists(state):
    best,x=pickle.load(open(state,'rb'))
else:
    keep=pickle.load(open('near_11.pkl','rb')); f,gens,pairs,phi=keep[seed%len(keep)]
    T=full_state(gens,pairs,phi,8); x=np.concatenate([T.ravel().real,T.ravel().imag]); best,x=opt(x,400)
print(f"start {best:.6f}",flush=True)
t0=time.time(); hist=[]
while time.time()-t0<budget:
    eps=rng.choice([0.3,0.6,1.0,1.5])
    y=x/np.linalg.norm(x); y=y+eps*rng.standard_normal(2*N)/np.sqrt(2*N)
    e,y=opt(y,350); hist.append((eps,e))
    if e<best-1e-9:
        best,x=e,y; print(f"[{time.time()-t0:.0f}s] improved to {best:.6f} (eps={eps})",flush=True)
        pickle.dump((best,x),open(state,'wb'))
pickle.dump((best,x),open(state,'wb'))
print("hops:",' '.join(f"{a}:{b:.3f}" for a,b in hist),flush=True)
