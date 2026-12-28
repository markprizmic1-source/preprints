"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]
Recounts every share in the paper from transcriptions.txt, values.tsv and CypherSolver targets/kodst1920/key.tsv.
'fit' also re-derives each digit order with the target's fit.py (all 10! orders) and runs ten seeded in-group
shuffles; a control of 2,000 random digit orders always runs."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
# digit orders (code digit for cipher 0..9), one per key segment; R1, R2 = Riga copies of 9257 (not counted)
TAU={'9285':['0316749528','7928054316','7954280316'],'9257':['0268439571','9145670823'],'9261':['0812756439'],
     '9257R1':['1802954763'],'9257R2':['8294567130']}
COUNTED=['9285','9257','9261']
# units at the end of a segment that spell the key word naming the next digit order (not message text)
KEYWORD={('9285',0):2,('9285',1):2,('9257',0):2}   # persona (4376 + ^7), pol-or, am-or
T={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    if l[0]=='@': k=l[1:].split()[0]; T[k]=[]
    else: T[k]+=l.split()
def segments(k):
    segs=[]; cur=None
    for x in T[k]:
        if cur is None: ind=x; cur=[]; continue
        if len(set(x))==1: segs.append((ind,cur)); ind=x; cur=[]; continue   # 1111, 5555, 6666: key change
        cur.append(x)
    segs.append((ind,cur)); return segs
def dec(x,t): return ''.join(t[int(d)] for d in x)
def text_units(k):
    out=[]
    for j,((ind,g),t) in enumerate(zip(segments(k),TAU[k])):
        us=[dec(x,t) for x in g]; n=KEYWORD.get((k,j),0)
        out+= us[:len(us)-n] if n else us
    return out
COLS=['A/B','O','X','P','S','C','unread']
def cls(u):
    r=K.get(u,{})
    if r.get('value') and r['grade'] in('A','B'): return 'A/B'
    if u in V: return V[u]['tier']
    return 'unread'
tot=dict.fromkeys(COLS,0)
print('text   units  '+'  '.join(COLS)+'   key A/B alone | + O, X | + P, S | + C')
for k in COUNTED:
    us=text_units(k); n=dict.fromkeys(COLS,0)
    for u in us: n[cls(u)]+=1
    N=len(us); f=lambda *c:100*sum(n[x] for x in c)/N
    print('%-6s %5d  '%(k,N)+'  '.join('%3d'%n[c] for c in COLS)+'   %5.1f%% | %5.1f%% | %5.1f%% | %5.1f%%'%(f('A/B'),f('A/B','O','X'),f('A/B','O','X','P','S'),f('A/B','O','X','P','S','C')))
    for c in COLS: tot[c]+=n[c]
N=sum(tot.values()); f=lambda *c:100*sum(tot[x] for x in c)/N
print('%-6s %5d  '%('all',N)+'  '.join('%3d'%tot[c] for c in COLS)+'   %5.1f%% | %5.1f%% | %5.1f%% | %5.1f%%'%(f('A/B'),f('A/B','O','X'),f('A/B','O','X','P','S'),f('A/B','O','X','P','S','C')))
print('without S (values forced only here): %.1f%%'%f('A/B','O','X','P','C'))
# key-word units and the Riga copies
for (k,j),n in KEYWORD.items():
    g=segments(k)[j][1]; print('key word',k,'seg',j+1,':',' '.join((K.get(dec(x,TAU[k][j]),{}).get('value') or '<'+dec(x,TAU[k][j])+'>') for x in g[-n:]),'-> next order',TAU[k][j+1])
AB={u for u,x in K.items() if x.get('value') and x['grade'] in('A','B')}
if len(sys.argv)>2:
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
for k in TAU:
    for j,((ind,g),t) in enumerate(zip(segments(k),TAU[k])):
        if len(sys.argv)>2:
            tau,sc,m=fit.search(g,lp); r=random.Random(1920)
            z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
            print(k,'seg',j+1,'ind',ind,'groups',len(g),'tau',tau,'same' if tau==t else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
        h=[]; r=random.Random(1920); hit=lambda p:sum(dec(x,p) in AB for x in g)
        for _ in range(2000): p=list('0123456789'); r.shuffle(p); h.append(hit(p))
        print('  random control',k,'seg',j+1,'groups',len(g),'A/B hits real',hit(t),'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=hit(t) for x in h),flush=True)
