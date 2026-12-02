import re,math,sys
g=lambda a,b: math.sqrt(a*a+b*b)/(a+b)-1/math.sqrt(2)
ok=bad=0; ns=set()
for fn in sys.argv[1:]:
  for L in open(fn):
    if L.startswith('   '): continue
    m=re.match(r'n=(\d+) m=(\d+) r=(\d+) s=(\d+)',L)
    if not m: continue
    n,mm,r,s=map(int,m.groups())
    M2=max(s*(r+2-s),(n-s)*(r+1-n+s))
    e=re.search(r'min_eps=([\d.]+)',L)
    if not e: print('UNSOLVED',L.strip()); bad+=1; continue
    if abs(float(e.group(1))-M2*g(r,r+1))<1e-9: ok+=1; ns.add(n)
    else: bad+=1; print('DIFF',L.strip())
print('ok',ok,'bad',bad,'n values',sorted(ns))
