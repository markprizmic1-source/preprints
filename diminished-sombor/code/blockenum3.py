# Like blockenum.py, but with an arbitrary cost bound (factor * B) and reporting all feasible n per sigma.
import sys, itertools
from math import sqrt
from functools import lru_cache
def g(x,y):
    k2=((y-x)/(x+y))**2; return (k2/(sqrt(1+k2)+1))/sqrt(2)
R=int(sys.argv[1]); PMAX=int(sys.argv[2]); fac=float(sys.argv[3])
B=g(R-1,R+1); bound=fac*B; EPS=1e-15
lo=R; S=g(R,R+1)
while S+g(lo-1,lo)<=bound: S+=g(lo-1,lo); lo-=1
hi=R+1; S=g(R,R+1)
while S+g(hi,hi+1)<=bound: S+=g(hi,hi+1); hi+=1
degs=list(range(lo,hi+1))
cases=[(s,3*R+2+s) for s in range(2,R+1,2)]+[(-a,3*R+6+a) for a in range(2,R-1,2)]
NMAX=max(N for _,N in cases)
@lru_cache(None)
def feas_sizes(d,k):
    out=[]
    for y in range(1,NMAX+1):
        t=d*y-k
        if t<0 or t%2 or t>y*(y-1): continue
        if y>k and y<d+1: continue
        out.append(y)
    return tuple(out)
found={}
def check(dl,edges,cost):
    p=len(dl); k=[0]*p
    for (i,j),c in edges.items(): k[i]+=c; k[j]+=c
    adj={i:set() for i in range(p)}
    for (i,j),c in edges.items(): adj[i].add(j); adj[j].add(i)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v); st.append(v)
    if len(seen)<p: return
    sizes=[feas_sizes(dl[i],k[i]) for i in range(p)]
    if any(not z for z in sizes): return
    states={(0,0)}
    for i in range(p):
        ns=set()
        for (m,n) in states:
            for y in sizes[i]:
                if n+y>NMAX: break
                ns.add((m+(dl[i]-R)*y,n+y))
        states=ns
    res={}
    for sig,N in cases:
        ns_=sorted(n for (m,n) in states if m==sig and n<=N)
        if ns_: res[sig]=ns_
    if res: found[(tuple(dl),tuple(sorted(edges.items())))]=(cost,res)
def rec(dl,pairs,idx,edges,cost):
    if idx==len(pairs):
        if cost>0: check(dl,edges,cost)
        return
    i,j=pairs[idx]; w=g(dl[i],dl[j]); c=0
    while cost+c*w<=bound+EPS:
        if c: edges[(i,j)]=c
        rec(dl,pairs,idx+1,edges,cost+c*w); c+=1
    edges.pop((i,j),None)
for p in range(2,PMAX+1):
    for dl in itertools.combinations_with_replacement(degs,p):
        pairs=[(i,j) for i in range(p) for j in range(i+1,p) if dl[i]!=dl[j]]
        rec(list(dl),pairs,0,{},0.0)
print('R',R,'window',lo,hi,'bound/B',fac,'survivors',len(found))
for key,(cost,res) in sorted(found.items(),key=lambda kv:kv[1][0]):
    dl,ed=key
    print('%.4f'%(cost/B), dl, ed, {k:(v[0],len(v),v[:8]) for k,v in res.items() if k in (2,4,-2,-4)})
