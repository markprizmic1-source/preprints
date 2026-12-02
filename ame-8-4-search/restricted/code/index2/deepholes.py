import pickle, sys, numpy as np, itertools
from collections import Counter
m=int(sys.argv[1])
elems,codes=pickle.load(open(f'codes_m{m}.pkl','rb'))
X=np.arange(1<<16,dtype=np.int64)
wt=np.zeros(1<<16,int)
for i in range(8): wt+=((X>>(2*i))&3)!=0
low=X[wt<=4]
pc=np.array([bin(i).count('1')&1 for i in range(1<<16)],dtype=np.int64)
def gen_rows(c):
    # coordinate i spanned by elems[c_i]; choose columns p_i,q_i (2 vectors in F2^m per coordinate)
    cols=[]
    for e in c:
        E=elems[e]
        if len(E)==0: cols+=[0,0]
        elif len(E)==1: cols+=[E[0],0]
        else: cols+=[E[0],E[1]]
    rows=[]
    for r in range(m):
        v=0
        for j,col in enumerate(cols):
            if (col>>r)&1: v|=1<<j
        rows.append(v)
    return rows
def nullspace(rows):
    # L = {y: y.r=0 for all rows}; return basis
    # gaussian over F2 on 16-bit
    piv=[]; R=[]
    for r in rows:
        for b,pb in zip(R,piv):
            if (r>>pb)&1: r^=b
        if r:
            p=r.bit_length()-1
            for i in range(len(R)):
                if (R[i]>>p)&1: R[i]^=r
            R.append(r); piv.append(p)
    free=[j for j in range(16) if j not in piv]
    basis=[]
    for f in free:
        v=1<<f
        for b,pb in zip(R,piv):
            if (b>>f)&1: v|=1<<pb
        basis.append(v)
    return basis
res=[]
for ci,c in enumerate(codes):
    rows=gen_rows(c); Lb=nullspace(rows)
    syn=np.zeros(len(low),dtype=np.int64)
    for j,l in enumerate(Lb): syn|=pc[low & l]<<j
    hit=len(np.unique(syn)); ncos=1<<len(Lb)
    res.append(ncos-hit)
print(Counter(res).most_common())
pickle.dump(res,open(f'deep_m{m}.pkl','wb'))
