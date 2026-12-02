# Exact DSO_min(m,n) via threshold-filtered degree sequences + SAT over mixed-edge count vectors.
import math, sys, subprocess, time, itertools
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
n,m=int(sys.argv[1]),int(sys.argv[2]); UB=float(sys.argv[3]) if len(sys.argv)>3 else None
r,s=divmod(2*m,n)
if UB is None:
    q=n-1-r; best=1e9
    for seed in (1,2,3):
        out=subprocess.run(['/home/claude/dense/dsoann',str(n),str(q),str(s),str(seed),'300000'],capture_output=True,text=True).stdout
        try: best=min(best,float(out.split('best_eps/c=')[1].split()[0]))
        except Exception: pass
    UB=best*g(r,r+1)+1e-12
def partitions(total,k,maxv):
    if k==0:
        if total==0: yield ()
        return
    for v in range(min(maxv,total-(k-1)),0,-1):
        if v*k<total: break
        for rest in partitions(total-v,k-1,v): yield (v,)+rest
def graphical(d):
    S=0
    for k in range(1,len(d)+1):
        S+=d[k-1]
        if S>k*(k-1)+sum(min(x,k) for x in d[k:]): return False
    return True
def emins(d):
    lo,hi=min(d),max(d); em={}
    for t in range(lo+1,hi+1):
        H=[x for x in d if x>=t]; h=len(H)
        e=max(1,sum(max(0,x-(h-1)) for x in H))
        if (sum(H)-e)%2: e+=1
        em[t]=e
    return em
def LBthr(d,em):
    lo,hi=min(d),max(d); LB=0
    for lam in range(lo,hi):
        mu=min(3*lam,hi); LB=max(LB,sum(em[t]*g(t-1,t) for t in range(lam+1,mu+1)))
    return LB
t0=time.time(); kept=[]
for d in partitions(2*m,n,n-1):
    if len(set(d))==1 or not graphical(d): continue
    em=emins(d)
    if LBthr(d,em)<=UB: kept.append(d)
cands=[]
for d in kept:
    vals=sorted(set(d)); cnt={v:d.count(v) for v in vals}
    pairs=[(a,b) for i,a in enumerate(vals) for b in vals[i+1:]]
    w=[g(a,b) for a,b in pairs]
    # recursive enumeration of count vectors with cost<=UB; check class parity and cut counts e_t>=emin
    em=emins(d)
    res=[]
    def rec(i,vec,cost):
        if i==len(pairs):
            if cost<=0: return
            # parity per class: d*y - out even
            out={v:0 for v in vals}
            for k,(a,b) in zip(vec,pairs): out[a]+=k; out[b]+=k
            for v in vals:
                if (v*cnt[v]-out[v])%2: return
                if v*cnt[v]-out[v]>cnt[v]*(cnt[v]-1): return
            for t,e in em.items():
                et=sum(k for k,(a,b) in zip(vec,pairs) if a<t<=b)
                if et<e: return
            res.append((cost,tuple(vec)))
            return
        k=0
        while cost+k*w[i]<=UB:
            maxk=min(cnt[pairs[i][0]]*pairs[i][0],cnt[pairs[i][1]]*pairs[i][1])
            if k>maxk: break
            rec(i+1,vec+[k],cost+k*w[i]); k+=1
    rec(0,[],0.0)
    for c,v in res: cands.append((c,d,pairs,v))
cands.sort()
def sat(d,pairs,vec):
    pool=IDPool(); x={}
    for i in range(n):
        for j in range(i+1,n): x[i,j]=x[j,i]=pool.id((i,j))
    cnf=CNF()
    for i in range(n):
        cnf.extend(CardEnc.equals([x[i,j] for j in range(n) if j!=i],d[i],vpool=pool,encoding=EncType.seqcounter).clauses)
    for k,(a,b) in zip(vec,pairs):
        lits=[x[i,j] for i in range(n) for j in range(i+1,n) if {d[i],d[j]}=={a,b}]
        if k>len(lits): return None
        if k==0: cnf.extend([[-l] for l in lits])
        elif k==len(lits): cnf.extend([[l] for l in lits])
        else: cnf.extend(CardEnc.equals(lits,k,vpool=pool,encoding=EncType.seqcounter).clauses)
    S=Cadical153(bootstrap_with=cnf.clauses)
    while S.solve():
        mod=set(l for l in S.get_model() if l>0)
        adj=[[j for j in range(n) if j!=i and x[i,j] in mod] for i in range(n)]
        seen={0};st=[0]
        while st:
            u=st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v);st.append(v)
        if len(seen)==n: S.delete(); return adj
        S.add_clause([x[i,j] for i in seen for j in range(n) if j not in seen])
    S.delete(); return None
best=None; tested=0
for c,d,pairs,vec in cands:
    if best is not None and c>best[0]+1e-12: break
    tested+=1
    adj=sat(d,pairs,vec)
    if adj is not None:
        if best is None: best=(c,[])
        best[1].append((d,[(p,k) for p,k in zip(pairs,vec) if k]))
el=time.time()-t0
b=g(r,r+1)
if best is None: print(f"n={n} m={m} r={r} s={s} UB/b={UB/b:.4f}: no graph with eps<=UB found (UB too small?) kept={len(kept)} cands={len(cands)} {el:.1f}s")
else:
    print(f"n={n} m={m} r={r} s={s} min_eps={best[0]:.9f} =({best[0]/b:.4f} g(r,r+1)) kept_seqs={len(kept)} cands={len(cands)} tested={tested} {el:.1f}s")
    for d,mix in best[1][:4]:
        from collections import Counter
        print('   degrees',dict(sorted(Counter(d).items())),'mixed',mix)
