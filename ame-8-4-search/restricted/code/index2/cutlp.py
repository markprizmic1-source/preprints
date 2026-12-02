import sys, time, pickle, numpy as np
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
MM=int(sys.argv[1]); args=sys.argv[2:]
sys.argv=[sys.argv[0],str(MM)]
exec(open('deepholes.py').read().split('res=[]')[0])
deep=pickle.load(open(f'deep_m{MM}.pkl','rb'))
Nc=512; N2=Nc*Nc
def fwht(a):
    a=a.copy(); h=1; n=len(a)
    while h<n:
        a=a.reshape(-1,2*h); x=a[:,:h].copy(); y=a[:,h:].copy()
        a[:,:h]=x+y; a[:,h:]=x-y; a=a.reshape(-1); h*=2
    return a
def setup(ci):
    c=codes[ci]; Lb=nullspace(gen_rows(c)); k=len(Lb)
    syn=np.zeros(len(low),dtype=np.int64)
    for j,l in enumerate(Lb): syn|=pc[low & l]<<j
    hit=set(np.unique(syn).tolist()); Z=np.array([s for s in range(1<<k) if s not in hit])
    T=np.arange(1<<k); X_=np.zeros(1<<k,dtype=np.int64)
    for j,l in enumerate(Lb): X_^=((T>>j)&1)*l
    w=np.zeros(1<<k,int)
    for i in range(8): w+=((X_>>(2*i))&3)!=0
    return k,Z,w
def rowsS(rows,Z,k):
    AND=rows[:,None]&Z[None,:]; par=np.zeros(AND.shape,dtype=np.int64)
    for b in range(k): par^=(AND>>b)&1
    return 1-2*par
def run(ci, upper=True, maxit=40, verbose=False):
    k,Z,w=setup(ci); NL=1<<k
    if len(Z) < (1<<(7-MM))-1: return 'parseval',None
    rows=np.where((w>=1)&(w<=4))[0]
    for it in range(maxit):
        S=rowsS(rows,Z,k)
        # vars a>=0 (scaled by 1/N2): A_ub: -S a <= 1 (A>=0); if upper: S a <= NL*Nc/N2 - 1 (A<=Nc)
        Aub=[-S]; bub=[np.ones(len(rows))]
        if upper: Aub.append(S); bub.append(np.full(len(rows),NL*Nc/N2-1))
        Aeq=np.ones((1,len(Z))); beq=[NL*Nc/N2-1]
        r=linprog(np.zeros(len(Z)),A_ub=np.vstack(Aub),b_ub=np.concatenate(bub),A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*len(Z),method='highs')
        if r.status==2: return 'infeasible',(rows,it)
        if r.status!=0: return f'err{r.status}',None
        a=np.zeros(NL); a[Z]=r.x
        A=1+fwht(a)   # NL*A(t)/N2
        viol=np.where((A< -1e-7) | (upper & (A> NL*Nc/N2+1e-7)))[0]
        viol=viol[viol!=0]
        viol=np.setdiff1d(viol,rows)
        if verbose: print(it,len(rows),len(viol),flush=True)
        if len(viol)==0: return 'LPfeasible',None
        order=np.argsort(np.minimum(A[viol], NL*Nc/N2-A[viol]))
        rows=np.concatenate([rows,viol[order[:600]]])
    return 'maxit',None
if __name__=='__main__':
    for ci in map(int,args):
        t=time.time(); print(ci, run(ci,verbose=True)[0], round(time.time()-t,1),flush=True)
