# usage: rung.py n cubefile baseprefix logprefix parity nworkers [onlyK] [stop_on_sat]
import subprocess, time, sys
n=int(sys.argv[1]); cf=sys.argv[2]; bp=sys.argv[3]; lp=sys.argv[4]; par=int(sys.argv[5]); nw=int(sys.argv[6])
onlyK=int(sys.argv[7]) if len(sys.argv)>7 and sys.argv[7]!='-' else None
stop=len(sys.argv)>8
idx={}; k=0
for u in range(n):
    for v in range(u+1,n):
        k+=1; idx[(u,v)]=k
cubes=[l.split() for l in open(cf)]
leaves=sorted(set(int(x) for c in cubes for e in c for x in e.split('-')))
# all leaves = depth D-1 layer; derive from cube file plus contiguous range
leaves=list(range(min(leaves),max(leaves)+1))
allpairs=[(a,b) for a in leaves for b in leaves if a<b]
done=set()
for w in range(nw):
    try:
        for l in open('%s_p%d.log'%(lp,w)): done.add(int(l.split()[0]))
    except FileNotFoundError: pass
log=open('%s_p%d.log'%(lp,par),'a'); bases={}
for ci,c in enumerate(cubes):
    K=len(c)
    if ci in done or ci%nw!=par: continue
    if onlyK is not None and K!=onlyK: continue
    if K not in bases:
        b=open('%s%d.cnf'%(bp,K)).read().split('\n',1); h=b[0].split(); bases[K]=(int(h[2]),int(h[3]),b[1])
    nv,nc,body=bases[K]
    E=set(tuple(sorted(map(int,e.split('-')))) for e in c)
    units=[idx[p] if p in E else -idx[p] for p in allpairs]
    fn='%s_w%d.cnf'%(lp,par)
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(nv,nc+len(units))); f.write(body)
        for u in units: f.write('%d 0\n'%u)
    t=time.time()
    out=subprocess.run(['/home/claude/cadical/build/cadical','-q',fn],capture_output=True,text=True).stdout
    res=out.split('\n')[0]
    log.write('%d %d %s %.1f\n'%(ci,K,res,time.time()-t)); log.flush()
    if 'UNSAT' not in res:
        open('%s_sat_%d.out'%(lp,ci),'w').write(out)
        if stop: break
