import math
g=lambda a,b: math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
worst=1e9; worst0=1e9
for q in range(2,3):
  for n in range(5, 600):
    c=g(n-1-q,n-q)
    for a in range(0,n-1):
        for b in range(a+1,n-1):
            W=g(n-1-b,n-1-a)/c
            if a+b>=2*q:
                m=W/(b-a)**2-1
                if m<worst: worst=m; wa=(q,n,a,b)
            elif a+b==2*q-1 and a>=q-1:
                assert abs(W-1)<1e-9 or (b-a)>1
    if q==2:
        for b in (1,2,3):
            W=g(n-1-b,n-1)/c
            if n>=9: assert W>=b*b*(1-2/(n-2)), (n,b,W)
print('min W/(b-a)^2-1 over S>=2q:',worst,wa)
