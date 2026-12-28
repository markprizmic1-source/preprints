import math,collections
import os
c=open(os.environ.get('CORP','corpus2.txt')).read()
Q=collections.Counter(c[i:i+4] for i in range(len(c)-3))
T=collections.Counter(c[i:i+3] for i in range(len(c)-2))
N=sum(Q.values())
def lp4(g):
    q=Q.get(g)
    if q: return math.log(q/T[g[:3]]) if T[g[:3]] else -9
    t=T.get(g[1:])
    return math.log(0.4*t/N*30) if t else -10
def score(s):
    s=s.replace('?','')  # gaps contribute nothing
    return sum(lp4(s[i:i+4]) for i in range(len(s)-3))/max(1,len(s)-3)
