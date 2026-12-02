# torus solvability of rectangle phase equations: theta(x)-theta(sx)-theta(tx)+theta(stx) = 1/2 mod 1
import itertools, numpy as np
J=30; MOD=1<<J
def rect_rows(C,n):
    t=n//2; idx={x:i for i,x in enumerate(C)}; rows=set(); full=(1<<(2*n))-1
    for S in itertools.combinations(range(n),t):
        if 0 not in S: continue
        mS=sum(3<<(2*i) for i in S); mSc=full^mS
        byS={}; bySc={}
        for x in C: byS.setdefault(x&mS,[]).append(x); bySc.setdefault(x&mSc,[]).append(x)
        for x in C:
            y=[u for u in byS[x&mS] if u!=x][0]; z=[u for u in bySc[x&mSc] if u!=x][0]
            w=(z&mS)|(y&mSc)
            if w not in idx: return None  # not rectangle
            key=frozenset((x,w)),frozenset((y,z))
            k2=tuple(sorted([tuple(sorted(key[0])),tuple(sorted(key[1]))]))
            rows.add((k2,idx[x],idx[y],idx[z],idx[w]))
    # dedupe by rectangle
    seen={}; out=[]
    for k2,a,b,c,d in rows:
        if k2 in seen: continue
        seen[k2]=1; out.append((a,b,c,d))
    return out
def v2(a):
    a=np.where(a==0,MOD,a)
    return np.log2(a & -a).astype(int)
def solvable(C,n,mod2only=False,want=False):
    R=rect_rows(C,n)
    if R is None: return None
    m=len(R); N=len(C)
    A=np.zeros((m,N),dtype=np.int64)
    for r,(a,b,c,d) in enumerate(R):
        A[r,a]+=1; A[r,b]-=1; A[r,c]-=1; A[r,d]+=1
    A%=MOD; bvec=np.full(m,MOD//2,dtype=np.int64)
    rowsleft=np.arange(m); colsleft=np.arange(N)
    M=A.copy(); b=bvec.copy(); Vt=np.eye(N,dtype=np.int64); piv=[]
    r0=0
    while True:
        sub=M[r0:,:]
        if sub.size==0 or not sub.any(): break
        # find min valuation entry
        nz=sub!=0
        val=np.full(sub.shape,99); val[nz]=v2(sub[nz])
        i,j=np.unravel_index(np.argmin(val),val.shape); i+=r0; vmin=val.min()
        # swap rows i<->r0, cols j<->r0
        M[[r0,i]]=M[[i,r0]]; b[[r0,i]]=b[[i,r0]]
        M[:,[r0,j]]=M[:,[j,r0]]; Vt[:,[r0,j]]=Vt[:,[j,r0]]
        p=int(M[r0,r0]); u=int(p)>>int(vmin); uinv=pow(u,-1,MOD)
        # eliminate rows below
        col=M[r0+1:,r0]
        f=((col>>int(vmin))*uinv)%MOD
        M[r0+1:,:]=(M[r0+1:,:]-np.outer(f,M[r0,:]) % MOD)%MOD
        b[r0+1:]=(b[r0+1:]-f*b[r0])%MOD
        # column ops: clear row r0 to the right (valuations >= vmin)
        rowp=M[r0,r0+1:]
        g=((rowp>>int(vmin))*uinv)%MOD
        M[:,r0+1:]=(M[:,r0+1:]-np.outer(M[:,r0],g)%MOD)%MOD
        Vt[:,r0+1:]=(Vt[:,r0+1:]-np.outer(Vt[:,r0],g)%MOD)%MOD
        piv.append((vmin,u))
        if b[r0] % (1<<int(vmin)) !=0: return False
        r0+=1
        if r0>=min(M.shape): break
    ok=bool(not (b[r0:]%MOD).any())
    if not want or not ok: return ok
    # diagonal system: piv i: 2^v u y_i = b_i ; x = Vt y
    y=np.zeros(N,dtype=object)
    for i,(v,u) in enumerate(piv): y[i]=((int(b[i])>>int(v))*pow(u,-1,MOD))%MOD
    x=(Vt.astype(object).dot(y))%MOD
    return ok,[int(t) for t in x]
