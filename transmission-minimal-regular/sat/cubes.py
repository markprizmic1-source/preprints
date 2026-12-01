# Enumerate orbit representatives of leaf-leaf edge sets E33 (root BFS tree, cubic, girth>=7, e33<=5)
import itertools, sys
r,D=3,4
depth={0:0}; parent={}; nxt=1; layers=[[0]]
for d in range(1,D):
    L=[]
    for p in layers[-1]:
        for _ in range(r if p==0 else r-1):
            v=nxt; nxt+=1; parent[v]=p; depth[v]=d; L.append(v)
    layers.append(L)
leaves=layers[-1]
children={}
for v,p in parent.items(): children.setdefault(p,[]).append(v)
def branch(v):
    while depth[v]>1: v=parent[v]
    return v
# automorphisms of rooted tree restricted to leaves: generate group as permutations of leaves
def subtree(v):
    out=[v]
    for c in children.get(v,[]): out+=subtree(c)
    return out
gens=[]
for p,ch in children.items():
    for i in range(len(ch)-1):
        A=subtree(ch[i]); B=subtree(ch[i+1]); mp={}
        for u,w in zip(A,B): mp[u]=w; mp[w]=u
        gens.append(mp)
# closure on leaves
L=tuple(leaves); idx={v:i for i,v in enumerate(L)}
def perm_of(mp): return tuple(idx[mp.get(v,v)] for v in L)
G=set([tuple(range(12))]); frontier=[tuple(range(12))]
gp=[perm_of(g) for g in gens]
while frontier:
    nf=[]
    for p in frontier:
        for g in gp:
            q=tuple(g[p[i]] for i in range(12))
            if q not in G: G.add(q); nf.append(q)
    frontier=nf
G=list(G); print('group order',len(G),file=sys.stderr)
pairs=[(i,j) for i in range(12) for j in range(i+1,12) if branch(L[i])!=branch(L[j])]
# tree distance between leaves (via lca)
def anc(v):
    a=[v]
    while v in parent: v=parent[v]; a.append(v)
    return a
def tdist(u,v):
    au=anc(u); av=anc(v); s=set(av)
    for k,x in enumerate(au):
        if x in s: return k+av.index(x)
import networkx as nx
T=nx.Graph([(v,p) for v,p in parent.items()])
def ok(E):
    deg=[0]*12
    for i,j in E:
        deg[i]+=1; deg[j]+=1
        if deg[i]>2 or deg[j]>2: return False
    H=T.copy(); H.add_edges_from((L[i],L[j]) for i,j in E)
    return nx.girth(H)>=7 if E else True
def canon(E):
    best=None
    for p in G:
        F=tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E))
        if best is None or F<best: best=F
    return best
reps=set(); cnt=0
frontier={()}
reps.add(())
for k in range(1,6):
    nf=set()
    for E in frontier:
        last=E
        for pr in pairs:
            if pr in E: continue
            F=tuple(sorted(E+(pr,)))
            if not ok(F): continue
            c=canon(F)
            if c not in nf: nf.add(c)
    print('size',k,'orbits',len(nf),file=sys.stderr)
    reps|=nf; frontier=nf
with open('cubes.txt','w') as f:
    for E in sorted(reps,key=lambda e:(len(e),e)):
        f.write(' '.join('%d-%d'%(L[i],L[j]) for i,j in E)+'\n')
print(len(reps))
