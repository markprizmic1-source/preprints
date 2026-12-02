import itertools, pickle
m=3
src=open('classm.py').read().split('t0=time.time()')[0].replace('m=int(sys.argv[1])','m=3')
exec(src)
_,reps=pickle.load(open('codes_m3.pkl','rb'))
# all invertible 3x3 matrices acting on F2^3 (as ints)
def apply(Mcols,v):
    r=0
    for j in range(3):
        if (v>>j)&1: r^=Mcols[j]
    return r
mats=[]
for cs in itertools.product(range(1,8),repeat=3):
    if len(set([cs[0],cs[1],cs[2],cs[0]^cs[1],cs[0]^cs[2],cs[1]^cs[2],cs[0]^cs[1]^cs[2]]))==7: mats.append(cs)
assert len(mats)==168
eidx={E:i for i,E in enumerate(elems)}
def img(M,e):
    E=elems[e]; return eidx[tuple(sorted(apply(M,p) for p in E))]
mass=0
from fractions import Fraction
for c in reps:
    stab=sum(1 for M in mats if tuple(sorted(img(M,e) for e in c))==c)
    mass+=Fraction(168,stab)
cnt=0
for conf in itertools.combinations_with_replacement(range(len(elems)),8):
    if ok(conf) and rank(conf)==3: cnt+=1
print('labelled valid multisets:',cnt,' mass formula:',mass, 'MATCH' if mass==cnt else 'MISMATCH')
