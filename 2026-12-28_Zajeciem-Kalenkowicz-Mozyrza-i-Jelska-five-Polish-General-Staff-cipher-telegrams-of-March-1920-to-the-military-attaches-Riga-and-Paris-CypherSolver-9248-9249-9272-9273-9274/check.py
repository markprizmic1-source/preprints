"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]   (transcriptions.txt and values.tsv beside it; fit takes about 15 minutes)

Recounts every figure of the paper: copies compared, units read, digit orders refitted (option fit), 2,000 random orders."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE)
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
T={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='#': continue
    if l[0]=='@': k=tuple(l[1:].split()[:2]);T[k]=[]
    else: T[k]+=l.split()
print('== typed copy against tape')
for (n,s) in T:
    if s=='typed' and (n,'tape') in T:
        a,b=T[n,s],T[n,'tape']; assert len(a)==len(b)
        d=[(x,y) for x,y in zip(a,b) if x!=y]; print(n,'groups',len(a),'differ',len(d),d)
G={n:T[n,s] for n,s in T if s=='typed'}
G['9986R'][G['9986R'].index('2?60')]='2860'      # first digit after the 2 lost in a punch hole; taken from the other copy
# block: copy, first and last+1 group (0 = indicator), digit order (code digit for cipher 0..9). Markers and indicators are left out.
P={'9157A':('9157A',1,130,'9370185426'),'9157R':('9157R',1,130,'9254813670'),
'9157B.pad':('9157B',0,4,'9370185426'),'9157B':('9157B',5,88,'5243179680'),'9157C.pad':('9157C',0,4,'9370185426'),'9157C':('9157C',5,140,'4829375061'),
'9986A':('9986A',1,107,'1359674280'),'9986R':('9986R',1,107,'1564780239'),
'10112.1':('10112',1,92,'5943106872'),'10112.2':('10112',93,144,'6709254813'),
'10189A.1':('10189A',1,78,'6714852903'),'10189A.2':('10189A',79,142,'5187439260'),'10189A.3':('10189A',143,208,'2019546378'),
'10189R.1':('10189R',1,77,'0316754928'),'10189R.2':('10189R',78,141,'2795430816'),'10189R.3':('10189R',141,207,'1269754038'),
'10719A.1':('10719A',1,88,'5638412097'),'10719A.2':('10719A',89,149,'9214807536'),
'10719R.1':('10719R',1,87,'0928451367'),'10719R.2':('10719R',87,171,'7832019564')}
def grp(p): n,a,b,t=P[p]; return G[n][a:b]
U={p:[''.join(P[p][3][int(c)] for c in x) for x in grp(p)] for p in P}
print('== groups between or beside the blocks (indicators and markers)')
for n in G:
    used={i for p in P.values() if p[0]==n for i in range(p[1],p[2])}; print(n,'groups',len(G[n]),'left out',[(i,G[n][i]) for i in range(len(G[n])) if i not in used])
print('== Riga copy against the other copy, digit order removed')
import difflib
for t,a,b in (('9157',['9157A'],['9157R']),('9986',['9986A'],['9986R']),('10189',['10189A.%d'%i for i in(1,2,3)],['10189R.%d'%i for i in(1,2,3)]),('10719',['10719A.1','10719A.2'],['10719R.1','10719R.2'])):
    x=sum((U[p] for p in a),[]); y=sum((U[p] for p in b),[]); s=difflib.SequenceMatcher(None,x,y,autojunk=False)
    print(t,'units',len(x),len(y),'aligned equal',sum(m.size for m in s.get_matching_blocks()))
    for o in s.get_opcodes():
        if o[0]!='equal': print('   ',o[0],x[o[1]:o[2]],y[o[3]:o[4]])
def cls(u):
    r=K.get(u)
    if u in V: return V[u]['tier'],V[u]['value']   # values.tsv goes first (version 2)
    if r and r['value'] and r['grade'] in 'AB': return 'ab',r['value']
    return 'u','<'+u+(':'+r['value']+'?' if r and r['value'] else '')+'>'
TEL=[('9248 = 9157/II',[('common',['9157A']),('Bern',['9157B.pad','9157B']),('London',['9157C.pad','9157C'])]),('9249 = 9986/II',[('',['9986A'])]),('9272 = 10112/II',[('',['10112.1','10112.2'])]),
('9273 = 10189/II',[('',['10189A.1','10189A.2','10189A.3'])]),('9274 = 10719/II',[('Riga copy',['10719R.1','10719R.2'])]),('(9274, copy A)',[('',['10719A.1','10719A.2'])])]
def cnt(ps):
    c=dict.fromkeys(('ab','A','W','P','S','u'),0)
    for p in ps:
        for u in U[p]: c[cls(u)[0]]+=1
    return c
def show(n,c):
    N=sum(c.values()); print('%-26s units %d key A/B %d (%.1f%%) +A %d +W %d +P %d +S %d unread %d | read %d (%.1f%%), without S %.1f%%'%(n,N,c['ab'],100*c['ab']/N,c['A'],c['W'],c['P'],c['S'],c['u'],N-c['u'],100*(N-c['u'])/N,100*(N-c['u']-c['S'])/N))
print('== count'); tot=dict.fromkeys(('ab','A','W','P','S','u'),0)
for n,parts in TEL:
    c=cnt(sum((q for _,q in parts),[])); show(n,c)
    if n[0]!='(':
        for x in c: tot[x]+=c[x]
    if len(parts)>1:
        for m,q in parts: show('   '+m,cnt(q))
    for m,q in parts:
        for p in q: print('     ',p,' '.join(cls(u)[1] for u in U[p]))
show('all five',tot)
import collections; print('values.tsv entries by tier',dict(collections.Counter(r['tier'] for r in V.values())))
if len(sys.argv)>2:
    print('== fit (key vocabulary only, no plaintext)')
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
    for p in P:
        if p.endswith('pad'): continue
        g=grp(p); tau,sc,m=fit.search(g,lp); r=random.Random(1920)
        z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
        print(p,'groups',len(g),'tau',tau,'same' if tau==P[p][3] else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
print('== control: 2000 random digit orders, hits on key grade A/B units')
AB={u for u,x in K.items() if x['value'] and x['grade'] in 'AB'}; r=random.Random(1920)
for p in P:
    if p.endswith('pad'): continue
    g=grp(p); f=lambda t:sum(''.join(t[int(d)] for d in x) in AB for x in g); h=[]
    for _ in range(2000): q=list('0123456789'); r.shuffle(q); h.append(f(q))
    a=f(P[p][3]); print(p,'groups',len(g),'real',a,'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=a for x in h))
