"""Benchmark global methods on known AME cases from random starts."""
import numpy as np, sys, time
from scipy.optimize import minimize
from ame import perms
def setup(n,d):
    P=perms(n); shape=[d]*n; N=d**n
    def cuts(psi):
        for p,inv,h in P:
            D=d**h; M=psi.transpose(p).reshape(D,-1); yield p,inv,D,M
    return P,shape,N,cuts
def purity_fg(n,d):
    P,shape,N,cuts=setup(n,d)
    def fg(x):
        psi=(x[:N]+1j*x[N:]).reshape(shape); nn=np.vdot(psi,psi).real; f=0; g=np.zeros(shape,complex)
        for p,inv,D,M in cuts(psi):
            R=M@M.conj().T; f+=D*np.vdot(R,R).real; g+=(D*2*(R@M)).reshape(shape).transpose(inv)
        f/=nn*nn; g=g/(nn*nn)-2*f*psi/nn; gg=2*g.ravel(); return f-len(P), np.concatenate([gg.real,gg.imag])
    return fg,N
def logdet_fg(n,d,eps=1e-12):
    """f = -sum_S log det(D rho_S) >= 0, =0 iff AME (barrier objective)."""
    P,shape,N,cuts=setup(n,d)
    def fg(x):
        psi=(x[:N]+1j*x[N:]).reshape(shape); nn=np.vdot(psi,psi).real; f=0; g=np.zeros(shape,complex)
        for p,inv,D,M in cuts(psi):
            R=M@M.conj().T/nn; w,V=np.linalg.eigh(R); w=np.maximum(w,eps)
            f+=-np.sum(np.log(D*w))
            Rinv=(V/w)@V.conj().T
            # d/dpsi* of -logdet(R) with R=MM^dag/nn : -(Rinv M)/nn + D*psi/nn (from normalization, trace R=1 -> derivative of log nn^-D)
            g+=(-(Rinv@M)/nn).reshape(shape).transpose(inv)
            g+=D*psi/nn
        gg=2*g.ravel(); return f, np.concatenate([gg.real,gg.imag])
    return fg,N
def excess(n,d,x):
    fg,N=purity_fg(n,d); return fg(x)[0]
def run_lbfgs(fg,x0,it):
    r=minimize(fg,x0,jac=True,method='L-BFGS-B',options={'maxiter':it,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); return r.x
if __name__=='__main__':
    n,d,method,trials,it=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
    succ=0; vals=[]; t0=time.time()
    for s in range(trials):
        rng=np.random.default_rng(100+s); N=d**n; x=rng.standard_normal(2*N)
        if method=='purity': fg,_=purity_fg(n,d); x=run_lbfgs(fg,x,it)
        elif method=='logdet': fg,_=logdet_fg(n,d); x=run_lbfgs(fg,x,it); fp,_=purity_fg(n,d); x=run_lbfgs(fp,x,200)
        e=excess(n,d,x); vals.append(e); succ+=e<1e-8
    print(f"AME({n},{d}) {method}: {succ}/{trials} successes; floors {np.round(sorted(vals),3)[:12]} ; {time.time()-t0:.0f}s",flush=True)
