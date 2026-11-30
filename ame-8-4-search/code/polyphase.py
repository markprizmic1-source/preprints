import numpy as np, sys, time, pickle, itertools
from scipy.optimize import minimize
from grad import make
budget=float(sys.argv[1]); seed=int(sys.argv[2]); deg=int(sys.argv[3])
fg,ns,N=make(8,4); rng=np.random.default_rng(seed)
X=np.array(list(itertools.product(range(4),repeat=8)),dtype=float)   # x[0] is party 0 (most significant) matches reshape([4]*8)
mons=[]; names=[]
for p in range(8):
    for e in (2,3): mons.append(X[:,p]**e); names.append(f'x{p}^{e}')
for p,q in itertools.combinations(range(8),2):
    mons.append(X[:,p]*X[:,q]); names.append(f'x{p}x{q}')
    if deg>=3:
        mons.append(X[:,p]**2*X[:,q]); mons.append(X[:,p]*X[:,q]**2); names+= [f'x{p}^2x{q}',f'x{p}x{q}^2']
if deg>=3:
    for p,q,r in itertools.combinations(range(8),3): mons.append(X[:,p]*X[:,q]*X[:,r]); names.append(f'x{p}x{q}x{r}')
B=np.array(mons).T   # N x m
m=B.shape[1]; print('monomials',m,flush=True)
def F(th):
    ph=B@th; psi=np.exp(1j*ph)/256; x=np.concatenate([psi.real,psi.imag]); f,g=fg(x)
    dph=g[:N]*(-psi.imag)+g[N:]*psi.real
    return f-ns, B.T@dph
t0=time.time(); out=[]; best=np.inf
while time.time()-t0<budget:
    th0=rng.uniform(0,2*np.pi,m)*rng.choice([0.1,0.5,1.0])
    r=minimize(F,th0,jac=True,method='L-BFGS-B',options={'maxiter':400,'maxcor':20,'gtol':1e-12,'ftol':1e-15})
    out.append(r.fun)
    if r.fun<best: best=r.fun; pickle.dump(r.x,open(f'pp_best_{seed}_{deg}.pkl','wb'))
    if r.fun<2.999: pickle.dump(r.x,open(f'pp_low_{seed}_{len(out)}.pkl','wb')); print('!!! BELOW 3',r.fun,flush=True)
print(f'deg {deg} seed {seed}: {len(out)} starts; best {min(out):.4f}; sorted first 15:',np.round(sorted(out)[:15],3),flush=True)
