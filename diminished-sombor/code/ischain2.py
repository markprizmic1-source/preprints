import sys, networkx as nx
from collections import Counter
ok=0;bad=0
for l in sys.stdin:
    G=nx.from_graph6_bytes(l.strip().encode()); d=dict(G.degree())
    degs=sorted(set(d.values())); mixed=Counter(tuple(sorted((d[u],d[v]))) for u,v in G.edges() if d[u]!=d[v])
    rho=degs[0]
    if len(degs)==3 and degs==[rho,rho+1,rho+2] and mixed=={(rho,rho+1):2,(rho+1,rho+2):2}: ok+=1
    else: bad+=1; print('NOT', degs, dict(mixed))
print('chain2',ok,'other',bad)
