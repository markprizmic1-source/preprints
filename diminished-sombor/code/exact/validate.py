import subprocess,sys
n=int(sys.argv[1]); bad=0; tot=0
for L in open(f'/home/claude/preprints/diminished-sombor/data/n{n}.txt'):
    p=L.split()
    m=int(p[0]); eps=float(p[2])
    if eps<1e-12 or m<n+3 or m>=n*(n-1)//2: continue
    out=subprocess.run(['timeout','600','python3','exact.py',str(n),str(m)],capture_output=True,text=True).stdout
    tot+=1
    try: e=float(out.split('min_eps=')[1].split()[0])
    except Exception: print('FAIL',m,out[:80]); bad+=1; continue
    if abs(e-eps)>1e-8: print('DIFF',m,e,eps); bad+=1
print('n',n,'checked',tot,'bad',bad)
