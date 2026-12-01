import math, itertools, sys, time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
fn=sys.argv[1]; a_,b_=int(sys.argv[2]),int(sys.argv[3])
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
T=g(a_,b_)
seqs=[tuple(map(int,L.split()[1:])) for L in open(fn) if L[0].isdigit() and '.' in L.split()[0]]
for d in seqs:
    n=len(d); vals=sorted(set(d))
    pairs=[(a,b) for i,a in enumerate(vals) for b in vals[i+1:]]
    maxc=[int(T/g(a,b))+1 for a,b in pairs]
    cands=[]
    for cnt in itertools.product(*[range(c+1) for c in maxc]):
        c=sum(k*g(a,b) for k,(a,b) in zip(cnt,pairs))
        if 0<c<=T+1e-12: cands.append((c,cnt))
    cands.sort()
    print(' '.join(map(str,d)),'pairs',pairs,'candidate vectors (cost<=T)',len(cands)); sys.stdout.flush()
    t0=time.time(); hits=[]
    for c,cnt in cands:
        pool=IDPool(); x={}
        for i in range(n):
            for j in range(i+1,n): x[i,j]=x[j,i]=pool.id((i,j))
        cnf=CNF()
        for i in range(n):
            cnf.extend(CardEnc.equals([x[i,j] for j in range(n) if j!=i],d[i],vpool=pool,encoding=EncType.seqcounter).clauses)
        bad=False
        for k,(a,b) in zip(cnt,pairs):
            lits=[x[i,j] for i in range(n) for j in range(i+1,n) if {d[i],d[j]}=={a,b}]
            if k>len(lits): bad=True;break
            if k==0: cnf.extend([[-l] for l in lits])
            elif k==len(lits): cnf.extend([[l] for l in lits])
            else: cnf.extend(CardEnc.equals(lits,k,vpool=pool,encoding=EncType.seqcounter).clauses)
        if bad: continue
        # symmetry breaking-lite: none. Lazy connectivity cuts.
        s=Cadical153(bootstrap_with=cnf.clauses); found=None
        while s.solve():
            mod=set(l for l in s.get_model() if l>0)
            adj=[[j for j in range(n) if j!=i and x[i,j] in mod] for i in range(n)]
            seen={0};st=[0]
            while st:
                u=st.pop()
                for v in adj[u]:
                    if v not in seen: seen.add(v);st.append(v)
            if len(seen)==n: found=adj;break
            s.add_clause([x[i,j] for i in seen for j in range(n) if j not in seen])
        s.delete()
        if found: hits.append((c,cnt)); print('  SAT cost/T=%.6f'%(c/T),cnt); sys.stdout.flush()
    print('  done in %.1fs; connected realizations with cost<=T:'%(time.time()-t0),len(hits))
