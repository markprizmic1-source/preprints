import sys, time, pickle, numpy as np
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
MM=int(sys.argv[1]); args=sys.argv[2:]; INDW=4; STORE={}
sys.argv=[sys.argv[0],str(MM)]
exec(open('deepholes.py').read().split('res=[]')[0])
src=open('cutlp.py').read(); exec(src[src.index("Nc=512"):src.index("def rowsS")])
def cert(ci, upper=True):
    k,Z,w=setup(ci); NL=1<<k
    if len(Z) < (1<<(7-MM))-1: return 'parseval'
    # K_i(z) = sum_{t: w(t)=i} chi_z(t), via FWHT of indicator (integers, exact in float64 for NL<=2^16)
    T=np.arange(NL); X_=np.zeros(NL,dtype=np.int64)
    Lb=nullspace(gen_rows(codes[ci]))
    for j,l in enumerate(Lb): X_^=((T>>j)&1)*l
    # refined class: per coordinate value-class 0 / 1 (in P_i^perp) / 2 (other); P_i = column space of D' at coord i
    rows=gen_rows(codes[ci]); sup=np.zeros(NL,dtype=np.int64)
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
        sup=sup*3+cls
    K=[]; n=[]; clsv=[]
    for S in np.unique(sup):
        if S==0: continue
        ind=(sup==S).astype(np.float64)
        if ind.sum()==0: continue
        n.append(int(ind.sum())); K.append(np.rint(fwht(ind)[Z]).astype(np.int64)); clsv.append(S)
    lowpts=np.where((w>=1)&(w<=INDW))[0]
    for t in lowpts:
        AND=t&Z; par=np.zeros(len(Z),dtype=np.int64)
        for b in range(k): par^=(AND>>b)&1
        K.append(1-2*par); n.append(1)
    K=np.array(K); G=len(K)
    R=Fraction(NL,Nc)-1   # A(0) normalization: sum a = R (a scaled by 1/N2)
    U=Fraction(NL,Nc)-1   # upper: S_t a <= U  (A(t)<=Nc)
    # Farkas vars: Y_i>=0 (lower), V_i>=0 (upper), mu free.
    # need for all z: -sum Y_i K_i(z) + sum V_i K_i(z) + mu >= 0 ; objective sum Y_i n_i + sum V_i n_i U + mu R < 0
    nv=2*G+1
    Mz=np.hstack([K.T.astype(float), -K.T.astype(float), -np.ones((len(Z),1))])  # Y K - V K - mu <= 0
    if not upper: Mz[:,G:2*G]=0
    c=np.concatenate([n, np.array(n)*float(U), [float(R)]])
    bounds=[(0,1)]*(2*G)+[(None,None)]
    if not upper: bounds[G:2*G]=[(0,0)]*G
    r=linprog(c,A_ub=Mz,b_ub=np.zeros(len(Z)),bounds=bounds,method='highs-ipm')
    if r.status!=0 or r.fun>-1e-9: return f'nocert({r.fun:.3g})'
    # margin re-solve: maximize s with Mz x + s <= 0, c.x <= -1e-3*|fun| , vars as before
    Mz2=np.hstack([Mz,np.ones((len(Z),1))]); c2=np.zeros(Mz2.shape[1]); c2[-1]=-1
    Aub2=np.vstack([Mz2, np.concatenate([c,[0]])[None,:]]); bub2=np.concatenate([np.zeros(len(Z)),[r.fun/2]])
    r2=linprog(c2,A_ub=Aub2,b_ub=bub2,bounds=bounds+[(None,1)],method='highs-ds')
    if r2.status==0: r=type('R',(),{'x':r2.x[:-1],'fun':r.fun})()
    for dd in (1<<10,1<<16,1<<24,1<<32):
        fr=[Fraction(x).limit_denominator(dd) for x in r.x]; D=1
        for f in fr: D=lcm(D,f.denominator)
        v=[int(f*D) for f in fr]; Y=np.array(v[:G],dtype=object); V=np.array(v[G:2*G],dtype=object); mu=v[2*G]
        if min(Y)<0 or min(V)<0: continue
        ok=True
        lhs=(-(K.T.astype(object)).dot(Y)+(K.T.astype(object)).dot(V)+mu)
        if min(lhs)<0: continue
        obj=sum(Y[i]*n[i] for i in range(G))+sum(V[i]*n[i] for i in range(G))*U+mu*R
        if obj<0:
            nc=len(clsv); yv={}; uv={}
            pos={S:i for i,S in enumerate(clsv)}
            for t in range(1,NL):
                i=pos[sup[t]]
                if Y[i]: yv[t]=yv.get(t,0)+int(Y[i])
                if V[i]: uv[t]=uv.get(t,0)+int(V[i])
            for j,t in enumerate(lowpts):
                if Y[nc+j]: yv[int(t)]=yv.get(int(t),0)+int(Y[nc+j])
                if V[nc+j]: uv[int(t)]=uv.get(int(t),0)+int(V[nc+j])
            STORE[ci]={'x':[int(X_[t]) for t in yv],'y':list(yv.values()),'xu':[int(X_[t]) for t in uv],'yu':list(uv.values()),'mu':int(mu)}
            return 'OK'
    return f'roundfail({r.fun:.3g})'

if __name__=='__main__':
    import gzip
    mode=args[0]; STORE={}
    res3={int(l.split()[0]):l.split()[1] for l in open('/home/claude/preprints/ame-8-4-search/restricted/code/index2/results/m3_certs.txt')}
    if mode=='ref': ids=[i for i,v in res3.items() if v=='OK(class-certificate)']; INDW=0
    else: ids=[i for i,v in res3.items() if v=='OK(hybrid-certificate)']; INDW=4
    t0=time.time(); bad=[]
    for ci in ids:
        r=cert(ci)
        if r!='OK': bad.append((ci,r))
    pickle.dump(STORE,gzip.open(f'certs_m3{mode}.pkl.gz','wb'))
    print(mode,len(ids),'stored',len(STORE),'bad',bad,f'{time.time()-t0:.0f}s')
