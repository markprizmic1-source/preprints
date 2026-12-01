import subprocess, sys, time
n=int(sys.argv[1]); cf=sys.argv[2]; base=sys.argv[3]; ci=int(sys.argv[4]); out=sys.argv[5]
idx={}; k=0
for u in range(n):
    for v in range(u+1,n): k+=1; idx[(u,v)]=k
cubes=[l.split() for l in open(cf)]
leaves=sorted(set(int(x) for c in cubes for e in c for x in e.split('-'))); leaves=list(range(min(leaves),max(leaves)+1))
allpairs=[(a,b) for a in leaves for b in leaves if a<b]
E=set(tuple(sorted(map(int,e.split('-')))) for e in cubes[ci])
b=open(base).read().split('\n',1); h=b[0].split()
units=[idx[p] if p in E else -idx[p] for p in allpairs]
with open('one.cnf','w') as f:
    f.write('p cnf %s %d\n'%(h[2],int(h[3])+len(units))); f.write(b[1])
    for u in units: f.write('%d 0\n'%u)
t=time.time(); o=subprocess.run(['/home/claude/cadical/build/cadical','-q','one.cnf'],capture_output=True,text=True).stdout
open(out,'w').write(o); print(o.split('\n')[0], round(time.time()-t,1))
