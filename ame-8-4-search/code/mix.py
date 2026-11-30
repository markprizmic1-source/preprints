import numpy as np, pickle, glob, sys, time
from scipy.optimize import minimize
from grad import make
budget=float(sys.argv[1]); seed=int(sys.argv[2]); fg,ns,N=make(8,4); rng=np.random.default_rng(seed)
files=sorted(glob.glob('floor_*.pkl'))+['bhA.pkl']
S=[]
for f in files:
    e,x=pickle.load(open(f,'rb')); v=x[:N]+1j*x[N:]; S.append(v/np.linalg.norm(v))
print(len(S),'floor states',flush=True); t0=time.time(); out=[]
while time.time()-t0<budget:
    i,j=rng.choice(len(S),2,replace=len(S)<2)
    a=rng.uniform(0.2,0.8); ph=np.exp(2j*np.pi*rng.random())
    # random qubit-pair-local relabeling of j: permute the 4 basis states of each ququart randomly
    T=S[j].reshape([4]*8)
    for p in range(8): T=np.take(T,rng.permutation(4),axis=p)
    v=np.sqrt(a)*S[i]+np.sqrt(1-a)*ph*T.ravel(); v/=np.linalg.norm(v)
    x=np.concatenate([v.real,v.imag]); e0=fg(x)[0]-ns
    r=minimize(fg,x,jac=True,method='L-BFGS-B',options={'maxiter':500,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    e=r.fun-ns; out.append(e); print(f"[{time.time()-t0:.0f}s] mix({i},{j},a={a:.2f}) start {e0:.2f} -> {e:.4f}",flush=True)
    if e<2.999: pickle.dump((e,r.x),open(f'mixlow_{seed}_{len(out)}.pkl','wb')); print('!!! BELOW 3',flush=True)
