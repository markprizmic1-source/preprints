# For a known r-regular graph (girth>=2D-1, diam D), root at a max-e_{D-1,D-1} vertex, map to the encoder's tree labels,
# canonicalize its last-layer edge set and report the cube index in the cube file.
import sys, numpy as np, networkx as nx
r,D=int(sys.argv[1]),int(sys.argv[2]); g6=sys.argv[3]; cubefile=sys.argv[4]
G=nx.read_graph6(g6)
def layer_edges(v):
    d=nx.single_source_shortest_path_length(G,v); return [(a,b) for a,b in G.edges() if d[a]==D-1 and d[b]==D-1]
v=max(G, key=lambda x: len(layer_edges(x))); K=len(layer_edges(v))
# encoder tree labels
depth={0:0}; parent={}; nxt=1; layers=[[0]]; children={}
for dd in range(1,D):
    L=[]
    for p in layers[-1]:
        for _ in range(r if p==0 else r-1):
            parent[nxt]=p; children.setdefault(p,[]).append(nxt); depth[nxt]=dd; L.append(nxt); nxt+=1
    layers.append(L)
leaves=layers[-1]
# map BFS tree of v
lab={0:v}; inv={v:0}
for dd in range(1,D):
    for p in layers[dd-1]:
        gp=lab[p]; kids=[u for u in G[gp] if u not in inv and (p==0 or u!=lab[parent[p]])]
        kids=[u for u in kids if nx.shortest_path_length(G,v,u)==dd]
        for c,u in zip(children[p],kids): lab[c]=u; inv[u]=c
E=set(tuple(sorted((inv[a],inv[b]))) for a,b in layer_edges(v))
# group on leaves
li={x:i for i,x in enumerate(leaves)}
def subtree(x):
    o=[x]
    for c in children.get(x,[]): o+=subtree(c)
    return o
gens=[]
for p,ch in children.items():
    for i in range(len(ch)-1):
        A=subtree(ch[i]); B=subtree(ch[i+1]); mp={}
        for a,b in zip(A,B): mp[a]=b; mp[b]=a
        gens.append(tuple(li[mp.get(x,x)] for x in leaves))
nl=len(leaves); Gp={tuple(range(nl))}; fr=list(Gp)
while fr:
    nf=[]
    for p in fr:
        for gg in gens:
            q=tuple(gg[p[i]] for i in range(nl))
            if q not in Gp: Gp.add(q); nf.append(q)
    fr=nf
def canon(Eset):
    best=None
    for p in Gp:
        F=tuple(sorted(tuple(sorted((leaves[p[li[a]]],leaves[p[li[b]]]))) for a,b in Eset))
        if best is None or F<best: best=F
    return best
c=canon(E)
cubes=[tuple(tuple(sorted(map(int,e.split('-')))) for e in l.split()) for l in open(cubefile)]
cubes=[tuple(sorted(cb)) for cb in cubes]
print('K',K,'cube index',cubes.index(c) if c in cubes else None)
