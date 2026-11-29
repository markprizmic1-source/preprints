import itertools
L,H=8,35; E=list(range(L,H+1))
def lit(a,b):  # canonical literal: ('+'/'-', min,max)
    return (a,b,1) if a<b else (b,a,-1)
def canon(c): return tuple(sorted(c))
# encoder 1 (seam_min_cert.py logic, replayed by pair keys)
A=set()
for a,b,c in itertools.combinations(E,3):
    A.add(canon([lit(b,a) if True else 0, lit(c,b), lit(a,c)]) if False else canon([(a,b,-1),(b,c,-1),(a,c,1)]))
    A.add(canon([(a,b,1),(b,c,1),(a,c,-1)]))
for x0 in E:
    for d in range(1,H):
        ap=[x0+k*d for k in range(4)]
        if ap[3]>H: break
        A.add(canon([(ap[0],ap[1],-1),(ap[1],ap[2],-1),(ap[2],ap[3],-1)]))
        A.add(canon([(ap[0],ap[1],1),(ap[1],ap[2],1),(ap[2],ap[3],1)]))
for p in range(1,8):
    for q in range(8):
        z,z2=2*p+q,3*p+2*q
        if L<=z and z2<=H: A.add(canon([lit(z2,z)]))
# encoder 2 (red-team seam_indep.py logic)
def v(a,b): return lit(a,b)
def neg(l): return (l[0],l[1],-l[2])
B=set()
for a,b,c in itertools.permutations(E,3):
    B.add(canon([neg(v(a,b)),neg(v(b,c)),v(a,c)]))
for x in E:
    for d in range(1,(H-x)//3+1):
        t=[x,x+d,x+2*d,x+3*d]
        B.add(canon([neg(v(t[0],t[1])),neg(v(t[1],t[2])),neg(v(t[2],t[3]))]))
        B.add(canon([v(t[0],t[1]),v(t[1],t[2]),v(t[2],t[3])]))
pairs=sorted({(2*p+q,3*p+2*q) for p in range(1,8) for q in range(8) if 2*p+q>=8 and 3*p+2*q<=35})
for z,zp in pairs: B.add(canon([v(zp,z)]))
print(len(A),len(B),A==B)
# also check the actual cnf file equals A via its var numbering (seam_min_cert assigns ids in creation order)
