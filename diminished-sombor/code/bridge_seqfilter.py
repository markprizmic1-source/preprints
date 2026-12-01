import math, sys
n,m=int(sys.argv[1]),int(sys.argv[2]); a_,b_=int(sys.argv[3]),int(sys.argv[4])
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
T=g(a_,b_)
def partitions(total,k,maxv):
    if k==0:
        if total==0: yield ()
        return
    for v in range(min(maxv,total-(k-1)),0,-1):
        if v*k<total: break
        for rest in partitions(total-v,k-1,v): yield (v,)+rest
def graphical(d):
    s=0
    for k in range(1,len(d)+1):
        s+=d[k-1]
        if s>k*(k-1)+sum(min(x,k) for x in d[k:]): return False
    return True
keep=[];tot=0
for d in partitions(2*m,n,n-1):
    if len(set(d))==1 or not graphical(d): continue
    tot+=1
    lo,hi=min(d),max(d)
    emin={}
    for t in range(lo+1,hi+1):
        H=[x for x in d if x>=t]; h=len(H)
        e=max(1,sum(max(0,x-(h-1)) for x in H))
        if (sum(H)-e)%2: e+=1
        emin[t]=e
    LB=0
    for lam in range(lo,hi):
        mu=min(3*lam,hi)
        LB=max(LB,sum(emin[t]*g(t-1,t) for t in range(lam+1,mu+1)))
    if LB<T-1e-12: keep.append((LB,d))
keep.sort()
print('graphical nonregular',tot,'kept',len(keep))
for LB,d in keep: print('%.6f'%LB, ' '.join(map(str,d)))
