"""Recount for cat. 9159 (Moscow SWET no. 310 [witness B "nr 320"], Pyatnitsky via Chicherin's channel to Thomas, 7 July 1921).
usage: python3 -I check.py CYPHERSOLVER_CLONE ORANCHAK_misc-crypto-mysteries_CLONE   (run in this folder)
Witness B = transcription_B.txt (CAW I.301.8.660/1 pp. 98-99, our transcription). Witness A = Oranchak swet_open/transcripts/9159.txt
(660/2 pp. 110-111; 14 groups lost around counter 00075 and part resent). Table: CypherSolver swet1921/key.tsv.
Order 079: CypherSolver swet1921 pool.tsv (wire 225). LM: swet1921 dvp.u32.gz 4-grams."""
import sys,re,gzip,json,random,collections
import numpy as np
CS,DO=sys.argv[1],sys.argv[2];T=CS+'/targets/'
K={};[K.__setitem__(*l.rstrip('\n').split('\t')[:2]) for l in open(T+'swet1921/key.tsv',encoding='utf8') if not l.startswith('pair')]
D={x:str(i) for i,r in enumerate(open(T+'swet1921/decimal.txt')) for x in r.split()}
lab=lambda s:D.get(s[:2],'?')+D.get(s[2:4],'?')+s[4]
ORD=None
for l in list(open(T+'swet1921/pool.tsv'))[1:]:
    c,s,w,o=l.rstrip('\n').split('\t')
    if c=='079': ORD=list(map(int,o.split()))
print('order 079 from pool.tsv:',ORD)
C={'00025','00050','00075','00010','00100'}
g=' '.join(l for l in open('transcription_B.txt') if l[0]!='#').split()
body=[x for x in g[1:] if x not in C]
rep=['09832','00926','31710','62562','79651','11282']
i=[j for j in range(len(body)) if body[j:j+6]==rep];print('repeat starts at',i,'body with repeat',len(body))
b=body[:i[1]]+body[i[1]+6:];b=[x[:5] for x in b]
print('body groups',len(b))
A=[];[A.extend(l.split()[1:]) for l in open(DO+'/cyphersolver-6254-radiogram/swet_open/transcripts/9159.txt') if re.match(r'L\d+:',l)]
VAR={22:'63358',31:'04183',35:'63222',24:'42424'}
for k,v in VAR.items(): print('group',k,b[k],'-> A',v,'in A:',v in A); b[k]=v
e=''.join(x[2] for x in b[:10]);L=b[-3]+b[-2];print('early',lab(e[:5]),lab(e[5:]),'late',lab(L[:5]),lab(L[5:]))
def stream(b): return ''.join(x[:2]+x[3:] if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
q=stream(b);print('stream',len(q),'-> 558 + fill',len(q)-558);q=q[:558]
ru='абвгдежзиклмнопрстуфхцчшщыьэюя';AA=30
raw=np.frombuffer(gzip.decompress(open(T+'swet1921/dvp.u32.gz','rb').read()),dtype='<u4')
h=raw[:AA].astype(np.int64);s0=AA;p=(h+50/AA)/(h.sum()+50);P=p
for j,wt in ((2,50),(3,25),(4,12)):
    old=h;h=raw[s0:s0+AA**j].astype(np.int64);s0+=len(h);P=(h+wt*np.tile(P,AA))/np.repeat(old+wt,AA)
L4=np.log(P).reshape(AA,AA,AA,AA);L3=np.log((np.exp(L4)*p[:,None,None,None]).sum(0));L2=np.log((np.exp(L3)*p[:,None,None]).sum(0))
G=np.zeros((AA+1,)*4);G[:AA,:AA,:AA,:AA]=L4;G[AA,:AA,:AA,:AA]=L3;G[:,AA,:AA,:AA]=L2;G[:,:,AA,:AA]=np.log(p)
fold=lambda t:t.lower().replace('ё','е').replace('й','и').replace('ъ','ь')
KC={k:[ru.index(c) for c in fold(v) if c in ru] for k,v in K.items()};lp=np.log(p);PU={k:sum(lp[c] for c in v) for k,v in KC.items()}
def rows(q,o):
    n=len(q);w=len(o);row=[None]*n;i=0
    for c in o:
        for r in range(c,n,w):row[r]=q[i];i+=1
    return [row[i]+row[i+1] for i in range(0,n-1,2)]
def score(q,o):
    tot=m=0;a=bb=cc=AA
    for x in rows(q,o):
        if not x.isdigit(): a=bb=cc=AA;continue
        m+=1;k=KC.get(x,[])
        if not k: continue
        hh=0
        for d in k: hh+=G[a,bb,cc,d];a,bb,cc=bb,cc,d
        tot+=max(hh-PU[x],-4)
    return tot/max(m,1)
real=score(q,ORD);print('score %.3f'%real)
random.seed(2);sh=[]
for t in range(500):
    x=list(b);random.shuffle(x);sh.append(score(stream(x)[:558],ORD))
print('500 shuffled bodies: max %.3f, >= real %d'%(max(sh),sum(s>=real for s in sh)))
ro=[score(q,random.sample(range(20),20)) for t in range(500)];print('500 random width-20 orders: max %.3f'%max(ro))
print(''.join(K.get(x,'#') for x in rows(q,ORD)))
r=[l.rstrip('\n').split('\t') for l in open('words.tsv',encoding='utf8')][1:];c=collections.Counter(x[1] for x in r)
print('words',len(r),dict(c),'literal %.1f%%'%(100*c['L']/len(r)),'with repairs %.1f%%'%(100*(c['L']+c['R'])/len(r)))
