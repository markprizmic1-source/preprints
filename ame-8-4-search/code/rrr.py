"""Elser's RRR (relaxed reflect-reflect) for AME(n,d) in product space.
Copies x_S (one per balanced cut). P_A: each copy -> nearest state with M_S proportional to unitary (norm 1).
P_B: consensus average of copies (normalized). Iterate x <- x + beta*(P_A(2 P_B x - x) - P_B x)."""
import numpy as np, sys, time, pickle
from ame import perms, residual
def make(n,d):
    P=perms(n); shape=[d]*n
    def PA(X):
        out=np.empty_like(X)
        for i,(p,inv,h) in enumerate(P):
            D=d**h; M=X[i].reshape(shape).transpose(p).reshape(D,-1)
            U,s,Vh=np.linalg.svd(M,full_matrices=False)
            out[i]=((U@Vh)/np.sqrt(U.shape[0])).reshape([d]*n).transpose(inv).ravel()
        return out
    def PB(X):
        m=X.mean(0); m/=np.linalg.norm(m); return np.broadcast_to(m,X.shape).copy()
    return P,PA,PB
def rrr(n,d,seed,iters,beta=0.5,report=500,x0=None,tol=1e-10):
    rng=np.random.default_rng(seed); P,PA,PB=make(n,d); N=d**n
    if x0 is None:
        v=rng.standard_normal(N)+1j*rng.standard_normal(N); v/=np.linalg.norm(v)
        X=np.array([v+0.1*(rng.standard_normal(N)+1j*rng.standard_normal(N))/np.sqrt(N) for _ in P])
    else: X=x0
    best=(np.inf,None)
    for t in range(iters):
        pb=PB(X); pa=PA(2*pb-X); err=np.linalg.norm(pa-pb)
        X=X+beta*(pa-pb)
        if t%report==0 or err<tol:
            sol=pb[0]; e=residual(sol.reshape([d]*n),d,n,P)
            if e<best[0]: best=(e,sol.copy())
            if report<10**9 and report>0: print(f"  it {t}: rrr err {err:.3e}  excess(P_B) {e:.3e}",flush=True)
            if e<1e-10: break
    return best
if __name__=='__main__':
    n,d,trials,iters=map(int,sys.argv[1:5]); beta=float(sys.argv[5]) if len(sys.argv)>5 else 0.5
    succ=0; vals=[]; t0=time.time()
    for s in range(trials):
        e,sol=rrr(n,d,s,iters,beta,report=10**9 if trials>1 else 500)
        # final excess of consensus
        vals.append(e); succ+=e<1e-8
    print(f"RRR AME({n},{d}) beta={beta}: {succ}/{trials} successes, floors {np.round(sorted(vals),4)[:10]}, {time.time()-t0:.0f}s",flush=True)
