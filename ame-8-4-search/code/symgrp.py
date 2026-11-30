import numpy as np, sys, time, pickle, itertools
from scipy.optimize import minimize
from grad import make
grp=sys.argv[1]; budget=float(sys.argv[2]); seed=int(sys.argv[3])
def closure(gens):
    G={tuple(range(8))}; frontier=list(G)
    while frontier:
        new=[]
        for g in frontier:
            for h in gens:
                c=tuple(h[g[i]] for i in range(8))
                if c not in G: G.add(c); new.append(c)
        frontier=new
    return sorted(G)
INF=7
if grp=='psl27':
    def f(fn): return tuple(fn(x) for x in range(8))
    def add1(x): return INF if x==INF else (x+1)%7
    def mul2(x): return INF if x==INF else (2*x)%7
    def inv(x): return 0 if x==INF else (INF if x==0 else (-pow(x,5,7))%7)
    G=closure([f(add1),f(mul2),f(inv)])
elif grp=='agl18':   # F8 = F2[t]/(t^3+t+1), elements as 3-bit ints
    def gmul(a,b):
        r=0
        for i in range(3):
            if b>>i&1: r^=a<<i
        for i in (4,3):
            if r>>i&1: r^=0b1011<<(i-3)
        return r
    G=closure([tuple(x^1 for x in range(8)),tuple(gmul(x,2) for x in range(8))])
print(grp,'order',len(G),flush=True)
from ame import perms
cutnames=[frozenset(p[:4]) for p,_,_ in perms(8)]
orb=set()
for c in cutnames:
    o=frozenset(frozenset(min(frozenset(g[i] for i in c),frozenset(set(range(8))-set(g[i] for i in c)),key=sorted) ) for g in G)
    orb.add(o)
print('cut orbits sizes',sorted(len(o) for o in orb),flush=True)
fg,ns,N=make(8,4); rng=np.random.default_rng(seed)
def sym(v):
    T=v.reshape([4]*8); acc=np.zeros_like(T)
    for g in G: acc+=np.transpose(T,np.argsort(g))
    return (acc/len(G)).ravel()
def F(y):
    v=y[:N]+1j*y[N:]; s=sym(v); x=np.concatenate([s.real,s.imag]); f,gr=fg(x)
    gs=sym(gr[:N]+1j*gr[N:]); return f-ns, np.concatenate([gs.real,gs.imag])
t0=time.time(); out=[]
while time.time()-t0<budget:
    y0=rng.standard_normal(2*N)
    r=minimize(F,y0,jac=True,method='L-BFGS-B',options={'maxiter':600,'maxcor':30,'gtol':1e-14,'ftol':1e-16})
    out.append(r.fun); print(f"[{time.time()-t0:.0f}s] {grp}: excess {r.fun:.4f} iters {r.nit}",flush=True)
    if r.fun<1e-8: pickle.dump(r.x,open(f'sym_{grp}_{seed}_{len(out)}.pkl','wb')); print('!!! AME candidate',flush=True)
print(grp,'all',np.round(sorted(out),3))
