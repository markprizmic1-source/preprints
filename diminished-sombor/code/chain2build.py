import networkx as nx, itertools
from math import sqrt
from collections import Counter
g=lambda a,b: sqrt(a*a+b*b)/(a+b)-1/sqrt(2)
def harary(d,k):
    G=nx.circulant_graph(k,list(range(1,d//2+1)))
    if d%2: G.add_edges_from((i,i+k//2) for i in range(k//2))
    return G
def R1(d,k):  # d^(k-2)(d-1)^2
    G=harary(d,k); e=next(e for e in G.edges() if (e[1]-e[0])%k not in (1,k-1)); G.remove_edge(*e); return G,list(e)
def R4(d,k):  # d^(k-4)(d-1)^4
    G=harary(d,k)
    if d>=4: es=[(0,2),(3,5)]
    else: es=[(0,k//2),(1,1+k//2)]
    for e in es: G.remove_edge(*e)
    return G,[es[0][0],es[1][0],es[0][1],es[1][1]]
def path(k):
    G=nx.path_graph(k); return G,([0,0] if k==1 else [0,k-1])
def build(rho,sigma,n):
    y0=max(rho+1,rho+3-sigma) if rho>=4 else max(1,5-sigma)
    y2=y0+sigma; y1=n-y0-y2
    assert y1%2==0 and y1>=(rho+2 if rho>=4 else 2), (y0,y1,y2)
    A,da=(R1(rho,y0) if rho>=4 else path(y0))
    if rho==2 and y1==2: B=nx.Graph([(0,1)]); db=[0,1,0,1]
    elif rho==2 and y1==4: B=nx.cycle_graph(4); db=[0,1,2,3]
    else: B,db=R4(rho+1,y1)
    C,dc=R1(rho+2,y2)
    G=nx.disjoint_union_all([A,B,C]); oB=y0; oC=y0+y1
    G.add_edge(da[0],oB+db[0]); G.add_edge(da[1],oB+db[1]); G.add_edge(oB+db[2],oC+dc[0]); G.add_edge(oB+db[3],oC+dc[1])
    return G
bad=0;cnt=0
for rho in [2,4,6,8,10]:
  sig=([2,3] if rho==2 else list(range(1,rho+3))+list(range(-rho,0)))
  for sigma in sig:
    T=(10 if sigma==2 else 9) if rho==2 else (3*rho+4+sigma if sigma>=2 else (3*rho+7 if sigma==1 else 3*rho+8-sigma))
    for n in range(T,T+12,2):
      G=build(rho,sigma,n); d=dict(G.degree()); m=G.number_of_edges(); cnt+=1
      eps=sum(g(d[u],d[v]) for u,v in G.edges()); Q=2*g(rho,rho+1)+2*g(rho+1,rho+2)
      ok= nx.is_connected(G) and G.number_of_nodes()==n and 2*m==(rho+1)*n+sigma and abs(eps-Q)<1e-12 and set(d.values())=={rho,rho+1,rho+2}
      if not ok: bad+=1; print('BAD',rho,sigma,n,2*m-(rho+1)*n,eps,Q)
print('built',cnt,'bad',bad)
