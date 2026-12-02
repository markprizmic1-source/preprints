# Exact Farkas certificates (autocorrelation LP) for m=4,5; stores integer certificates.
import sys, time, pickle, gzip, numpy as np
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
MM=int(sys.argv[1]); part,nparts=int(sys.argv[2]),int(sys.argv[3])
sys.argv=[sys.argv[0],str(MM)]
exec(open('deepholes.py').read().split('res=[]')[0])
deep=pickle.load(open(f'deep_m{MM}.pkl','rb')); need=(1<<(7-MM))-1
Nc=512; N2=Nc*Nc
def setup(ci):
    c=codes[ci]; Lb=nullspace(gen_rows(c)); k=len(Lb)
    syn=np.zeros(len(low),dtype=np.int64)
    for j,l in enumerate(Lb): syn|=pc[low & l]<<j
    hit=set(np.unique(syn).tolist()); Z=np.array([s for s in range(1<<k) if s not in hit])
    T=np.arange(1<<k); X_=np.zeros(1<<k,dtype=np.int64)
    for j,l in enumerate(Lb): X_^=((T>>j)&1)*l
    w=np.zeros(1<<k,int)
    for i in range(8): w+=((X_>>(2*i))&3)!=0
    return k,Z,w,X_
def S_of(rows,Z,k):
    AND=rows[:,None]&Z[None,:]; par=np.zeros(AND.shape,dtype=np.int64)
    for b in range(k): par^=(AND>>b)&1
    return 1-2*par
def certify(ci):
    k,Z,w,X_=setup(ci); NL=1<<k
    rows=np.where((w>=1)&(w<=4))[0]; S=S_of(rows,Z,k)
    # primal: a_z>=0 ; N2 + S_t a >= 0 (t in rows) ; sum a = NL*Nc - N2
    # Farkas: y>=0 (rows), mu: -S^T y + mu*1 >= 0 ; N2*sum(y) + mu*(NL*Nc-N2) < 0
    R=NL*Nc-N2; ny=len(rows); nz=len(Z)
    Aub=np.hstack([S.T.astype(float), -np.ones((nz,1)), np.ones((nz,1))])   # S^T y - mu + s <= 0
    Aeq=np.concatenate([np.full(ny,N2/N2), [R/N2], [0]])[None,:]
    c=np.zeros(ny+2); c[-1]=-1
    r=linprog(c,A_ub=Aub,b_ub=np.zeros(nz),A_eq=Aeq,b_eq=[-1.0],bounds=[(0,None)]*ny+[(None,None),(None,1)],method='highs-ds')
    if r.status!=0: return None
    v=r.x[:-1]
    for dd in (1<<12,1<<16,1<<24,1<<32):
        fr=[Fraction(x).limit_denominator(dd) for x in v]; D=1
        for f in fr: D=lcm(D,f.denominator)
        iv=[int(f*D) for f in fr]; y=np.array(iv[:ny],dtype=object); mu=iv[ny]
        if min(y)<0: continue
        lhs=-(S.T.astype(object)).dot(y)+mu
        obj=N2*sum(y)+mu*R
        if min(lhs)>=0 and obj<0:
            nzI=[i for i in range(ny) if y[i]!=0]
            return {'x':[int(X_[rows[i]]) for i in nzI],'y':[int(y[i]) for i in nzI],'mu':int(mu)}
    return None
res={}; t0=time.time()
for ci in [i for i in range(len(codes)) if deep[i]>=need][part::nparts]:
    res[ci]=certify(ci)
pickle.dump(res,gzip.open(f'certs_m{MM}_{part}.pkl.gz','wb'))
print('done',MM,part,len(res),sum(v is None for v in res.values()),f'{time.time()-t0:.0f}s')
