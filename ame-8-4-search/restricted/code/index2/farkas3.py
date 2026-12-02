# m=4 LP without assuming A1=A2=0: A(t)>=0 for wt<=4 (t!=0), A(0)=Nc, sum_{wt1,2} A(t) <= Nc*B12, sum_{wt3} A(t) <= Nc*B3
import sys, time, pickle, numpy as np
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
MM=int(sys.argv[1]); part,nparts=int(sys.argv[2]),int(sys.argv[3]); lim=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
sys.argv=[sys.argv[0],str(MM)]
exec(open('deepholes.py').read().split('res=[]')[0])
deep=pickle.load(open(f'deep_m{MM}.pkl','rb')); need=(1<<(7-MM))-1
B12=1; B3=Fraction(14,3)  # Delsarte: A1+A2<=1, A3<=14/3 (checked numerically above)
def build(ci):
    c=codes[ci]; Lb=nullspace(gen_rows(c)); k=len(Lb)
    syn=np.zeros(len(low),dtype=np.int64)
    for j,l in enumerate(Lb): syn|=pc[low & l]<<j
    hit=set(np.unique(syn).tolist()); Z=np.array([s for s in range(1<<k) if s not in hit])
    T=np.arange(1<<k); X_=np.zeros(1<<k,dtype=np.int64)
    for j,l in enumerate(Lb): X_^=((T>>j)&1)*l
    w=np.zeros(1<<k,int)
    for i in range(8): w+=((X_>>(2*i))&3)!=0
    rows=np.where(w<=4)[0]
    AND=rows[:,None]&Z[None,:]; par=np.zeros(AND.shape,dtype=np.int64)
    for b in range(k): par^=(AND>>b)&1
    return (1-2*par), w[rows], 1<<k
def certify(ci):
    S,wr,NL=build(ci); Nc=512; N2=Nc*Nc
    # NL*A(t) = N2 + S_t a.  Constraints (integer-scaled by NL... use form G a <= h, E a = e)
    G=[];h=[]
    for i in np.where(wr>=1)[0]: G.append(-S[i]); h.append(N2)                  # A(t)>=0
    s12=S[(wr==1)|(wr==2)].sum(0); n12=int(((wr==1)|(wr==2)).sum())
    pass
    s3=S[wr==3].sum(0); n3=int((wr==3).sum())
    pass
    E=S[wr==0]; e=[NL*Nc-N2]
    G=np.array(G,dtype=np.int64); den=3
    hi=np.array([int(Fraction(x)*den) for x in h],dtype=object); ei=np.array([e[0]*den],dtype=object)
    Gi=(G*den); Ei=(E*den)
    ny,nz=G.shape
    M=np.hstack([G.T,E.T]).astype(float)   # Farkas: G^T y + E^T mu >= 0, h.y + e.mu < 0, y>=0
    Aub=np.hstack([-M,np.ones((nz,1))]); bub=np.zeros(nz)
    sc=float(N2)
    Aeq=np.concatenate([np.array([float(x) for x in h])/sc,np.array(e,float)/sc,[0]])[None,:]
    c=np.zeros(ny+1+1); c[-1]=-1
    r=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=[-1.0],bounds=[(0,None)]*ny+[(None,None)]+[(None,1)],method='highs-ds')
    if r.status==2: return 'FEASIBLE?'   # Farkas system infeasible => primal feasible
    if r.status!=0: return f'err{r.status}'
    v=r.x[:-1]; tt=r.x[-1]
    for dd in (1<<16,1<<24,1<<32,1<<40):
        fr=[Fraction(x).limit_denominator(dd) for x in v]; D=1
        for f in fr: D=lcm(D,f.denominator)
        iv=np.array([int(f*D) for f in fr],dtype=object); y=iv[:ny]; mu=iv[ny:]
        if any(t<0 for t in y): continue
        lhs=G.T.astype(object).dot(y)+E.T.astype(object).dot(mu)
        obj=hi.dot(y)+ei.dot(mu)
        if min(lhs)>=0 and obj<0: return f'OK(t={tt:.1e})'
    return f'fail(t={tt:.1e})'
ids=[i for i in range(len(codes)) if deep[i]>=need][part::nparts][:lim]
out=open(f'fk3_{MM}_{part}.txt','w'); t0=time.time()
for i in ids:
    out.write(f'{i} {certify(i)}\n'); out.flush()
print('done',time.time()-t0)
