"""Enumerate supports C in Z4^n (n=2h) with: every h-set of coords sees each tuple exactly twice (OA index 2, strength h),
and for every balanced cut the support decomposes into rectangles (row pairs share 0 or 2 columns).
Test whether each solution is additive (affine F2-subspace, labeling-independent since S4 = AGL(2,2))."""
import itertools, sys, time
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
n=int(sys.argv[1]); h=n//2; maxsol=int(sys.argv[2])
pts=list(itertools.product(range(4),repeat=n)); idx={p:i+1 for i,p in enumerate(pts)}
pool=IDPool(start_from=len(pts)+1); cnf=CNF()
for T in itertools.combinations(range(n),h):
    groups={}
    for p in pts: groups.setdefault(tuple(p[t] for t in T),[]).append(idx[p])
    for lits in groups.values():
        enc=CardEnc.equals(lits=lits,bound=2,vpool=pool,encoding=EncType.seqcounter); cnf.extend(enc.clauses)
cuts=[S for S in itertools.combinations(range(n),h) if 0 in S]
for S in cuts:
    Sc=[i for i in range(n) if i not in S]
    rows=list(itertools.product(range(4),repeat=h)); cols=rows
    def P(a,c):
        x=[0]*n
        for i,s in enumerate(S): x[s]=a[i]
        for i,s in enumerate(Sc): x[s]=c[i]
        return idx[tuple(x)]
    for a,b in itertools.combinations(rows,2):
        r=pool.id(('r',S,a,b))
        for c in cols:
            cnf.append([-P(a,c),-P(b,c),r])
        for d in cols:
            cnf.append([-r,-P(a,d),P(b,d)]); cnf.append([-r,P(a,d),-P(b,d)])
print('vars',pool.top,'clauses',len(cnf.clauses),flush=True)
def additive(C):
    enc=set(sum(v<<(2*i) for i,v in enumerate(p)) for p in C)
    L=list(enc)
    base=L[0]; S={x^base for x in L}
    for x in S:
        for y in S:
            if x^y not in S: return False
    return True
s=Cadical153(bootstrap_with=cnf.clauses); nsol=0; nadd=0; t0=time.time()
while nsol<maxsol and s.solve():
    m=s.get_model(); C=[pts[i] for i in range(len(pts)) if m[i]>0]
    nsol+=1; ad=additive(C); nadd+=ad
    s.add_clause([-idx[p] for p in C])
    if nsol<=3 or not ad: print(f'solution {nsol}: |C|={len(C)} additive={ad}',flush=True)
print(f'n={n}: {nsol} solutions found (cap {maxsol}), additive {nadd}; {time.time()-t0:.0f}s')
