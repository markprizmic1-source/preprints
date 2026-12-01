# check the scalar inequalities of the linear-range proof for n>=128q
bad=0
for q in list(range(2,60))+[100,200,500]:
    for n in [128*q, 128*q+1, 150*q, 200*q, 1000*q]:
        amax=int(7*n/8-1-q)
        # branch 1 hub: (n/8-1)(n-q) >= 8q(q+alpha) for alpha<=amax
        if (n/8-1)*(n-q) < 8*q*(q+amax): bad+=1; print('B1',q,n)
        # branch1 base: n-3q+1>=0 and n-q-2-alpha >= n/8-1
        if n-3*q+1<0: bad+=1
        # branch 2: n(n-q) >= 128 q (q-1+y) for y<=7n/8-q
        ymax=int(7*n/8-q)
        if n*(n-q) < 128*q*(q-1+ymax): bad+=1; print('B2',q,n)
        # y=1 no unpaid: 4q/(n-q) < 1
        if 4*q/(n-q)>=1: bad+=1
        # M>=n: 9n/8 - q - 1 >= n
        if 9*n/8-q-1 < n: bad+=1; print('M',q,n)
        # slack vs loss for all beta' in 1..q-1
        for b in range(1,q):
            B=2*b+1
            loss=8*B**3/27 + B**4/(4*n) + 12*B**4/n
            slack=b*(b+1)*(n-q)/2
            if slack<=loss: bad+=1; print('SL',q,n,b)
        if n<3*(2*q-1): bad+=1
print('bad',bad)
