import sys, math, networkx as nx
g=lambda a,b: math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2) if a!=b else 0.0
n=int(sys.argv[1]); q=int(sys.argv[2]); s=int(sys.argv[3]); r=n-1-q
k=(q*n-s)//2
c=g(r,r+1); M2=max(s*(r+2-s),(n-s)*(r+1-n+s))
best=1e9; bestQ=1e9; cnt=0; arg=None
for line in sys.stdin:
    H=nx.from_graph6_bytes(line.strip().encode())
    G=nx.complement(H)
    if not nx.is_connected(G): continue
    cnt+=1
    d=dict(G.degree()); h=dict(H.degree())
    eps=sum(g(d[u],d[v]) for u,v in G.edges())/c
    Q=sum((h[u]-h[v])**2 for u,v in G.edges())
    best=min(best,eps)
    if Q<bestQ: bestQ=Q; arg=sorted(h.values())
print(n,q,s,'graphs',cnt,'min eps/c %.4f'%best,'minQ',bestQ,'M2',M2, 'EPSFAIL' if best<M2-1e-9 else '', 'QFAIL '+str(arg) if bestQ<M2 else '')
