import sys,re
def d(w):
    n=len(w); f=n//2
    A,B=w[:n-f],w[n-f:]
    return B[::-1]+A
for line in sys.stdin:
    print(re.sub(r"[A-Za-zÀ-ÿ]+",lambda m:d(m.group()),line.rstrip()))
