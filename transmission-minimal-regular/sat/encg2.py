# SAT model: r-regular graph on n vertices with girth >= 2D-1 and diameter <= D; BFS tree of depth D-1 from vertex 0 fixed.
# Optional: --far K : instead of diameter<=D, require exactly... (not used)
import sys
r=int(sys.argv[1]); D=int(sys.argv[2]); n=int(sys.argv[3]); out=sys.argv[4]
depth={0:0}; parent={}; nxt=1; layers=[[0]]
for d in range(1,D):
    L=[]
    for p in layers[-1]:
        k=r if p==0 else r-1
        for _ in range(k):
            v=nxt; nxt+=1; parent[v]=p; depth[v]=d; L.append(v)
    layers.append(L)
assert nxt<n
for v in range(nxt,n): depth[v]=D
leaves=layers[-1]; LD=list(range(nxt,n)); Mball=nxt
branch={}
for v in range(1,nxt):
    u=v
    while depth[u]>1: u=parent[u]
    branch[v]=u
nv=0
def new():
    global nv; nv+=1; return nv
X={}; clauses=[]
for u in range(n):
    for v in range(u+1,n): X[(u,v)]=new()
def x(u,v): return X[(min(u,v),max(u,v))]
tree=set((min(v,parent[v]),max(v,parent[v])) for v in parent)
for (u,v),var in X.items():
    if (u,v) in tree: clauses.append([var]); continue
    du,dv=depth[u],depth[v]
    ok = du>=D-1 and dv>=D-1
    if du==D-1 and dv==D-1 and branch[u]==branch[v]: ok=False
    if not ok: clauses.append([-var])
def exactly(lits,k):
    m=len(lits); cl=[]
    s=[[new() for j in range(k+1)] for i in range(m)]
    for i,l in enumerate(lits):
        for j in range(k+1):
            v=s[i][j]
            if i==0:
                if j==0: cl += [[-v,l],[v,-l]]
                else: cl += [[-v]]
            else:
                prev=s[i-1][j]
                if j==0: cl += [[-v,prev,l],[v,-prev],[v,-l]]
                else:
                    pm=s[i-1][j-1]; cl += [[-v,prev,pm],[-v,prev,l],[v,-prev],[v,-pm,-l]]
    cl.append([s[m-1][k-1]]); cl.append([-s[m-1][k]])
    return cl
for u in range(n): clauses += exactly([x(u,v) for v in range(n) if v!=u], r)
for v in LD: clauses.append([x(v,w) for w in leaves])
Dv={1:{}}
for u in range(n):
    for v in range(n):
        if u!=v: Dv[1][(u,v)]=x(u,v)
for k in range(2,D+1):
    Dv[k]={}
    for u in range(n):
        for v in range(n):
            if u==v: continue
            d=new(); Dv[k][(u,v)]=d; alts=[Dv[k-1][(u,v)]]
            for w in range(n):
                if w in (u,v): continue
                y=new(); a=Dv[k-1][(u,w)]; b=x(w,v)
                clauses += [[-y,a],[-y,b],[y,-a,-b]]; alts.append(y)
            clauses.append([-d]+alts)
            for a in alts: clauses.append([d,-a])
for u in range(n):
    for v in range(u+1,n): clauses.append([Dv[D][(u,v)]])
def atleast(lits,k):
    m=len(lits); cl=[]
    s=[[new() for j in range(k)] for i in range(m)]
    for i,l in enumerate(lits):
        for j in range(k):
            v=s[i][j]
            if i==0: cl.append([-v,l]) if j==0 else cl.append([-v])
            else:
                if j==0: cl.append([-v,s[i-1][0],l])
                else: cl.append([-v,s[i-1][j],s[i-1][j-1]]); cl.append([-v,s[i-1][j],l])
    cl.append([s[m-1][k-1]]); return cl
for u in range(n): clauses += atleast([Dv[D-1][(u,v)] for v in range(n) if v!=u], Mball-1)
def lexge(A,B):
    cl=[]; prev=None
    for a,b in zip(A,B):
        cl.append([a,-b] if prev is None else [-prev,a,-b])
        e=new()
        if prev is not None: cl.append([-e,prev])
        cl += [[-e,a,-b],[-e,-a,b]]
        if prev is None: cl += [[e,-a,-b],[e,a,b]]
        else: cl += [[e,-prev,-a,-b],[e,-prev,a,b]]
        prev=e
    return cl
# Lex-leader symmetry breaking for generators of the symmetry group of the fixed BFS tree + permutations of LD.
order=[x(v,w) for v in LD for w in leaves]
rest=[X[(u,v)] for (u,v) in sorted(X) if X[(u,v)] not in set(order)]
order += rest
pos={var:i for i,var in enumerate(order)}
def perm_vertices(p):  # p: dict vertex->vertex, returns permuted order list (sigma(X) in same positions)
    res=[]
    for var in order:
        pass
    return None
inv={var:k for k,var in X.items()}
def sigma_vec(p):
    # sigma(X)[i] = X at the preimage: variable for edge (p^-1 u, p^-1 v) where order[i]=(u,v)
    pin={b:a for a,b in p.items()}
    vec=[]
    for var in order:
        u,v=inv[var]; a=pin.get(u,u); b=pin.get(v,v)
        vec.append(X[(min(a,b),max(a,b))])
    return vec
def lexge_full(A,B):
    # only positions where A!=B as literal matter
    idx=[i for i in range(len(A)) if A[i]!=B[i]]
    return lexge([A[i] for i in idx],[B[i] for i in idx])
gens=[]
for i in range(len(LD)-1):
    gens.append({LD[i]:LD[i+1],LD[i+1]:LD[i]})
children={}
for v,p in parent.items(): children.setdefault(p,[]).append(v)
def subtree(v):
    out=[v]
    for c in children.get(v,[]): out+=subtree(c)
    return out
for p,ch in children.items():
    for i in range(len(ch)-1):
        a,b=ch[i],ch[i+1]; A=subtree(a); B=subtree(b)
        mp={}
        for u,w in zip(A,B): mp[u]=w; mp[w]=u
        gens.append(mp)
for g in gens:
    clauses += lexge_full(order, sigma_vec(g))
print('generators',len(gens))
with open(out,'w') as f:
    f.write('p cnf %d %d\n'%(nv,len(clauses)))
    for c in clauses: f.write(' '.join(map(str,c))+' 0\n')
print('r',r,'D',D,'n',n,'ball',Mball,'vars',nv,'clauses',len(clauses))
