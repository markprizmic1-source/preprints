"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]
Recounts every share in the paper from transcriptions.txt, values.tsv and CypherSolver targets/kodst1920/key.tsv.
'fit' also re-derives each digit order with the target's fit.py (all 10! orders; about 1 minute a text) and runs
ten seeded in-group shuffles; a control of 2,000 random digit orders always runs."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
# digit orders (code digit for cipher 0..9), one per key segment
TAU={'9241':['7549280613'],'9242':['9148607352'],'9253P':['6487203159'],'9253B':['6901724538'],'9243':['3160829547'],
     '9254':['0691785432','0945183726','3670492581','7093645821','8732490615']}
SWITCH={'7777','0000','5555','3333'}          # 9254: key-change marker, next group = new indicator
T={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    if l[0]=='@': k=l[1:].strip(); T[k]=[]
    else: T[k]+=l.split()
def segments(k):
    g=T[k]; segs=[]; cur=[]; ind=g[0]; i=1
    while i<len(g):
        if k=='9254' and g[i] in SWITCH: segs.append((ind,cur)); ind=g[i+1]; cur=[]; i+=2; continue
        cur.append(g[i]); i+=1
    segs.append((ind,cur)); return segs
def units(k): return [[''.join(t[int(d)] for d in x) for x in body] for (ind,body),t in zip(segments(k),TAU[k])]
COLS=['A/B','O','X','P','S','C','unread']
def cls(u):
    r=K.get(u,{}); val=r.get('value') or ''
    if val and r['grade'] in 'AB' and u!='8770': return 'A/B'
    if u in V:
        t=V[u]['tier']
        if t in('O','X','P','S','C'): return t
    return 'unread'
tot=dict.fromkeys(COLS,0)
print('text  units  '+'  '.join(COLS)+'   key A/B alone | + others (O,X) | + this paper (P,S) | + key C checked')
for k in TAU:
    us=[u for s in units(k) for u in s]; n=dict.fromkeys(COLS,0)
    for u in us: n[cls(u)]+=1
    N=len(us); f=lambda *c:100*sum(n[x] for x in c)/N
    print('%-6s %4d  '%(k,N)+'  '.join('%3d'%n[c] for c in COLS)+'   %5.1f%% | %5.1f%% | %5.1f%% | %5.1f%%'%(f('A/B'),f('A/B','O','X'),f('A/B','O','X','P','S'),f('A/B','O','X','P','S','C')))
    for c in COLS: tot[c]+=n[c]
N=sum(tot.values()); f=lambda *c:100*sum(tot[x] for x in c)/N
print('%-6s %4d  '%('all',N)+'  '.join('%3d'%tot[c] for c in COLS)+'   %5.1f%% | %5.1f%% | %5.1f%% | %5.1f%%'%(f('A/B'),f('A/B','O','X'),f('A/B','O','X','P','S'),f('A/B','O','X','P','S','C')))
print('without S (values forced only here): %.1f%%'%f('A/B','O','X','P','C'))
print('note: 8770 is grade B "ną" in key.tsv; counted under P as "ły" (see values.tsv)')
AB={u for u,x in K.items() if x['value'] and x['grade'] in 'AB'}
if len(sys.argv)>2:
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
for k in TAU:
    for j,((ind,g),t) in enumerate(zip(segments(k),TAU[k])):
        if len(sys.argv)>2:
            tau,sc,m=fit.search(g,lp); r=random.Random(1920)
            z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
            print(k,'seg',j+1,'ind',ind,'groups',len(g),'tau',tau,'same' if tau==t else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
        h=[]; r=random.Random(1920); hit=lambda p:sum(''.join(p[int(d)] for d in x) in AB for x in g)
        for _ in range(2000): p=list('0123456789'); r.shuffle(p); h.append(hit(p))
        print('  random control',k,'seg',j+1,'A/B hits real',hit(t),'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=hit(t) for x in h))
