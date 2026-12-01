from mpmath import mp, sqrt, mpf
mp.dps=40
def g(a,b): return sqrt(a*a+b*b)/(a+b)-1/sqrt(2)
worst={}
def chk(name,lhs,rhs,r):
    m=(lhs-rhs)/rhs
    if name not in worst or m<worst[name][0]: worst[name]=(m,r)
for r in range(3,4001):
  if r%2==1:  # sigma>=1 case: degrees r-1..r+2 ; a=g(r-1,r) b=g(r,r+1) c=g(r+1,r+2) d=g(r+2,r+3)
    a,b,c,d=g(r-1,r),g(r,r+1),g(r+1,r+2),g(r+2,r+3); ap=g(r-2,r-1)
    Q=2*a+2*b; P=2*a+b+c
    chk('o:Q>P',Q,P,r); chk('o:2c>b',2*c,b,r); chk('o:c+d>b',c+d,b,r)
    if r>=5: chk('o:ap-a>b-c',ap-a,b-c,r)
    chk('o:(r-1)b vs 2a', (r+1)*b if r>=5 else 6*b, Q, r)
    chk('o:3g(r,r+2)>Q',3*g(r,r+2),Q,r)
    chk('o:nu1',g(r-1,r+1)+a+c,Q,r); chk('o:nu2',g(r-1,r+2)+a,Q,r); chk('o:nu3',2*a+g(r,r+2),Q,r)
    chk('o:4a+b+c',4*a+b+c,Q,r)
    chk('o:thrwin',mpf(3*(r-2)) if r>=5 else mpf(1),mpf(r+3) if r>=5 else mpf(1),r)
  else:  # sigma<=-1, rho=r even >=4: degrees r..r+3, x=g(r-1,r)
    if r<4: continue
    x,b,c,d,f=g(r-1,r),g(r,r+1),g(r+1,r+2),g(r+2,r+3),g(r+3,r+4)
    Q=2*b+2*c; P=2*b+c+d
    chk('e:Q>P',Q,P,r); chk('e:2d>c',2*d,c,r); chk('e:d+f>c',d+f,c,r); chk('e:x-b>c-d',x-b,c-d,r)
    chk('e:r*b>Q',r*b,Q,r); chk('e:g(r-1,r+1)>Q',g(r-1,r+1),Q,r)
    chk('e:nu1',g(r,r+2)+b+d,Q,r); chk('e:nu2',g(r,r+3)+b,Q,r); chk('e:nu3',2*b+g(r+1,r+3),Q,r)
    chk('e:4b+c+d',4*b+c+d,Q,r)
    chk('e:thrwin',mpf(3*(r-1)),mpf(r+4),r)
for k,v in sorted(worst.items()): print(k, float(v[0]), v[1])
# r=3 extras
print('r3: g(1,3)/Q', g(1,3)/(2*g(2,3)+2*g(3,4)), ' (g12+g23)/Q', (g(1,2)+g(2,3))/(2*g(2,3)+2*g(3,4)))
