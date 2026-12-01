# exhaustive scalar checks for the n>=32q version (lambda=1/2)
bad=0
for q in range(2,81):
    for n in sorted(set([32*q,32*q+1,32*q+7,40*q,64*q,100*q])):
        if not (n>4*q+2 and n>=16*q-8 and n-q>=6 and n-3*q+1>=0): bad+=1; print('basic',q,n)
        M=5*n/4-q-1
        if M<1.2*n: bad+=1; print('M',q,n)
        hmax=3*n/4-1  # h < hmax
        # branch 1: all alpha with q+alpha<hmax
        for a in range(1,int(hmax-q)+1):
            if 2*q*a*4/(n-q) <= 2: continue  # unpaid needs beta<4q a/(n-q) with beta>=2
            cost=8*q*a*a*(q+a)/(n-q); left=a*a*(n/4-1)
            if cost>left: bad+=1; print('B1',q,n,a); break
        # branch 2: y with q-1+y<hmax
        for y in range(2,int(hmax-q+1)+1):
            if y <= (n-q)/(2*q): continue  # no unpaid
            cost=8*q*y*y*(q-1+y)/(n-q); D=y*(y-1)*(n/4)
            if cost>D: bad+=1; print('B2',q,n,y); break
        for B in range(3,2*q,2):
            b=(B-1)//2
            slack=b*(b+1)*(n-q)/2
            loss=(8*B**3/27 + B**4/(4.8*n))/1.2 + 8.34*B**4/n
            if slack<=loss: bad+=1; print('SL',q,n,B)
            if n<1.18*B: bad+=1
print('bad',bad)
