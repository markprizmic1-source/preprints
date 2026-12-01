import networkx as nx
from math import sqrt
g=lambda a,b: sqrt(a*a+b*b)/(a+b)-1/sqrt(2)
# Y0: 5 vertices degree 3 except one of degree 2 (R2 d=3,k=5); hub v; Y2: 7 vertices, 5^4 4^3 (R3 d=5,k=7)
def R2(d,k):
    G=nx.circulant_graph(k,list(range(1,(d-1)//2+1)))
    G.add_edges_from((i,i+(k-1)//2) for i in range(1,(k-1)//2+1)); return G
A=R2(3,5); C=R2(5,7); C.remove_edge(1,1+3)  # R3: delete a chord -> 0,1,4 deficient
G=nx.disjoint_union_all([A,nx.empty_graph(1),C])
v=5; G.add_edge(0,v)   # A's deficient vertex 0
for w in [0,1,4]: G.add_edge(v,6+w)
d=dict(G.degree()); print(sorted(d.values()), G.number_of_nodes(), G.number_of_edges(), nx.is_connected(G))
eps=sum(g(d[x],d[y]) for x,y in G.edges()); print('eps',eps,'g35',g(3,5),'a+3b',g(3,4)+3*g(4,5))
print(nx.to_graph6_bytes(G,header=False).decode().strip())
