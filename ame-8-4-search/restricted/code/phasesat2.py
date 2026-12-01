import itertools, sys, time, pickle
import numpy as np
from pysat.formula import IDPool
from pysat.solvers import Cadical153
FORB=[t for t in itertools.product(range(4),repeat=4) if not (t.count(0)==t.count(2) and t.count(1)==t.count(3))]
def support_from_cols(cols,n):
    # cols[i]=(p,q) in F2^m ; C = {x in F2^{2n}: sum x_{2i}p_i + x_{2i+1} q_i = 0}
    vecs=[]
    for (p,q) in cols: vecs+= [p,q]
    X=np.arange(1<<(2*n),dtype=np.int64); acc=np.zeros_like(X)
    for j,v in enumerate(vecs): acc^=((X>>j)&1)*v
    return X[acc==0].tolist()
def blocks(C,n):
    h=n//2; out=[]
    for S in itertools.combinations(range(n),h):
        if 0 not in S: continue
        mS=sum(3<<(2*i) for i in S); mSc=((1<<(2*n))-1)^mS
        K=[x for x in C if x&mS==0]; Kp=[x for x in C if x&mSc==0]
        lam=len(K); assert len(Kp)==lam
        done=set()
        for x0 in C:
            if x0 in done: continue
            B=[[x0^u^v for v in K] for u in Kp]
            for r in B: done.update(r)
            out.append(B)
    return out,lam
def build(C,n,real=False):
    pool=IDPool(); cl=[]
    B0={x:pool.id(('b0',x)) for x in C}; B1={x:pool.id(('b1',x)) for x in C}
    if real: cl+= [[-B0[x]] for x in C]
    # gauge fixing: local diagonal phases k(x) -> k(x) + sum_i g_i(x_i) (+ global). Fix k=0 on points whose
    # indicator vectors (one-hot of x_i over all i, plus constant) are independent mod 2.
    basis=[]
    for x in C:
        v=1
        for i in range(n):
            s_=(x>>(2*i))&3; v|=1<<(1+4*i+s_)
        w=v
        for b in basis: w=min(w,w^b)
        if w:
            basis.append(w); cl.append([-B0[x]]); cl.append([-B1[x]])
    build.ngauge=len(basis)
    D={}
    def diff(x,y):
        if (x,y) in D: return D[(x,y)]
        a0,a1,c0,c1=B0[x],B1[x],B0[y],B1[y]
        d0=pool.id(('d0',x,y)); d1=pool.id(('d1',x,y)); br=pool.id(('br',x,y))
        cl.extend([[-d0,a0,c0],[-d0,-a0,-c0],[d0,-a0,c0],[d0,a0,-c0],[-br,-a0],[-br,c0],[br,a0,-c0]])
        for s in itertools.product([0,1],repeat=4):
            va1,vc1,vbr,vd=s
            if vd!=(va1^vc1^vbr): cl.append([(-a1 if va1 else a1),(-c1 if vc1 else c1),(-br if vbr else br),(-d1 if vd else d1)])
        D[(x,y)]=(d0,d1); return d0,d1
    bl,lam=blocks(C,n); assert lam==4
    for B in bl:
        for r1,r2 in itertools.combinations(range(4),2):
            ds=[diff(B[r1][j],B[r2][j]) for j in range(4)]
            for t in FORB:
                c=[]
                for (d0,d1),v in zip(ds,t): c.append(-d0 if v&1 else d0); c.append(-d1 if v>>1 else d1)
                cl.append(c)
    return cl,B0,B1
def verify(C,n,B0,B1,m):
    mm=set(l for l in m if l>0); N=4**n
    psi=np.zeros(1<<(2*n),complex)
    for x in C: psi[x]=1j**((B0[x] in mm)+2*(B1[x] in mm))
    psi/=np.linalg.norm(psi)
    # x bits: symbol i = bits (2i,2i+1) -> value; build tensor [4]*n with axis i = symbol i
    T=psi.reshape([4]*n)[tuple([slice(None)]*n)]   # index = sum s_i 4^i -> reshape gives axis0 = symbol n-1
    T=T.transpose(list(range(n))[::-1])
    from ame import perms, residual
    return residual(T,4,n,perms(n))
if __name__=='__main__':
    t0=time.time()
    # positive control n=6: hexacode-type additive support of size 4^3*4=256: dual D additive [6,1,?]... use random codelines in PG(1..)?
    n=6
    # D: additive code of dim 2 (binary) with min weight >= 4 (dual distance 4 => C strength 3, index 4)
    import random; rng=random.Random(0)
    for trial in range(2000):
        cols=[(rng.randrange(1,16),rng.randrange(1,16)) for _ in range(n)]
        if any(p==q for p,q in cols): continue
        ok=True
        for m in range(1,16):
            w=sum(1 for p,q in cols if (bin(m&p).count('1')&1) or (bin(m&q).count('1')&1))
            if w<4: ok=False
        if ok: break
    C=support_from_cols(cols,n); print('control n=6 support size',len(C),f'{time.time()-t0:.1f}s',flush=True)
    for real in (True,False):
        cl,B0,B1=build(C,n,real); t1=time.time(); s=Cadical153(bootstrap_with=cl); r=s.solve()
        print(f' real={real}: clauses {len(cl)}, SAT={r}, solve {time.time()-t1:.1f}s',flush=True)
        if r: print('   verified AME(6,4) residual:',verify(C,n,B0,B1,s.get_model()))
