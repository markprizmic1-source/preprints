import numpy as np, pickle, sys, time, os
from scipy.optimize import minimize
from wgrad import make_w
src=sys.argv[1]; out=sys.argv[2]; budget=float(sys.argv[3]); seed=int(sys.argv[4])
rng=np.random.default_rng(seed); w=np.ones(35)
best,x=pickle.load(open(src,'rb')) if src!='random' else (np.inf,rng.standard_normal(2*4**8))
def plain_ex(x):
    fg,_,_=make_w(8,4,np.ones(35)); f,_=fg(x); return f,fg.ex
t0=time.time(); rounds=0
while time.time()-t0<budget:
    fg,ns,N=make_w(8,4,w)
    r=minimize(fg,x,jac=True,method='L-BFGS-B',options={'maxiter':250,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    x=r.x; e,ex=plain_ex(x); rounds+=1
    if e<best-1e-9: best=e; pickle.dump((best,x.copy()),open(out,'wb'))
    w=w*(1+2*np.maximum(ex,0)); w=w/w.mean()
    print(f"[{time.time()-t0:.0f}s] round {rounds}: plain excess {e:.5f}  bad splits {np.sum(ex>1e-6)}  max w {w.max():.2f}",flush=True)
print('best',best)
