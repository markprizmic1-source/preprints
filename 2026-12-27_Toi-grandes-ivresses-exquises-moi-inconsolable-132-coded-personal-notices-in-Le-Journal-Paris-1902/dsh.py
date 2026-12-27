import sys,re
A='abcdefghijklmnopqrstuvxyz'  # no W
def d(s,k=1):
    def f(c):
        lo=c.lower()
        if lo in A: o=A[(A.index(lo)-k)%25]; return o.upper() if c.isupper() else o
        return c
    return ''.join(f(c) for c in s)
for line in sys.stdin: print(d(line.rstrip('\n'),int(sys.argv[1]) if len(sys.argv)>1 else 1))
