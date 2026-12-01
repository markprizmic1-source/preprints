# encg + exact-distance-3 vars + per-vertex bound e33(u) <= K (number of edges inside distance-3 layer of u).
import sys, runpy
r,D,n,out,K=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5])
sys.argv=['encg.py',str(r),str(D),str(n),out+'.tmp']
g=runpy.run_path('encg_rev.py')
nv=g['nv']; X=g['X']; Dv=g['Dv']
def x(u,v): return X[(min(u,v),max(u,v))]
cl=[]
def new():
    global nv; nv+=1; return nv
E3={}
for u in range(n):
    for a in range(n):
        if a==u: continue
        e=new(); E3[(u,a)]=e
        d3=Dv[3][(u,a)]; d2=Dv[2][(u,a)]
        cl += [[-e,d3],[-e,-d2],[e,-d3,d2]]
def atmost(lits,k):
    # sequential counter: at most k true
    m=len(lits); c=[]
    if k==0:
        return [[-l] for l in lits]
    s=[[new() for j in range(k)] for i in range(m)]
    for i,l in enumerate(lits):
        c.append([-l,s[i][0]])
        if i>0:
            for j in range(k): c.append([-s[i-1][j],s[i][j]])
            for j in range(1,k): c.append([-l,-s[i-1][j-1],s[i][j]])
            c.append([-l,-s[i-1][k-1]])
    return c
for u in range(n):
    zs=[]
    for a in range(n):
        for b in range(a+1,n):
            if u in (a,b): continue
            z=new(); zs.append(z)
            cl += [[-z,E3[(u,a)]],[-z,E3[(u,b)]],[-z,x(a,b)],[z,-E3[(u,a)],-E3[(u,b)],-x(a,b)]]
    cl += atmost(zs,K)
lines=open(out+'.tmp').read().split('\n',1)
hdr=lines[0].split(); nc=int(hdr[3])
with open(out,'w') as f:
    f.write('p cnf %d %d\n'%(nv,nc+len(cl))); f.write(lines[1])
    for c in cl: f.write(' '.join(map(str,c))+' 0\n')
import os; os.remove(out+'.tmp')
print('K',K,'vars',nv,'clauses',nc+len(cl))
