import sys, math, networkx as nx
g=lambda a,b: math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2) if a!=b else 0.0
n=int(sys.argv[1]); s=int(sys.argv[2]); r=n-3; k=n-s//2
c=g(r,r+1); M2=max(s*(n-1-s),(n-s)*(s-2))
best=1e9; cnt=0; bad=0
for line in sys.stdin:
    H=nx.from_graph6_bytes(line.strip().encode())
    if H.number_of_edges()!=k: continue
    G=nx.complement(H)
    if not nx.is_connected(G): continue
    cnt+=1
    d=dict(G.degree()); h=dict(H.degree())
    eps=sum(g(d[u],d[v]) for u,v in G.edges())/c
    Q=sum((h[u]-h[v])**2 for u,v in G.edges())
    p=n-s
    if eps<best: best=eps
    if eps< M2-1e-9 or Q<M2: bad+=1
print(n,s,'graphs',cnt,'min eps/c',round(best,6),'M2',M2,'violations',bad)
