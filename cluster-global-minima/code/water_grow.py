import subprocess, os, random, time
os.chdir('/home/claude/clusters/water')
def energy(f):
    return float(open(f).readlines()[1].split()[2])
def drop_one(src, dst):
    L=open(src).read().split('\n'); n=int(L[0])//3; atoms=[l for l in L[2:] if l.strip()]
    k=random.randrange(n); keep=atoms[:3*k]+atoms[3*k+3:]
    open(dst,'w').write(f'{3*(n-1)}\nE 0\n'+'\n'.join(keep)+'\n')
rnd=random.Random(5)
for sweep in range(100):
    for n in range(22, 41):
        best=f'best_{n}.xyz'
        cur=energy(best) if os.path.exists(best) else 1e9
        srcs=[f'best_{n-1}.xyz']
        if os.path.exists(best): srcs.append(best)
        if os.path.exists(f'best_{n+1}.xyz'):
            drop_one(f'best_{n+1}.xyz', f'dn_{n}.xyz'); srcs.append(f'dn_{n}.xyz')
        for src in srcs:
            if not os.path.exists(src): continue
            s=rnd.randrange(10**6)
            out=f'try_{n}.xyz'
            r=subprocess.run(['../src/water',str(n),str(s),'8000','4.0',src,out],capture_output=True,text=True,env=dict(os.environ,WTS='0.3',WRS='0.5'))
            e=float(r.stdout.split('E=')[1].split()[0])
            if e < cur-1e-5:
                os.replace(out,best); 
                with open('water.log','a') as fh: fh.write(f'{time.strftime("%H:%M:%S")} sweep {sweep} n={n} {e:.6f} (was {cur:.6f}) from {src}\n')
                cur=e
