"""Iterative polar-map search for AME(n,d) states (Rather et al. style).
psi: tensor of shape (d,)*n. For every balanced bipartition S|S^c (|S|=n/2, 0 in S),
AME iff the d^{n/2} x d^{n/2} matrix M_S is proportional to a unitary."""
import numpy as np, itertools, sys, time
def splits(n):
    h=n//2
    return [S for S in itertools.combinations(range(n),h) if 0 in S] if n%2==0 else \
           [S for S in itertools.combinations(range(n),h)]
def perms(n):
    out=[]
    for S in splits(n):
        rest=[i for i in range(n) if i not in S]
        p=list(S)+rest
        inv=np.argsort(p)
        out.append((tuple(p),tuple(inv),len(S)))
    return out
def residual(psi,d,n,P):
    # sum over splits of || M M^dag * D - I ||_F^2 / D  where D = d^{|S|}, psi normalized
    r=0.0
    for p,inv,h in P:
        M=psi.transpose(p).reshape(d**h,-1)
        D=d**h
        R=(M@M.conj().T)*D-np.eye(D)
        r+=np.vdot(R,R).real/D
    return r
def polar_sweep(psi,d,n,P,mix=1.0,rng=None):
    order=list(range(len(P)))
    if rng is not None: rng.shuffle(order)
    for i in order:
        p,inv,h=P[i]
        M=psi.transpose(p).reshape(d**h,-1)
        U,s,Vh=np.linalg.svd(M,full_matrices=False)
        Mn=(U@Vh)/np.sqrt(U.shape[0])   # normalized: Frobenius norm 1
        if mix<1.0:
            Mn=(1-mix)*M+mix*Mn; Mn/=np.linalg.norm(Mn)
        psi=Mn.reshape([d]*n).transpose(inv)
    return psi
def run(n,d,iters,seed,real=False,mix=1.0,tol=1e-24,report=0):
    rng=np.random.default_rng(seed)
    P=perms(n)
    if real: psi=rng.standard_normal([d]*n)
    else: psi=rng.standard_normal([d]*n)+1j*rng.standard_normal([d]*n)
    psi/=np.linalg.norm(psi)
    hist=[]
    for t in range(iters):
        psi=polar_sweep(psi,d,n,P,mix,rng)
        if t%10==0 or t==iters-1:
            r=residual(psi,d,n,P); hist.append((t,r))
            if report: print(t,r,flush=True)
            if r<tol: break
    return psi,hist
if __name__=='__main__':
    n,d,iters,seeds=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    real = len(sys.argv)>5 and sys.argv[5]=='real'
    for s in range(seeds):
        t0=time.time(); psi,h=run(n,d,iters,s,real)
        print(f"AME({n},{d}) seed {s} real={real}: final residual {h[-1][1]:.3e} after {h[-1][0]+1} sweeps, {time.time()-t0:.1f}s; trajectory",
              ' '.join(f"{t}:{r:.1e}" for t,r in h[::max(1,len(h)//6)]),flush=True)
