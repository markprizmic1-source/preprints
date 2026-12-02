import math, re, sys
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
def predict(n,r,s):
    b=g(r,r+1)
    if r%2==0:
        if 2<=s<=r:
            if n>=3*r+3+s: return ('3d chain',g(r-1,r)+b)
            if r>=6 and 2*r+2+s<=n<=3*r+2+s and (n-s-2)%4==0: return ('7a bridge',g(r-1,r+1))
            return None
        if r+2<=s<=n-r-1: return ('3a pair',2*b)
        if s>=n-r:
            rho=r; sig=s-n
            if rho>=4 and n>=6*rho+24-sig: return ('5f ladder',2*g(rho,rho+1)+g(rho+1,rho+2)+g(rho+2,rho+3))
            if rho>=4 and n>=3*rho+8-sig: return ('5g dchain',2*g(rho,rho+1)+2*g(rho+1,rho+2))
            return None
    else:
        if 1<=s<=r+1:
            rho=r-1; sig=s
            if r==3 and s in (1,4): return ('5e hub',4*g(3,4))
            P=2*g(rho,rho+1)+g(rho+1,rho+2)+g(rho+2,rho+3); Q=2*g(rho,rho+1)+2*g(rho+1,rho+2)
            if (rho>=4 and n>=6*rho+24-sig) or (rho==2 and n>=32-sig): return ('5f ladder',P)
            if rho>=4:
                T2=3*rho+4+sig if sig>=2 else 3*rho+7
            else: T2={2:10,3:9}[sig]
            if n>=T2: return ('5g dchain',Q)
            return None
        if r+2<=s<=3*r+9 and s<=n-r-1: return ('3c pair',2*b)
        if s>=3*r+10: return ('3b chain',b+g(r+1,r+2))
        if r>=5 and n-r+1<=s<=3*r+9 and s>=2*r+8 and s%4==2: return ('7b bridge',g(r,r+2))
        return None
    return None
def M2(n,r,s): return max(s*(r+2-s),(n-s)*(r+1-n+s))
rows=[]
for fn in sys.argv[1:]:
    lines=open(fn).read().split('\n')
    for i,L in enumerate(lines):
        mm=re.match(r'n=(\d+) m=(\d+) r=(\d+) s=(\d+) min_eps=([\d.]+)',L)
        if not mm: continue
        n,m,r,s=map(int,mm.groups()[:4]); e=float(mm.group(5))
        struct=lines[i+1].strip() if i+1<len(lines) else ''
        rows.append((n,m,r,s,e,struct))
rows.sort()
bad=0
for n,m,r,s,e,st in rows:
    p=predict(n,r,s); b=g(r,r+1)
    m2=M2(n,r,s)
    tag=''
    if p:
        ok=abs(p[1]-e)<1e-9
        tag=('OK ' if ok else 'MISMATCH ')+p[0]
        if not ok: bad+=1
    else:
        tag='open'+('  =M2' if m2>0 and abs(m2*b-e)<1e-9 else '')
    print(f"{n:3d} {m:4d} r={r:2d} s={s:2d} eps/b={e/b:8.4f} M2={m2:4d} {tag:22s} {st[:110]}")
print('mismatches',bad)
