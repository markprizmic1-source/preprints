import subprocess, time, sys
par=int(sys.argv[1]); n=36
idx={}; k=0
for u in range(n):
    for v in range(u+1,n):
        k+=1; idx[(u,v)]=k
leaves=list(range(10,22)); allpairs=[(a,b) for a in leaves for b in leaves if a<b]
cubes=[l.split() for l in open('cubes.txt')]
done=set()
for fn in ['max.log','max_p0.log','max_p1.log']:
    try:
        for l in open(fn): done.add(int(l.split()[0]))
    except FileNotFoundError: pass
log=open('max_p%d.log'%par,'a'); bases={}
for ci,c in enumerate(cubes):
    K=len(c)
    if K==0 or ci in done or ci%2!=par: continue
    if K not in bases:
        b=open('maxK%d.cnf'%K).read().split('\n',1); h=b[0].split(); bases[K]=(int(h[2]),int(h[3]),b[1])
    nv,nc,body=bases[K]
    E=set(tuple(sorted(map(int,e.split('-')))) for e in c)
    units=[idx[p] if p in E else -idx[p] for p in allpairs]
    fn='mcp%d.cnf'%par
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(nv,nc+len(units))); f.write(body)
        for u in units: f.write('%d 0\n'%u)
    t=time.time()
    out=subprocess.run(['/home/claude/cadical/build/cadical','-q',fn],capture_output=True,text=True).stdout
    res=out.split('\n')[0]
    log.write('%d %d %s %.1f\n'%(ci,K,res,time.time()-t)); log.flush()
    if 'UNSAT' not in res: open('max_sat_%d.out'%ci,'w').write(out)
