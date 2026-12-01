# Orbit representatives (under rooted-tree automorphisms) of edge sets inside the last tree layer (depth D-1)
# for r-regular graphs with girth >= 2D-1; sizes 0..Kmax. Usage: cubesg.py r D Kmax out
import sys, numpy as np, networkx as nx, itertools
r,D,Kmax,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
depth={0:0}; parent={}; nxt=1; layers=[[0]]
for d in range(1,D):
    L=[]
    for p in layers[-1]:
        for _ in range(r if p==0 else r-1):
            v=nxt; nxt+=1; parent[v]=p; depth[v]=d; L.append(v)
    layers.append(L)
leaves=layers[-1]; nl=len(leaves); li={v:i for i,v in enumerate(leaves)}
children={}
for v,p in parent.items(): children.setdefault(p,[]).append(v)
def subtree(v):
    o=[v]
    for c in children.get(v,[]): o+=subtree(c)
    return o
gens=[]
for p,ch in children.items():
    for i in range(len(ch)-1):
        A=subtree(ch[i]); B=subtree(ch[i+1]); mp={}
        for u,w in zip(A,B): mp[u]=w; mp[w]=u
        gens.append(tuple(li[mp.get(v,v)] for v in leaves))
G={tuple(range(nl))}; fr=list(G)
while fr:
    nf=[]
    for p in fr:
        for g in gens:
            q=tuple(g[p[i]] for i in range(nl))
            if q not in G: G.add(q); nf.append(q)
    fr=nf
G=np.array(sorted(G)); print('group',len(G),file=sys.stderr)
def branch(v):
    while depth[v]>1: v=parent[v]
    return v
pairs=[(i,j) for i in range(nl) for j in range(i+1,nl) if branch(leaves[i])!=branch(leaves[j])]
pidx={p:k for k,p in enumerate(pairs)}
# action of each perm on pair indices
act=np.zeros((len(G),len(pairs)),dtype=np.int64)
for gi,p in enumerate(G):
    for k,(i,j) in enumerate(pairs):
        a,b=p[i],p[j]; act[gi,k]=pidx[(min(a,b),max(a,b))]
w=np.array([1<<k for k in range(len(pairs))],dtype=object)
T=nx.Graph([(v,p) for v,p in parent.items()])
g_need=2*D-1
def ok(E):
    deg=[0]*nl
    for k in E:
        i,j=pairs[k]; deg[i]+=1; deg[j]+=1
        if deg[i]>r-1 or deg[j]>r-1: return False
    H=T.copy(); H.add_edges_from((leaves[pairs[k][0]],leaves[pairs[k][1]]) for k in E)
    return nx.girth(H)>=g_need
def canon(E):
    imgs=act[:,list(E)]  # |G| x k
    imgs=np.sort(imgs,axis=1)
    # lexicographically smallest row
    order=np.lexsort(imgs.T[::-1])
    return tuple(imgs[order[0]])
reps={()}; fr={()}
for k in range(1,Kmax+1):
    nf=set()
    for E in fr:
        for p in range(len(pairs)):
            if p in E: continue
            F=tuple(sorted(E+(p,)))
            if not ok(F): continue
            nf.add(canon(F))
    print('size',k,'orbits',len(nf),file=sys.stderr,flush=True)
    reps|=nf; fr=nf
with open(out,'w') as f:
    for E in sorted(reps,key=lambda e:(len(e),e)):
        f.write(' '.join('%d-%d'%(leaves[pairs[k][0]],leaves[pairs[k][1]]) for k in E)+'\n')
print(len(reps))
