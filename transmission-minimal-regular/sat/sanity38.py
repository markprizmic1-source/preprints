import subprocess, time
n=38; idx={}; k=0
for u in range(n):
    for v in range(u+1,n):
        k+=1; idx[(u,v)]=k
leaves=list(range(10,22)); allpairs=[(a,b) for a in leaves for b in leaves if a<b]
cubes=[l.split() for l in open('cubes.txt') if len(l.split())==2]
b=open('m38K2.cnf').read().split('\n',1); h=b[0].split(); nv,nc,body=int(h[2]),int(h[3]),b[1]
for ci,c in enumerate(cubes):
    E=set(tuple(sorted(map(int,e.split('-')))) for e in c)
    units=[idx[p] if p in E else -idx[p] for p in allpairs]
    with open('s38.cnf','w') as f:
        f.write('p cnf %d %d\n'%(nv,nc+len(units))); f.write(body)
        for u in units: f.write('%d 0\n'%u)
    t=time.time(); out=subprocess.run(['/home/claude/cadical/build/cadical','-q','s38.cnf'],capture_output=True,text=True).stdout
    print(ci,c,out.split('\n')[0],round(time.time()-t,1),flush=True)
    if 'UNSAT' not in out.split('\n')[0]:
        open('s38_model.txt','w').write(out); break
