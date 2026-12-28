"""Recounts every figure of the paper. usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]
transcriptions.txt and values.tsv must be beside this file. 'fit' re-derives the digit orders (a few minutes)."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE)
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
T={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    if l[0]=='[': k=l.strip()[1:-1]; T[k]=[]
    else: T[k]+=l.split()
# per sheet: digit orders; a marker group switches to the next order. KW = units of the key word spelled before the marker (not message text)
ORD={'9390':['8170294635','3641807259'],'9391':['5243179680','8039271654'],'9391H':['8039271654'],'9391W':['8039271654'],
     '9392':['2459708163'],'9393':['8039271654','7906348512'],'9393S':['7906348512'],'9394':['6487203159'],'9394R':['6487203159','8127509643']}
MARK={'9390':'9999','9391':'7777','9393':'8888','9394R':'5555'}
KW={'9390':5,'9391':5,'9393':6,'9394R':2}
NAMES=[('9390',['9390']),('9391',['9391','9391H','9391W']),('9392',['9392']),('9393',['9393','9393S']),('9394',['9394','9394R'])]
def parts(s):
    g=T[s] if s=='9394R' else T[s][1:]          # 9394R continues 9394 (no indicator of its own)
    if s in MARK and MARK[s] in g: i=g.index(MARK[s]); return [g[:i-0],g[i+1:]],i
    return [g],None
def units(s):
    P,i=parts(s); out=[]
    for j,g in enumerate(P):
        t=ORD[s][j]; us=[''.join(t[int(d)] for d in x) for x in g]
        if j==0 and i is not None: us=us[:len(us)-KW[s]]
        out+=us
    return out
def cls(u):
    v=V.get(u)
    if v and (u in('1878','0157') or not (K.get(u,{}).get('value') and K[u]['grade'] in 'AB')): return v['tier'],v['value']
    r=K.get(u,{})
    if r.get('value') and r['grade'] in 'AB': return 'P',r['value']
    return 'U','<'+u+'>'
print('Counts of code units in the message text (indicator, key words and markers left out).')
print('P = key grade A/B; K = key grade C that fits; O = others; A/B = new here; C = conjecture; U = no value')
TOT={x:0 for x in 'PKOABCU'}
for n,ss in NAMES:
    c={x:0 for x in 'PKOABCU'}; txt=[]
    for s in ss:
        prev=True
        for u in units(s):
            t,w=cls(u)
            if w.startswith('^') and not prev: t='U'
            c[t]+=1; prev=t not in 'CU'; txt.append(w if t in 'PKOAB' else ('['+w+'?]' if t=='C' else w))
        txt.append('|')
    N=sum(c.values()); f=lambda x:'%d (%.1f%%)'%(x,100*x/N)
    print(f"\n{n}: {N} units. key A/B {f(c['P'])}; +K,O {f(c['P']+c['K']+c['O'])}; +new A {f(c['P']+c['K']+c['O']+c['A'])}; +new B = read {f(c['P']+c['K']+c['O']+c['A']+c['B'])}; conjecture {c['C']}, no value {c['U']}")
    print('  ',' '.join(txt))
    for x in TOT: TOT[x]+=c[x]
N=sum(TOT.values()); r=sum(TOT[x] for x in 'PKOAB')
print(f"\nall: {N} units, read {r} ({100*r/N:.1f}%), key A/B alone {TOT['P']} ({100*TOT['P']/N:.1f}%), without new grade B {r-TOT['B']} ({100*(r-TOT['B'])/N:.1f}%)")
# fits: each stretch with its order; the addenda share the order of the second stretch
STR=[('9390 part 1',parts('9390')[0][0],0),('9390 part 2',parts('9390')[0][1],1),('9391 part 1',parts('9391')[0][0],0),
     ('9391 part 2 + addenda',parts('9391')[0][1]+T['9391H'][1:]+T['9391W'][1:],1),('9392',T['9392'][1:],0),('9393 part 1',parts('9393')[0][0],0),
     ('9393 part 2 + addendum',parts('9393')[0][1]+T['9393S'][1:],1),('9394',T['9394'][1:],0),('9394 Riga part 2',parts('9394R')[0][1],1)]
SRC={'9390':'9390','9391':'9391','9392':'9392','9393':'9393','9394 Riga':'9394R','9394':'9394'}
def order(n,j):
    for k in sorted(SRC,key=len,reverse=True):
        if n.startswith(k): return ORD[SRC[k]][j]
if len(sys.argv)>2:
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
    print('\nfit (rule: >= 8 groups, margin >= 12, >= 15 above the best of 10 shuffled controls)')
    for n,g,j in STR:
        tau,sc,m=fit.search(g,lp); r=random.Random(1920)
        z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
        print(n,'groups',len(g),'order',tau,'same' if tau==order(n,j) else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
print('\ncontrol: 2000 random digit orders, hits on key grade A/B units')
AB={u for u,x in K.items() if x['value'] and x['grade'] in 'AB'}; r=random.Random(1920)
for n,g,j in STR:
    t=order(n,j); f=lambda p:sum(''.join(p[int(d)] for d in x) in AB for x in g); h=[]
    for _ in range(2000): p=list('0123456789'); r.shuffle(p); h.append(f(p))
    print(n,'groups',len(g),'real',f(t),'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=f(t) for x in h))
