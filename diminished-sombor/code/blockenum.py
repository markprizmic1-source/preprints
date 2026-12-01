# Independent check of the bridge theorem's case analysis via block structures.
# A block = connected component of the non-mixed-edge subgraph (single degree d, size y, k out-edges).
# Enumerate block multigraphs with total cost <= B, check necessary size/parity/mass conditions.
import sys, itertools
from math import sqrt
from functools import lru_cache
def g(x,y):
    k2=((y-x)/(x+y))**2; return (k2/(sqrt(1+k2)+1))/sqrt(2)
R=int(sys.argv[1]); PMAX=int(sys.argv[2]) if len(sys.argv)>2 else 4
B=g(R-1,R+1); EPS=1e-15
lo=R-3; S=0; D=R
while True:
    D+=1; S+=g(D-1,D)
    if S>B: break
hi=D-1
degs=list(range(max(1,lo),hi+1))
def feas_sizes(d,k,N):
    out=[]
    for y in range(1,N+1):
        t=d*y-k
        if t<0 or t%2 or t>y*(y-1): continue
        if y>k and y<d+1: continue
        out.append(y)
    return out
cases=[(s,3*R+2+s) for s in range(2,R+1,2)]+[(-a,3*R+6+a) for a in range(2,R-1,2)]
NMAX=max(N for _,N in cases)
found={}
def check(dl,edges):
    p=len(dl); k=[0]*p
    for (i,j),c in edges.items(): k[i]+=c; k[j]+=c
    # connectivity
    adj={i:set() for i in range(p)}
    for (i,j),c in edges.items():
        if c: adj[i].add(j); adj[j].add(i)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v); st.append(v)
    if len(seen)<p: return
    sizes=[feas_sizes(dl[i],k[i],NMAX) for i in range(p)]
    if any(not z for z in sizes): return
    # DP over (mass, n)
    states={(0,0)}
    for i in range(p):
        ns=set()
        for (m,n) in states:
            for y in sizes[i]:
                if n+y>NMAX: break
                ns.add((m+(dl[i]-R)*y,n+y))
        states=ns
    for sig,N in cases:
        hits=[n for (m,n) in states if m==sig and n<=N]
        if hits:
            key=(tuple(dl),tuple(sorted(edges.items())))
            found.setdefault(key,[]).append((sig,min(hits)))
def rec_edges(dl,pairs,idx,edges,cost):
    if idx==len(pairs):
        if cost>0: check(dl,edges)
        return
    i,j=pairs[idx]; w=g(dl[i],dl[j]); c=0
    while cost+c*w<=B+EPS:
        if c: edges[(i,j)]=c
        rec_edges(dl,pairs,idx+1,edges,cost+c*w)
        c+=1
    edges.pop((i,j),None)
for p in range(2,PMAX+1):
    for dl in itertools.combinations_with_replacement(degs,p):
        pairs=[(i,j) for i in range(p) for j in range(i+1,p) if dl[i]!=dl[j]]
        rec_edges(list(dl),pairs,0,{},0.0)
print('R',R,'deg window',lo,hi,'structures with cost<=B feasible:',len(found))
for key,v in list(found.items())[:30]:
    dl,ed=key; cost=sum(c*g(dl[i],dl[j]) for (i,j),c in ed)
    print(dl,ed,'cost/B=%.4f'%(cost/B),'(sigma,min n):',v[:6])
