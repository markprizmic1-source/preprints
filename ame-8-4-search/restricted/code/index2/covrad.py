import pickle, numpy as np
codes=pickle.load(open('codes835.pkl','rb'))
lines=[]; seen=set()
for a in range(1,64):
    for b in range(a+1,64):
        L=tuple(sorted((a,b,a^b)))
        if L not in seen: seen.add(L); lines.append(L)
X=np.arange(1<<16)
wt=np.zeros(1<<16,int)
for i in range(8): wt+=((X>>(2*i))&3)!=0
res={}
for ci,c in enumerate(codes):
    cols=[]
    for li in c: p,q,_=lines[li]; cols+=[p,q]
    # syndrome map F2^16 -> F2^6 (dual code D = row space of G (6x16)); cosets of D correspond to ... 
    # D = {mG}; cosets of D in F2^16: need covering radius of D: max over y of min_{d in D} wt(y+d)
    G=np.zeros((6,16),int)
    for j,col in enumerate(cols):
        for r in range(6): G[r,j]=(col>>r)&1
    Dw=[]
    for m in range(64):
        v=0
        for j in range(16):
            if sum(((m>>r)&1)*G[r,j] for r in range(6))%2: v|=1<<j
        Dw.append(v)
    best=np.full(1<<16,99)
    for d in Dw: best=np.minimum(best,wt[X^d])
    cr=best.max(); res[ci]=cr
from collections import Counter
print(Counter(res.values()))
pickle.dump(res,open('covrad.pkl','wb'))
