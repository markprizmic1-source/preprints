"""Defect minimization with a growing tabu list of product stabilizers (anti-stabilizer penalty)."""
import numpy as np, pickle, sys, time, glob
from scipy.optimize import minimize
from grad import make
N=4**8; fg0,ns,_=make(8,4)
def apply(T,u,p): return np.moveaxis(np.tensordot(u,T,axes=([1],[p])),0,p)
def applyg(T,g):
    for p,u in g: T=apply(T,u,p)
    return T
def find(T,support,rng,iters=25):
    us={}
    for p in support:
        Z=rng.standard_normal((4,4))+1j*rng.standard_normal((4,4)); V,_=np.linalg.qr(Z); us[p]=V@np.diag([1,1,-1,-1])@V.conj().T
    for it in range(iters):
        for p in support:
            phi=T
            for q in support:
                if q!=p: phi=apply(phi,us[q],q)
            A=np.moveaxis(T,p,0).reshape(4,-1); B=np.moveaxis(phi,p,0).reshape(4,-1)
            H=(B@A.conj().T); H=(H+H.conj().T)/2; w,V=np.linalg.eigh(H); us[p]=V@np.diag([-1,-1,1,1])@V.conj().T
    g=[(p,us[p]) for p in support]
    return np.vdot(T,applyg(T,g)).real, g
def F_factory(tabu,lam):
    def F(x):
        f,g=fg0(x); f-=ns
        if not tabu: return f,g
        psi=(x[:N]+1j*x[N:]); nn=np.vdot(psi,psi).real; T=psi.reshape([4]*8)
        gr=np.zeros(N,complex)
        for gg in tabu:
            gp=applyg(T,gg).ravel(); e=np.vdot(psi,gp).real/nn
            f+=lam*e**2;  gr+=lam*2*e*(gp-e*psi)/nn          # penalty lam*<g>^2 (pushes <g> -> 0)
        G=2*gr; return f, g+np.concatenate([G.real,G.imag])
    return F
def plain(x): return fg0(x)[0]-ns
if __name__=='__main__':
    start=sys.argv[1]; budget=float(sys.argv[2]); seed=int(sys.argv[3]); lam=float(sys.argv[4])
    rng=np.random.default_rng(seed)
    if start=='random': x=rng.standard_normal(2*N)
    else: e,x=pickle.load(open(start,'rb'))
    tabu=[]; t0=time.time(); best=(plain(x),x.copy()); rnd=0
    while time.time()-t0<budget:
        rnd+=1
        psi=x[:N]+1j*x[N:]; T=(psi/np.linalg.norm(psi)).reshape([4]*8)
        newg=0; mx=0
        for k in range(6):
            w=int(rng.integers(4,9)); sup=sorted(rng.choice(8,w,replace=False).tolist())
            v,g=find(T,sup,rng); mx=max(mx,v)
            if v>0.9: tabu.append(g); newg+=1
        F=F_factory(tabu,lam)
        r=minimize(F,x,jac=True,method='L-BFGS-B',options={'maxiter':250,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); x=r.x
        # relax without penalty briefly to read the true defect nearby
        r2=minimize(fg0,x,jac=True,method='L-BFGS-B',options={'maxiter':150,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
        e=r2.fun-ns
        psi2=r2.x[:N]+1j*r2.x[N:]; T2=(psi2/np.linalg.norm(psi2)).reshape([4]*8)
        stab=max(find(T2,sorted(rng.choice(8,6,replace=False).tolist()),rng)[0] for _ in range(2))
        if e<best[0]: best=(e,r2.x.copy())
        print(f"[{time.time()-t0:.0f}s] round {rnd}: max<g> before {mx:.3f}, tabu {len(tabu)}, penalized-run defect {plain(x):.3f}, relaxed defect {e:.4f}, relaxed max<g>(w6) {stab:.3f}",flush=True)
        if e<2.999: pickle.dump((e,r2.x),open(f'anti_low_{seed}_{rnd}.pkl','wb')); print('!!! BELOW 3',flush=True)
    print('best relaxed defect',best[0])
