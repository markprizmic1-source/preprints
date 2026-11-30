import numpy as np, pickle, glob, sys, time
from scipy.optimize import minimize
from grad import make
from wgrad import make_w
budget=float(sys.argv[1]); seed=int(sys.argv[2]); fg,ns,N=make(8,4); rng=np.random.default_rng(seed)
pool=[]
for f in sorted(glob.glob('floor_*.pkl'))+['bhA.pkl']:
    e,x=pickle.load(open(f,'rb'))
    if e<3.5: v=x[:N]+1j*x[N:]; pool.append(v/np.linalg.norm(v))
print(len(pool),'defect-3 states in pool',flush=True)
def opt(v,it=500):
    y=np.concatenate([v.real,v.imag]); r=minimize(fg,y,jac=True,method='L-BFGS-B',options={'maxiter':it,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); return r.fun-ns,r.x
t0=time.time(); res=[]
while time.time()-t0<budget:
    kind=rng.integers(3)
    if kind==0:   # superpose 2-3 pool states, random party perms and local basis perms
        k=rng.integers(2,4); idx=rng.choice(len(pool),k); w=rng.dirichlet(np.ones(k)); v=0
        for i,wi in zip(idx,w):
            T=pool[i].reshape([4]*8).transpose(rng.permutation(8))
            for p in range(8): T=np.take(T,rng.permutation(4),axis=p)
            v=v+np.sqrt(wi)*np.exp(2j*np.pi*rng.random())*T.ravel()
    elif kind==1: # large random perturbation of a pool state
        v=pool[rng.integers(len(pool))]+rng.choice([0.5,0.8,1.2])*(rng.standard_normal(N)+1j*rng.standard_normal(N))/np.sqrt(2*N)
    else:         # random local unitary on half the parties of one state, superposed with original
        T=pool[rng.integers(len(pool))].reshape([4]*8); T2=T.copy()
        for p in rng.choice(8,4,replace=False):
            Z=rng.standard_normal((4,4))+1j*rng.standard_normal((4,4)); Uq,_=np.linalg.qr(Z); T2=np.moveaxis(np.tensordot(Uq,T2,axes=([1],[p])),0,p)
        a=rng.uniform(0.3,0.7); v=np.sqrt(a)*T.ravel()+np.sqrt(1-a)*T2.ravel()
    v=v/np.linalg.norm(v); e,x=opt(v); res.append((kind,e))
    print(f"[{time.time()-t0:.0f}s] kind {kind}: {e:.4f}",flush=True)
    if e<2.999: pickle.dump((e,x),open(f'camp_low_{seed}_{len(res)}.pkl','wb')); print('!!! BELOW 3',flush=True)
    if 2.999<=e<3.5: pickle.dump((e,x),open(f'floor_c{seed}_{len(res)}.pkl','wb'))
