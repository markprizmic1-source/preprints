import sys, math, networkx as nx
from collections import Counter
f=lambda a,b: math.sqrt(a*a+b*b)/(a+b)
for line in open(sys.argv[1]):
    m,best,exc,cnt,g6=line.split(); m=int(m)
    G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes()
    d=dict(G.degree()); r,s=divmod(2*m,n)
    mixed=Counter(tuple(sorted((d[u],d[v]))) for u,v in G.edges() if d[u]!=d[v])
    print(n,m,"r=%d s=%d"%(r,s),"exc=%.6f"%float(exc),"cnt",cnt,"degs",dict(sorted(Counter(d.values()).items())),"mixed",dict(mixed))
