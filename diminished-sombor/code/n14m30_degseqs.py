import math, itertools
n,m=14,30; T=math.sqrt(9+25)/8-1/math.sqrt(2)  # g(3,5) target
def g(a,b): return math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
# enumerate degree sequences (non-increasing) of length n, entries 1..n-1, sum 2m, graphical (Erdos-Gallai)
def partitions(total, k, maxv):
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
        if s> k*(k-1)+sum(min(x,k) for x in d[k:]): return False
    return True
keep=[]; tot=0
for d in partitions(2*m,n,n-1):
    if not graphical(d): continue
    tot+=1
    vals=sorted(set(d))
    if len(vals)==1: continue
    LB=0
    for i in range(len(vals)-1):
        H=[x for x in d if x>=vals[i+1]]; h=len(H)
        e=max(1,sum(max(0,x-(h-1)) for x in H))
        if (sum(H)-e)%2: e+=1
        LB=max(LB,e*g(vals[i],vals[i+1]))
    if LB < T-1e-12: keep.append((LB,d))
keep.sort()
print('graphical seqs',tot,'kept',len(keep))
for LB,d in keep[:60]: print('%.6f'%LB, d)
