"""L-BFGS minimization of f(psi)=sum_S D*Tr(rho_S^2) over balanced splits; f_min = #splits iff AME."""
import numpy as np, sys, time
from scipy.optimize import minimize
from ame import perms
def make(n,d,real=False):
    P=perms(n); shape=[d]*n; N=d**n
    def fg(x):
        if real: psi=x.reshape(shape); 
        else: psi=(x[:N]+1j*x[N:]).reshape(shape)
        nn=np.vdot(psi,psi).real
        f=0.0; g=np.zeros(shape,dtype=psi.dtype)
        for p,inv,h in P:
            D=d**h
            M=psi.transpose(p).reshape(D,-1)
            R=M@M.conj().T
            f+=D*np.vdot(R,R).real
            g+=(D*2*(R@M)).reshape([d]*n).transpose(inv)
        f/=nn*nn; g=g/(nn*nn)-2*f*psi/nn
        if real: return f, 2*g.ravel().real
        gg=2*g.ravel()
        return f, np.concatenate([gg.real,gg.imag])
    return fg,len(P),N
def run(n,d,seed,real=False,maxiter=5000,x0=None):
    fg,ns,N=make(n,d,real)
    rng=np.random.default_rng(seed)
    if x0 is None: x0=rng.standard_normal(N if real else 2*N)
    r=minimize(fg,x0,jac=True,method='L-BFGS-B',options={'maxiter':maxiter,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    return r.fun-ns, r
if __name__=='__main__':
    n,d,seeds,maxit=map(int,sys.argv[1:5]); real=len(sys.argv)>5 and sys.argv[5]=='real'
    for s in range(seeds):
        t0=time.time(); res,r=run(n,d,s,real,maxit)
        print(f"AME({n},{d}) seed {s} real={real}: excess {res:.3e}, iters {r.nit}, {time.time()-t0:.1f}s",flush=True)
