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
rows=[[x(v,w) for w in reversed(leaves)] for v in LD]  # verification variant: reversed column order
for i in range(len(rows)-1): clauses += lexge(rows[i],rows[i+1])
with open(out,'w') as f:
    f.write('p cnf %d %d\n'%(nv,len(clauses)))
    for c in clauses: f.write(' '.join(map(str,c))+' 0\n')
print('r',r,'D',D,'n',n,'ball',Mball,'vars',nv,'clauses',len(clauses))
