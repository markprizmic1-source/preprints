import numpy as np
from scipy.optimize import minimize
def fwht(a):
    a=a.copy(); h=1; N=a.shape[-1]
    while h<N:
        a=a.reshape(a.shape[:-1]+(N//(2*h),2,h))
        x=a[...,0,:].copy(); y=a[...,1,:].copy()
        a[...,0,:]=x+y; a[...,1,:]=x-y
        a=a.reshape(a.shape[:-3]+(N,)); h*=2
    return a
def make_mask(k,cls):
    M=np.zeros((2**k,2**k),dtype=bool)
    for a,b in cls: M[a,b]=True
    return M
def expectations(phi,k):
    """E[a,b]=<phi|X^a Z^b|phi> = sum_i conj(phi[i^a]) (-1)^{b.i} phi[i]"""
    N=2**k; idx=np.arange(N)
    W=np.conj(phi[idx[None,:]^idx[:,None]])*phi[None,:]   # W[a,i]
    return fwht(W)      # transform over i -> b
def fg_factory(k,M):
    N=2**k; idx=np.arange(N)
    def fg(x):
        phi=x[:N]+1j*x[N:]
        nn=np.vdot(phi,phi).real
        E=expectations(phi,k)/nn
        Em=np.where(M,E,0)
        f=np.sum(np.abs(Em)**2)
        # grad wrt conj(phi) of sum |E|^2 with E=<phi|P|phi>/nn
        A=fwht(np.conj(Em))          # A[a,i']=sum_b conj(E_ab)(-1)^{b.i'}
        B=fwht(Em)                   # B[a,j]=sum_b E_ab (-1)^{b.j}
        J=idx[None,:]^idx[:,None]    # J[a,j]=j^a
        g = np.sum(phi[J]*np.take_along_axis(A,J,axis=1),axis=0) + np.sum(phi[J]*B,axis=0)
        g = g/nn - 2*f*phi/nn
        gg=2*g
        return f, np.concatenate([gg.real,gg.imag])
    return fg
def solve(k,cls,seeds=20,rng=None,maxiter=3000):
    if rng is None: rng=np.random.default_rng(0)
    M=make_mask(k,cls); fg=fg_factory(k,M); N=2**k
    best=(np.inf,None)
    for s in range(seeds):
        x0=rng.standard_normal(2*N)
        r=minimize(fg,x0,jac=True,method='L-BFGS-B',options={'maxiter':maxiter,'gtol':1e-15,'ftol':1e-18})
        if r.fun<best[0]: best=(r.fun,r.x)
        if r.fun<1e-20: break
    x=best[1]; phi=x[:N]+1j*x[N:]; phi/=np.linalg.norm(phi)
    return best[0],phi
