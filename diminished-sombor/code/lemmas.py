# Numerical check (exact rational-ish via mpmath high precision) of the inequalities used in the proofs
from mpmath import mp, mpf, sqrt
mp.dps=50
def g(a,b): a=mpf(a);b=mpf(b); return sqrt(a*a+b*b)/(a+b)-1/sqrt(2)
bad=[]
for r in range(2,20001):
    chk={
     'L2b 2g(r+1,r+2)>g(r,r+1)': (r>=2, 2*g(r+1,r+2)>g(r,r+1)),
     'L2c g(r+1,r+2)+g(r+2,r+3)>g(r,r+1)': (r>=3, g(r+1,r+2)+g(r+2,r+3)>g(r,r+1)),
     'L2d1 g(r,r+2)>2g(r,r+1)': (r>=2, g(r,r+2)>2*g(r,r+1)),
     'L2d2 g(r-1,r+1)>2g(r,r+1)': (r>=2, g(r-1,r+1)>2*g(r,r+1)),
     'L2d3 g(r-1,r+1)>g(r-1,r)+g(r,r+1)': (r>=2, g(r-1,r+1)>g(r-1,r)+g(r,r+1)),
     'L2e g(r+1,r+3)>g(r,r+1)': (r>=2, g(r+1,r+3)>g(r,r+1)),
     'L2f 2g(r,r+1)>g(r-1,r)': (r>=3, 2*g(r,r+1)>g(r-1,r)),
     'L2g g(r,r+1)+g(r+1,r+2)>g(r-1,r)': (r>=4, g(r,r+1)+g(r+1,r+2)>g(r-1,r)),
     'L2h g(r,r+2)>g(r-1,r)': (r>=3, g(r,r+2)>g(r-1,r)),
    }
    for k,(applies,ok) in chk.items():
        if applies and not ok: bad.append((r,k))
print('violations:',bad[:10], len(bad))
# boundary cases
print('L2c at r=2 (should fail):', g(3,4)+g(4,5)>g(2,3), ' L2g at r=3:', g(3,4)+g(4,5)>g(2,3))
