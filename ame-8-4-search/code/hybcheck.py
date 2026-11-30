import numpy as np, itertools
from ame import perms
rng=np.random.default_rng(5); P=perms(8)
def chi(tp,tq,par_pq,par_qp,x,y):
    # returns phase exponent in units of 2pi/4
    if tp==1 and tq==1: return (par_pq*x*y)%4
    if tp==0 and tq==0:
        M=par_pq; x0,x1=x&1,x>>1; y0,y1=y&1,y>>1
        # x^T M y with M bits m00,m01,m10,m11
        v=(M&1)*x0*y0 ^ ((M>>1)&1)*x0*y1 ^ ((M>>2)&1)*x1*y0 ^ ((M>>3)&1)*x1*y1
        return 2*v
    if tp==1 and tq==0:
        c=par_pq; d=((c&1)*(y&1)) ^ (((c>>1)&1)*((y>>1)&1)); return (2*(x&1)*d)%4
    c=par_qp; d=((c&1)*(x&1)) ^ (((c>>1)&1)*((x>>1)&1)); return (2*(y&1)*d)%4
X=np.array(list(itertools.product(range(4),repeat=8)))
for trial in range(4):
    nz4=rng.integers(0,9); t=[1 if p<nz4 else 0 for p in range(8)]
    par=np.zeros((8,8),int)
    for p,q in itertools.combinations(range(8),2):
        if t[p]==1 and t[q]==1: par[p,q]=rng.integers(4)
        elif t[p]==0 and t[q]==0: M=rng.integers(16); par[p,q]=M; par[q,p]=(M&1)|(((M>>2)&1)<<1)|(((M>>1)&1)<<2)|(M&8)
        elif t[p]==1: par[p,q]=rng.integers(4)
        else: par[q,p]=rng.integers(4)
    k=np.zeros(len(X),int)
    for p,q in itertools.combinations(range(8),2):
        k=(k+np.vectorize(lambda a,b: chi(t[p],t[q],par[p,q],par[q,p],a,b))(X[:,p],X[:,q]))%4
    psi=(1j**k)/256; T=psi.reshape([4]*8)
    ex=sum(256*np.vdot(R:=(T.transpose(pp).reshape(256,-1)@T.transpose(pp).reshape(256,-1).conj().T),R).real-1 for pp,_,_ in P)
    # image formula
    def contrib(p,q,y):
        if t[p]==1 and t[q]==1: return (par[min(p,q),max(p,q)]*y)%4
        if t[p]==0 and t[q]==0:
            M=par[p,q]; y0,y1=y&1,y>>1; r0=((M&1)&y0)^(((M>>1)&1)&y1); r1=(((M>>2)&1)&y0)^(((M>>3)&1)&y1); return r0|(r1<<1)
        if t[p]==1: c=par[p,q]; d=((c&1)&(y&1))^(((c>>1)&1)&((y>>1)&1)); return (2*d)%4
        c=par[q,p]; return c if (y&1) else 0
    ex2=0
    for pp,_,_ in P:
        S=list(pp[:4]); Sc=list(pp[4:]); seen=set()
        for ys in itertools.product(range(4),repeat=4):
            v=[]
            for p in S:
                acc=0
                for q,y in zip(Sc,ys):
                    c=contrib(p,q,y); acc=(acc+c)%4 if t[p]==1 else acc^c
                v.append(acc)
            seen.add(tuple(v))
        ex2+=256//len(seen)-1
    print('nz4',nz4,'explicit excess',round(ex,6),' image formula',ex2)
