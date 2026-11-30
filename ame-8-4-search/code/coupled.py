"""Coupling ansatz for AME(n,4): ququart p = (a_p, b_p) qubit pair, psi = sum_{i<r} alpha_i (x) beta_i
with alpha_i on the n 'a' qubits and beta_i on the n 'b' qubits."""
import numpy as np, sys, time, pickle
from scipy.optimize import minimize
from grad import make
def setup(n,r):
    fg,ns,N=make(n,4); Q=2**n
    def to_tensor(Mab):   # (Q,Q) with a-index, b-index -> ququart tensor [4]*n
        T=Mab.reshape([2]*n+[2]*n)                     # a_0..a_{n-1}, b_0..b_{n-1}   (a_0 most significant)
        order=[]; 
        for p in range(n): order+=[p,n+p]               # (a_p,b_p) -> value 2a+b
        return T.transpose(order).reshape([4]*n)
    def from_tensor(T):
        T=T.reshape([2,2]*n); inv=[2*p for p in range(n)]+[2*p+1 for p in range(n)]
        return T.transpose(inv).reshape(Q,Q)
    def F(y):
        a=(y[:r*Q]+1j*y[r*Q:2*r*Q]).reshape(r,Q); b=(y[2*r*Q:3*r*Q]+1j*y[3*r*Q:]).reshape(r,Q)
        Mab=a.T@b; T=to_tensor(Mab); x=np.concatenate([T.ravel().real,T.ravel().imag])
        f,g=fg(x); G=from_tensor((g[:N]+1j*g[N:]).reshape([4]*n)/2)     # G = df/dpsi-bar
        ga=(G@b.conj().T).T; gb=(G.T@a.conj().T).T                       # df/dalpha-bar, df/dbeta-bar
        return f-ns, np.concatenate([2*ga.real.ravel(),2*ga.imag.ravel(),2*gb.real.ravel(),2*gb.imag.ravel()])
    return F,Q
if __name__=='__main__':
    n,r,trials,it=map(int,sys.argv[1:5]); F,Q=setup(n,r); res=[]; t0=time.time()
    for s in range(trials):
        y=np.random.default_rng(s).standard_normal(4*r*Q)
        o=minimize(F,y,jac=True,method='L-BFGS-B',options={'maxiter':it,'maxcor':30,'gtol':1e-14,'ftol':1e-16}); res.append(o.fun)
        if o.fun<1e-10: pickle.dump(o.x,open(f'coup_{n}_{r}_{s}.pkl','wb'))
    print(f"coupled AME({n},4) r={r}: {sum(x<1e-8 for x in res)}/{trials} solved; floors {np.round(sorted(res),3)}; {time.time()-t0:.0f}s",flush=True)
