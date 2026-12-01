import math,sys
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
def predict(n,m):
    r,s=divmod(2*m,n)
    if s==0: return 0.0,'regular'
    if r%2==0:
        if s>=r+2 and n-s>=r+1: return 2*g(r,r+1),'A:2-block'
        if 2<=s<=r and n>=3*r+3+s: return g(r-1,r)+g(r,r+1),'D:lowchain'
        return None,'small'
    else:
        if s>=3*r+10: return g(r,r+1)+g(r+1,r+2),'B:chain'
        if s>=r+2 and n-s>=r+1: return 2*g(r,r+1),'C:2-block'
        return None,'small'
if __name__=='__main__':
    bad=0;cov=0;tot=0
    for fn in sys.argv[1:]:
        for line in open(fn):
            m,best,exc,cnt,g6=line.split(); m=int(m); exc=float(exc); n=ord(g6[0])-63
            r,s=divmod(2*m,n)
            if 2*m<3*n or m<n+3: continue
            tot+=1
            p,kind=predict(n,m)
            if p is None: print(n,m,'r=%d s=%d'%(r,s),'SMALL exc=%.6f'%exc); continue
            cov+=1
            ok=abs(p-exc)<1e-9
            if not ok: bad+=1; print('MISMATCH',n,m,kind,p,exc)
    print('covered',cov,'of',tot,'mismatches',bad)
