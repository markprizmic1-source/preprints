"""Batch 1 (next100) check for cat. 9157 (Moscow SWET no. 316, Chicherin to Kopp, 7 July 1921).
usage: python3 -I check.py CYPHERSOLVER_CLONE ORANCHAK_misc-crypto-mysteries_CLONE
Recounts: framing (counter blocks), indicators, order 071, 4-gram score, controls (200 shuffled
bodies with the gap search redone, 500 random width-20 orders), and the share of fully known pairs.
Table: CypherSolver targets/swet1921/key.tsv (frozen SWET table). Order 071: CypherSolver
targets/krestinsky1921no499/key.json and D. Oranchak's swet_open/new_orders.tsv ("new 071").
Transcription: D. Oranchak, swet_open/transcripts/9157.txt. LM: 4-gram counts swet1921/dvp.u32.gz."""
import sys,re,gzip,json,math,random
import numpy as np
CS,DO=sys.argv[1],sys.argv[2]
T=CS+'/targets/'
K={};[K.__setitem__(*l.rstrip('\n').split('\t')[:2]) for l in open(T+'swet1921/key.tsv',encoding='utf8') if not l.startswith('pair')]
D={x:str(i) for i,r in enumerate(open(T+'swet1921/decimal.txt')) for x in r.split()}
lab=lambda s:D.get(s[:2],'?')+D.get(s[2:4],'?')+s[4]
ORDER=[18,1,13,2,14,15,16,8,11,5,9,19,6,7,10,12,3,17,4,0]
kj=json.dumps(json.load(open(T+'krestinsky1921no499/key.json')))
print('order 071 present in krestinsky1921no499/key.json:',', '.join(map(str,ORDER)) in kj or str(ORDER)[1:-1] in kj)
no=[l.split('\t') for l in open(DO+'/cyphersolver-6254-radiogram/swet_open/new_orders.tsv')][1:]
print('order 071 in Oranchak new_orders.tsv:',any(r[0]=='071' and list(map(int,r[3].split()))==ORDER for r in no))
g=[];[g.extend(l.split()[1:]) for l in open(DO+'/cyphersolver-6254-radiogram/swet_open/transcripts/9157.txt') if re.match(r'L\d+:',l)]
C={'00025','00050','00075','00100','00125'}
bl=[[]]
for x in g[1:]:
    if x in C: bl.append([])
    else: bl[-1].append(x if len(x)==5 else x+'?')
print('opener',g[0],'blocks after opener',[len(b) for b in bl],'(expected 24,25,25,25,25,22 for 146 body groups)')
def body(bl,p1=2,p2=21):
    b=[list(x) for x in bl];b[1][p1:p1]=['?????']*15;b[4][p2:p2]=['?????']*13;return sum(b,[])
def stream(b): return ''.join(x[:2]+x[3:] if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
b=body(bl);e=''.join(x[2] for x in b[:10]);l=b[-3]+b[-2]
print('body groups',len(b),'early a/c',lab(e[:5]),lab(e[5:]),'late e/b',lab(l[:5]),lab(l[5:]))
q=stream(b);print('stream',len(q),'-> length 710, fill',len(q)-710);q=q[:710]
# LM
ru='абвгдежзиклмнопрстуфхцчшщыьэюя';A=30
raw=np.frombuffer(gzip.decompress(open(T+'swet1921/dvp.u32.gz','rb').read()),dtype='<u4')
h=raw[:A].astype(np.int64);s0=A;p=(h+50/A)/(h.sum()+50);P=p
for j,wt in ((2,50),(3,25),(4,12)):
    old=h;h=raw[s0:s0+A**j].astype(np.int64);s0+=len(h);P=(h+wt*np.tile(P,A))/np.repeat(old+wt,A)
L4=np.log(P).reshape(A,A,A,A);L3=np.log((np.exp(L4)*p[:,None,None,None]).sum(0));L2=np.log((np.exp(L3)*p[:,None,None]).sum(0))
G=np.zeros((A+1,)*4);G[:A,:A,:A,:A]=L4;G[A,:A,:A,:A]=L3;G[:,A,:A,:A]=L2;G[:,:,A,:A]=np.log(p)
fold=lambda t:t.lower().replace('ё','е').replace('й','и').replace('ъ','ь')
KC={k:[ru.index(c) for c in fold(v) if c in ru] for k,v in K.items()}
lp=np.log(p);PU={k:sum(lp[c] for c in v) for k,v in KC.items()}
def score(q,o):
    n=len(q);w=len(o);row=[None]*n;i=0
    for c in o:
        for r in range(c,n,w):row[r]=q[i];i+=1
    tot=0;m=0;a=bb=cc=A
    for i in range(0,n-1,2):
        x=row[i]+row[i+1]
        if not x.isdigit(): a=bb=cc=A;continue
        m+=1;k=KC.get(x,[])
        if not k: continue
        hh=0
        for d in k: hh+=G[a,bb,cc,d];a,bb,cc=bb,cc,d
        tot+=max(hh-PU[x],-4)
    return tot/max(m,1)
def letters(q,o):
    n=len(q);w=len(o);row=[None]*n;i=0
    for c in o:
        for r in range(c,n,w):row[r]=q[i];i+=1
    prs=[row[i]+row[i+1] for i in range(0,n-1,2)]
    return prs,''.join('·' if '?' in x else K.get(x,'#') for x in prs)
real=score(q,ORDER);print('score (4-gram, per known pair) %.3f'%real)
random.seed(1);mx=[]
for t in range(200):
    bod=sum(bl,[]);random.shuffle(bod);k=0;bs=[]
    for x in bl: bs.append(bod[k:k+len(x)]);k+=len(x)
    mx.append(max(score(stream(body(bs,p1,p2))[:710],ORDER) for p1 in (0,2) for p2 in range(0,35,2)))
print('200 shuffled bodies (gap re-searched): max %.3f, >= real: %d'%(max(mx),sum(x>=real for x in mx)))
ro=[];[ro.append(score(q,random.sample(range(20),20))) for t in range(500)]
print('500 random width-20 orders: max %.3f, >= real: %d'%(max(ro),sum(x>=real for x in ro)))
prs,t=letters(q,ORDER);kn=sum('?' not in x for x in prs)
print('pairs',len(prs),'fully known',kn,'share %.1f%%'%(100*kn/len(prs)))
print(t)
