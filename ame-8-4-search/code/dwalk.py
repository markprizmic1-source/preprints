import numpy as np, pickle, sys, time
from scipy.optimize import minimize
from wgrad import make_w
from ame import perms
budget=float(sys.argv[1]); seed=int(sys.argv[2]); rng=np.random.default_rng(seed)
e,x=pickle.load(open('bhA.pkl','rb')); P=perms(8); names=[''.join(map(str,p[:4])) for p,_,_ in P]
fg1,_,_=make_w(8,4,np.ones(35)); fg1(x); ex=fg1.ex
t0=time.time(); seq=[]
while time.time()-t0<budget:
    bad=np.where(ex>1e-6)[0]; seq.append((tuple(names[b] for b in bad),round(ex.sum(),4)))
    w=np.ones(35); w[bad]=6.0; fg,_,_=make_w(8,4,w)
    r=minimize(fg,x+0.05*rng.standard_normal(len(x))/np.sqrt(len(x)),jac=True,method='L-BFGS-B',options={'maxiter':300,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    r2=minimize(fg1,r.x,jac=True,method='L-BFGS-B',options={'maxiter':300,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); x=r2.x; fg1(x); ex=fg1.ex
    if ex.sum()<2.999: pickle.dump(x,open(f'dwalk_low_{seed}.pkl','wb')); print('!!! BELOW 3',ex.sum(),flush=True)
print('defect walk:',' -> '.join(f"{s[0]}:{s[1]}" for s in seq))
