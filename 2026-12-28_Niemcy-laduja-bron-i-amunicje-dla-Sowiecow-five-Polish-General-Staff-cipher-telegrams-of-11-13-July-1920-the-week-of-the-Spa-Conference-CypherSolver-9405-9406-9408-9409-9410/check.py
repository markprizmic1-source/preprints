"""Recounts every figure of the paper. usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]
transcriptions.txt and values.tsv must be beside this file. 'fit' re-derives the digit orders (a few minutes; NumPy)."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE)
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
AB={u for u,r in K.items() if r['value'] and r['grade'] in('A','B')}
S=[]  # stretches: (telegram, page, order, groups)
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    t=l.split()
    if not t or l[0] in '#K': continue
    if l[0]=='@': S.append((t[0][1:],t[1],t[2],[])); continue
    S[-1][3].extend(t)
dec=lambda o,g:''.join(o[int(c)] for c in g)
def units(n,p): return [dec(o,g) for a,b,o,G in S if (a,b)==(n,p) for g in G]
print('second encipherment gives the same units: 9405',units('9405','111')==units('9405','115'),'| 9408',units('9408','121')==units('9408','122'))
def cls(u):
    if u in V and (u in('1878','9799') or u not in AB): return V[u]['tier'],V[u]['value']
    if u in AB: return 'AB',K[u]['value']
    return 'U',u
print('AB = key grade A/B; K = key grade C that fits; X = from other readings; P = new, supported; S = new, one place; C = conjecture; U = open')
ORD=['AB','K','X','P','S','C','U']; TOT=dict.fromkeys(ORD,0); USED=set()
def line(n,c):
    N=sum(c.values()); f=lambda x:'%d (%.1f%%)'%(x,100*x/N); a=c['AB']; b=a+c['K']+c['X']; d=b+c['P']; e=d+c['S']
    print(f"{n}: {N} units | key A/B {f(a)} | +K,X {f(b)} | +P {f(d)} | +S = read {f(e)} | C {c['C']} U {c['U']}")
for n,p in(('9405','111'),('9406','116'),('9408','122'),('9409','124'),('9410','126')):
    c=dict.fromkeys(ORD,0); out=[]
    for u in units(n,p):
        t,w=cls(u); c[t]+=1; USED.add(u); out.append(w if t not in 'CU' else '['+(w+'?' if t=='C' else u)+']')
    line(n,c); print('   ',' '.join(out))
    for x in ORD: TOT[x]+=c[x]
line('all',TOT)
if len(sys.argv)>2:
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
    print('fit (rule: >= 8 groups, margin >= 12, >= 15 above the best of 10 shuffled controls)')
    for n,p,o,g in S:
        tau,sc,m=fit.search(g,lp); r=random.Random(1920)
        z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
        print(n,'p.',p,'groups',len(g),'order',tau,'same' if tau==o else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
print('control: 2000 random digit orders, hits on key grade A/B units'); r=random.Random(1920)
for n,p,o,g in S:
    f=lambda q:sum(dec(q,x) in AB for x in g); h=[]
    for _ in range(2000): q=list('0123456789'); r.shuffle(q); h.append(f(q))
    print(n,'p.',p,'groups',len(g),'real',f(o),'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=f(o) for x in h))
