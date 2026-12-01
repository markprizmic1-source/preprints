# Build the extremal constructions for the DSO theorem and verify DSO(G) = m/sqrt2 + predicted excess.
import math, random, networkx as nx
from theory import predict, g
def block(k, seq_deficits):
    """connected graph on k vertices with given degree sequence (list); retry random realizations"""
    seq=seq_deficits
    for t in range(200):
        try:
            G=nx.random_degree_sequence_graph(seq, seed=random.randint(0,10**9), tries=50)
        except Exception:
            G=nx.havel_hakimi_graph(seq)
        if nx.is_connected(G): return G
    G=nx.havel_hakimi_graph(seq)
    # connect by double-edge swaps between components
    while not nx.is_connected(G):
        comps=list(nx.connected_components(G)); A=comps[0]; B=comps[1]
        a1,a2=next((u,v) for u,v in G.edges() if u in A); b1,b2=next((u,v) for u,v in G.edges() if u in B)
        G.remove_edge(a1,a2); G.remove_edge(b1,b2); G.add_edge(a1,b1); G.add_edge(a2,b2)
    return G
def disjoint(*Gs):
    H=nx.Graph(); off=0; maps=[]
    for G in Gs:
        mp={v:off+i for i,v in enumerate(G.nodes())}; H.add_nodes_from(mp.values()); H.add_edges_from((mp[u],mp[v]) for u,v in G.edges()); maps.append(mp); off+=len(mp)
    return H,maps
def two_block(n,r,s):
    a=n-s
    A=block(a,[r]*(a-2)+[r-1]*2); B=block(s,[r+1]*(s-2)+[r]*2)
    H,(ma,mb)=disjoint(A,B)
    la=[ma[v] for v in A if A.degree(v)==r-1]; lb=[mb[v] for v in B if B.degree(v)==r]
    H.add_edge(la[0],lb[0]); H.add_edge(la[1],lb[1]); return H
def chain(n,r,s):
    c=r+4; b=s-2*c; a=n-b-c
    A=block(a,[r]*(a-1)+[r-1]); B=block(b,[r+1]*(b-2)+[r]*2); C=block(c,[r+2]*(c-1)+[r+1])
    H,(ma,mb,mc)=disjoint(A,B,C)
    va=[ma[v] for v in A if A.degree(v)==r-1][0]; vb=[mb[v] for v in B if B.degree(v)==r]; vc=[mc[v] for v in C if C.degree(v)==r+1][0]
    H.add_edge(va,vb[0]); H.add_edge(vb[1],vc); return H
def lowchain(n,r,s):
    p=r+1; t=p+s; q=n-p-t
    A=block(p,[r-1]*(p-1)+[r-2]); B=block(q,[r]*(q-2)+[r-1]*2); C=block(t,[r+1]*(t-1)+[r])
    H,(ma,mb,mc)=disjoint(A,B,C)
    va=[ma[v] for v in A if A.degree(v)==r-2][0]; vb=[mb[v] for v in B if B.degree(v)==r-1]; vc=[mc[v] for v in C if C.degree(v)==r][0]
    H.add_edge(va,vb[0]); H.add_edge(vb[1],vc); return H
def dso(G): return sum(math.sqrt(G.degree(u)**2+G.degree(v)**2)/(G.degree(u)+G.degree(v)) for u,v in G.edges())
from collections import Counter
kinds=Counter()
ok=bad=0
import sys
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 60
for n in range(8,NMAX+1):
    for m in range(n+3, n*(n-1)//2-1):
        if 2*m<3*n: continue
        r,s=divmod(2*m,n)
        if s==0 or r<3: continue
        p,kind=predict(n,m)
        if p is None: continue
        G=chain(n,r,s) if kind=='B:chain' else (lowchain(n,r,s) if kind=='D:lowchain' else two_block(n,r,s))
        assert G.number_of_nodes()==n and G.number_of_edges()==m and nx.is_connected(G), (n,m,kind)
        val=dso(G)-m/math.sqrt(2)
        if abs(val-p)<1e-9: ok+=1; kinds[kind]+=1
        else: bad+=1; print('BAD',n,m,kind,val,p)
print('constructions verified',ok,'bad',bad,dict(kinds))
