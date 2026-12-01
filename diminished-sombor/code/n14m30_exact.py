import math, itertools, sys
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
n,m=14,30
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
T=g(3,5)
seqs0=[(5,)*7+(4,)*4+(3,)*3,(5,)*6+(4,)*6+(3,)*2,(5,)*8+(4,)*2+(3,)*4,
 (6,)+(5,)*5+(4,)*5+(3,)*3,(6,)+(5,)*6+(4,)*3+(3,)*4,(6,)+(5,)*7+(4,)+(3,)*5,(5,)*5+(4,)*8+(3,)]
seqs=seqs0
def connected(adj):
    seen={0};st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v);st.append(v)
    return len(seen)==n
for d in seqs:
    vals=sorted(set(d))
    pairs=[(a,b) for i,a in enumerate(vals) for b in vals[i+1:]]
    # enumerate mixed edge count vectors with cost < T (and >0 since connected nonregular)
    maxc=[int(T/g(a,b))+1 for a,b in pairs]
    cands=[]
    for cnt in itertools.product(*[range(c+1) for c in maxc]):
        c=sum(k*g(a,b) for k,(a,b) in zip(cnt,pairs))
        if 0<c<T-1e-12: cands.append((c,cnt))
    cands.sort()
    print(d, 'pairs',pairs,'candidate vectors',len(cands)); sys.stdout.flush()
    found=None
    for c,cnt in cands:
        # SAT: edges x_ij; degree constraints; mixed-class counts exact; forbid other mixed pairs implicitly by counts
        pool=IDPool(); x={}
        for i in range(n):
            for j in range(i+1,n): x[i,j]=x[j,i]=pool.id((i,j))
        cnf=CNF()
        for i in range(n):
            lits=[x[i,j] for j in range(n) if j!=i]
            cnf.extend(CardEnc.equals(lits,d[i],vpool=pool,encoding=EncType.seqcounter).clauses)
        for k,(a,b) in zip(cnt,pairs):
            lits=[x[i,j] for i in range(n) for j in range(n) if i<j and {d[i],d[j]}=={a,b}]
            if k>len(lits): cnf.append([]); continue
            if k==0: cnf.extend([[-l] for l in lits]); continue
            if k==len(lits): cnf.extend([[l] for l in lits]); continue
            cnf.extend(CardEnc.equals(lits,k,vpool=pool,encoding=EncType.seqcounter).clauses)
        if [] in cnf.clauses: continue
        s=Cadical153(bootstrap_with=cnf.clauses)
        # iterate solutions until connected found (add blocking of component cut lazily)
        tries=0
        while s.solve():
            mod=set(l for l in s.get_model() if l>0)
            adj=[[j for j in range(n) if j!=i and x[i,j] in mod] for i in range(n)]
            seen={0};st=[0]
            while st:
                u=st.pop()
                for v in adj[u]:
                    if v not in seen: seen.add(v);st.append(v)
            if len(seen)==n: found=(c,cnt,adj);break
            # cut: some edge must cross (seen, rest)
            S=seen; s.add_clause([x[i,j] for i in S for j in range(n) if j not in S]); tries+=1
        s.delete()
        if found: break
    print('  ->', 'NONE below T' if not found else 'FOUND cost %.6f cnt %s'%(found[0],found[1])); sys.stdout.flush()
    if found: print('  edges',[(i,j) for i in range(n) for j in found[2][i] if i<j])
