# Restricted Farkas certificates with dual weights constant on "signature" classes:
# signature(x) = for each coordinate type (zero / point / line subspace P_i), counts of coordinates whose
# value is 0 / in P_i^perp\{0} / other.  Any nonnegative weights give a valid certificate.
import sys, time, pickle, gzip, numpy as np
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
MM=int(sys.argv[1]); ids=[int(a) for a in sys.argv[2:]]
sys.argv=['x',str(MM)]
exec(open('deepholes.py').read().split('res=[]')[0])
src=open('cutlp.py').read(); exec(src[src.index("Nc=512"):src.index("def rowsS")])
STORE={}
def cert(ci, INDW=0):
    k,Z,w=setup(ci); NL=1<<k
    Lb=nullspace(gen_rows(codes[ci])); T=np.arange(NL); X_=np.zeros(NL,dtype=np.int64)
    for j,l in enumerate(Lb): X_^=((T>>j)&1)*l
    rows=gen_rows(codes[ci]); sig=np.zeros(NL,dtype=np.int64)
    ctype=[]
    for i in range(8):
        P=set()
        for mm in range(1<<len(rows)):
            v=0
            for r_,row in enumerate(rows):
                if (mm>>r_)&1: v^=row
            P.add((v>>(2*i))&3)
        ctype.append(len(P))   # 1 zero, 2 point, 4 line
    base=9
    for i in range(8):
        P=set()
        for mm in range(1<<len(rows)):
            v=0
            for r_,row in enumerate(rows):
                if (mm>>r_)&1: v^=row
            P.add((v>>(2*i))&3)
        perp=[u for u in range(1,4) if all(bin(u&p).count('1')%2==0 for p in P)]
        ti=(X_>>(2*i))&3
        cls=np.where(ti==0,0,np.where(np.isin(ti,perp),1,2))
        slot={1:0,2:3,4:6}[ctype[i]]+cls     # 9 slots: (type,cls)
        sig+= (base**slot)   # counts encoded in base 9 (<=8 per slot)
        sig-= 0
    # NOTE sig above adds base**slot per coordinate -> counts per slot in base-9 digits
    K=[]; n=[]; clsv=[]
    for S in np.unique(sig[1:]):
        ind=(sig==S).astype(np.float64); ind[0]=0
        if ind.sum()==0: continue
        n.append(int(ind.sum())); K.append(np.rint(fwht(ind)[Z]).astype(np.int64)); clsv.append(S)
    lowpts=np.where((w>=1)&(w<=INDW))[0]
    for t in lowpts:
        AND=t&Z; par=np.zeros(len(Z),dtype=np.int64)
        for b in range(k): par^=(AND>>b)&1
        K.append(1-2*par); n.append(1)
    K=np.array(K); G=len(K)
    R=Fraction(NL,Nc)-1; U=R
    Mz=np.hstack([K.T.astype(float), -K.T.astype(float), -np.ones((len(Z),1))])
    c=np.concatenate([n, np.array(n)*float(U), [float(R)]])
    bounds=[(0,1)]*(2*G)+[(None,None)]
    r=linprog(c,A_ub=Mz,b_ub=np.zeros(len(Z)),bounds=bounds,method='highs-ds')
    if r.status!=0 or r.fun>-1e-9: return f'nocert({r.fun:.3g}) G={G}'
    Mz2=np.hstack([Mz,np.ones((len(Z),1))]); c2=np.zeros(Mz2.shape[1]); c2[-1]=-1
    Aub2=np.vstack([Mz2, np.concatenate([c,[0]])[None,:]]); bub2=np.concatenate([np.zeros(len(Z)),[r.fun/2]])
    r2=linprog(c2,A_ub=Aub2,b_ub=bub2,bounds=bounds+[(None,1)],method='highs-ds')
    x=r2.x[:-1] if r2.status==0 else r.x
    for dd in (1<<10,1<<16,1<<24,1<<32,1<<40):
        fr=[Fraction(v).limit_denominator(dd) for v in x]; D=1
        for f in fr: D=lcm(D,f.denominator)
        v=[int(f*D) for f in fr]; Y=np.array(v[:G],dtype=object); V=np.array(v[G:2*G],dtype=object); mu=v[2*G]
        if min(Y)<0 or min(V)<0: continue
        lhs=(-(K.T.astype(object)).dot(Y)+(K.T.astype(object)).dot(V)+mu)
        if min(lhs)<0: continue
        obj=sum(Y[i]*n[i] for i in range(G))+sum(V[i]*n[i] for i in range(G))*U+mu*R
        if obj<0:
            nc=len(clsv); pos={S:i for i,S in enumerate(clsv)}; yv={}; uv={}
            for t in range(1,NL):
                i=pos[sig[t]]
                if Y[i]: yv[t]=yv.get(t,0)+int(Y[i])
                if V[i]: uv[t]=uv.get(t,0)+int(V[i])
            for j,t in enumerate(lowpts):
                if Y[nc+j]: yv[int(t)]=yv.get(int(t),0)+int(Y[nc+j])
                if V[nc+j]: uv[int(t)]=uv.get(int(t),0)+int(V[nc+j])
            STORE[ci]={'x':[int(X_[t]) for t in yv],'y':list(yv.values()),'xu':[int(X_[t]) for t in uv],'yu':list(uv.values()),'mu':int(mu)}
            return f'OK G={G}'
    return f'roundfail G={G}'
if __name__=='__main__':
    for ci in ids:
        t=time.time(); print(MM,ci,cert(ci),round(time.time()-t,1),flush=True)
    pickle.dump(STORE,gzip.open(f'certs_orb_m{MM}_{"_".join(map(str,ids))}.pkl.gz','wb'))
