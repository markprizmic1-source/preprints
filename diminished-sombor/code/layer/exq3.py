import sys, networkx as nx
n=int(sys.argv[1]); s=int(sys.argv[2]); q=3; r=n-4
M2=max(s*(n-2-s),(n-s)*(s-3))
phi=min(2*n-4-2*y + y*(y-1)*(n-3-y)/(y+2) for y in range(1,n-3)); s1=min(10,phi); s0=6*n-6
bad=0;cnt=0;tight=1e9
for line in sys.stdin:
    H=nx.from_graph6_bytes(line.strip().encode())
    if max(dict(H.degree()).values())>n-2: continue
    G=nx.complement(H)
    if not nx.is_connected(G): continue
    cnt+=1; h=dict(H.degree())
    Q=sum((h[u]-h[v])**2 for u,v in G.edges())
    N1=sum(1 for v in h if h[v]==1); N0=sum(1 for v in h if h[v]==0)
    sl=Q-M2-s1*N1-s0*N0
    tight=min(tight,sl)
    if sl< -1e-9: bad+=1
print(n,s,cnt,'violations',bad,'min slack',round(tight,3))
