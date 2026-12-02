import itertools, pickle, numpy as np
from fractions import Fraction
src=open('classm.py').read().split('t0=time.time()')[0].replace('m=int(sys.argv[1])','m=4')
exec(src)
_,reps=pickle.load(open('codes_m4.pkl','rb'))
mats=[]
for cs in itertools.product(range(1,16),repeat=4):
    span={0}
    for c in cs: span|={s^c for s in span}
    if len(span)==16: mats.append(cs)
assert len(mats)==20160
def apply(M,v):
    r=0
    for j in range(4):
        if (v>>j)&1: r^=M[j]
    return r
eidx={E:i for i,E in enumerate(elems)}
img=np.array([[eidx[tuple(sorted(apply(M,p) for p in E))] for E in elems] for M in mats],dtype=np.int16)
mass=Fraction(0)
for c in reps:
    I=np.sort(img[:,list(c)],axis=1)
    stab=int((I==np.array(c)).all(1).sum())
    mass+=Fraction(20160,stab)
print('mass',mass)
# export element data for C counter: for each element, bitmask of hyperplanes containing it, and its span vectors
H=[f for f in pts]
with open('m4elems.txt','w') as f:
    f.write(f'{len(elems)} {len(H)}\n')
    for E in elems:
        mask=0
        for hi,h in enumerate(H):
            if all(bin(h&p).count('1')%2==0 for p in E): mask|=1<<hi
        vs=list(E)+[0]*(3-len(E))
        f.write(f'{mask} {len(E)} {vs[0]} {vs[1]} {vs[2]}\n')
