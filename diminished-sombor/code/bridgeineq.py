# Inequalities for the bridge theorem, R even >= 8. Exact-ish evaluation with mpmath (cancellation-free form).
from mpmath import mp, sqrt, mpf
mp.dps=40
def g(x,y):
    x,y=mpf(x),mpf(y); k2=((y-x)/(x+y))**2
    return (k2/(sqrt(1+k2)+1))/sqrt(2)
worst={}
def chk(name,l,rr,R):
    m=(l-rr)/rr
    if name not in worst or m<worst[name][0]: worst[name]=(m,R)
    if m<=0: print('FAIL',name,R,float(m))
import sys
Rmax=int(sys.argv[1]) if len(sys.argv)>1 else 2000
for R in range(6,Rmax+1,2):
    B=g(R-1,R+1); a=g(R-1,R); b=g(R,R+1)
    # Delta bound (even case thresholds R+1..D)
    S=0; D=R
    while True:
        D+=1; S+=g(D-1,D)
        if S>B: break
    Dmax=D-1
    assert 3*R>=D
    hub=min(d*g(d,d+1)+sum(g(t-1,t) for t in range(R+1,d)) for d in range(1,Dmax+1))
    chk('N1 hub (refined, d<=D_R)',hub,B,R)
    chk('N2',g(R-3,R-2)+g(R-2,R-1)+a+b,B,R)
    chk("N2'",g(R-4,R-3)+g(R-3,R-2)+g(R-2,R-1)+a,B,R)
    chk('N3',2*a+2*b,B,R)
    chk('N4',2*g(R,R+2),B,R)
    chk('N7',3*a+b,B,R)
    chk('chain<B',B,a+b,R)
    if R%1000==0 or R<=20: print(R,'D_R-R',Dmax-R)
for k,v in worst.items(): print(k,float(v[0]),v[1])
