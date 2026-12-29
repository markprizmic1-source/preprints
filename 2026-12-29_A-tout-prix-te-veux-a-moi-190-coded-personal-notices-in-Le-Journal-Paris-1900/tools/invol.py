from keys import *
import random,math,sys
T=sys.argv[1]
s=fold(T);A=A26
def apply(m,t):
    return ''.join(m.get(c,c) if c.isalpha() else c for c in t)
def score(m):
    return qs(re.sub('[^a-z]','',apply(m,s)))
best=None
for run in range(30):
    rnd=random.Random(run);m={c:c for c in A}
    for _ in range(4):
        a,b=rnd.sample(A,2);x,y=m[a],m[b];m[a],m[x]=x,a;m[b],m[y]=y,b
    c=score(m)
    for n in range(5000):
        a,b=rnd.sample(A,2);old=dict(m)
        # toggle: make a<->b swap (undo their existing pairs)
        pa,pb=m[a],m[b];m[pa]=pa;m[pb]=pb;m[a]=b;m[b]=a
        d=score(m)
        if d>c or rnd.random()<math.exp((d-c)/(.15*(1-n/5000)+.002)):c=d
        else:m=old
    if best is None or c>best[0]:best=(c,dict(m))
c,m=best
print(round(c,2),' '.join(f'{a}{b}' for a,b in m.items() if a<b));print(apply(m,s))
