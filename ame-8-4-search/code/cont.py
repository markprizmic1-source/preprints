import numpy as np, pickle, sys, time
from scipy.optimize import minimize
from wgrad import make_w
from ame import perms
budget=float(sys.argv[1]); seed=int(sys.argv[2]); rng=np.random.default_rng(seed)
e,x0=pickle.load(open('bhA.pkl','rb'))
P=perms(8); bad=[i for i,(p,_,_) in enumerate(P) if set(p[:4])=={0,1,4,5}][0]
t0=time.time()
for W in [1.5,2,3,5,8,12]:
    if time.time()-t0>budget: break
    x=x0+0.2*rng.standard_normal(len(x0))/np.sqrt(len(x0))
    w=np.ones(35); w[bad]=W; fg,_,_=make_w(8,4,w)
    r=minimize(fg,x,jac=True,method='L-BFGS-B',options={'maxiter':400,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    fg(r.x); exw=fg.ex.copy()
    fg1,_,_=make_w(8,4,np.ones(35))
    r2=minimize(fg1,r.x,jac=True,method='L-BFGS-B',options={'maxiter':400,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); fg1(r2.x)
    print(f"W={W}: weighted-stage plain excess {exw.sum():.4f} (bad cut {exw[bad]:.4f}, other bad cuts {np.sum(exw>1e-6)-(exw[bad]>1e-6)}); after relaxing: {fg1.ex.sum():.4f}",flush=True)
