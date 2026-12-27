#!/usr/bin/env python3
"""Recount every number in the paper on SWET relay no. 180 (CypherSolver cat. 6672).
usage: python3 check.py /path/to/cyphersolver-clone   (run in this folder; about 1 minute)"""
import sys,os,re,math,glob,random,json
CS=sys.argv[1] if len(sys.argv)>1 else '../cyphersolver'
T=os.path.join(CS,'targets','swet1921')
KEY={};DIG={}
for l in open(os.path.join(T,'key.tsv'),encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if p[0]!='pair' and len(p)>1:KEY[p[0]]=p[1]
for i,r in enumerate(open(os.path.join(T,'decimal.txt'))):
    for x in r.split():DIG[x]=str(i)
k=json.load(open('key.json'));O=k['order'];FILL=k['fill']
ABC='абвгдежзийклмнопрстуфхцчшщъыьэюя';fold=str.maketrans('ёй','еи');tri={};bi={}
for f in sorted(glob.glob(os.path.join(T,'texts/*/ru.txt'))):
    s='  '+re.sub('[^'+ABC+']','',open(f,encoding='utf8').read().lower().translate(fold))
    for i in range(2,len(s)):tri[s[i-2:i+1]]=tri.get(s[i-2:i+1],0)+1;bi[s[i-2:i]]=bi.get(s[i-2:i],0)+1
def score(t):
    s=n=0;c='  '
    for ch in t:
        if ch=='?':c='  ';s-=1.5;n+=1;continue
        if ch not in ABC:continue
        s+=math.log((tri.get(c+ch,0)+.3)/(bi.get(c,0)+.3*32)*32);n+=1;c=(c+ch)[-2:]
    return s/max(n,1)
g=[x for l in open('transcription_collated.txt') if not l.startswith('#') for x in l.split()]
opener=g[0];kk=25;b=[];cnt=[]
for x in g[1:]:
    if x==f'{kk:05d}':cnt.append(x);kk+=25;continue
    b.append(x)
lab=lambda s:DIG.get(s[:2],'?')+DIG.get(s[2:4],'?')+s[4]
e=''.join(s[2] for s in b[:10]);la=''.join(b[-3:-1])
def stream(b):return ''.join((x[:2]+x[3:]) if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
def dec(q,o,f):
    q=q[:len(q)-f];n,w=len(q),len(o);r=[None]*n
    for p,ch in zip([i for c in o for i in range(c,n,w)],q):r[p]=ch
    return ''.join(KEY.get(a+c,'?') for a,c in zip(r[::2],r[1::2]))
q=stream(b);t=dec(q,O,FILL);S=score(t)
print('groups on the sheet (with opener and counters):',len(g))
print('opener',opener,'| counters',' '.join(cnt),'| body groups',len(b))
print('indicators early: order',lab(e[:5]),'length',lab(e[5:]),'| late: order',lab(la[5:]),'length',lab(la[:5]))
print('stream digits',len(q),'| fill',FILL,'| pairs',(len(q)-FILL)//2,'| width',len(O))
print('decryption matches decryption.txt:',t==open('decryption.txt').read().strip())
print('trigram score %.3f'%S)
W=[l.rstrip('\n').split('\t') for l in open('words.tsv',encoding='utf8')][1:]
plain=t.replace('"','').replace('.','')
print('words.tsv covers the decryption exactly:',''.join(x[3] for x in W)==plain)
n=len(W);L=sum(x[2]=='literal' for x in W);R=sum(x[2]=='restored' for x in W);U=sum(x[2]=='unread' for x in W)
print('words %d: literal %d (%.1f%%), restored %d, unread %d'%(n,L,100*L/n,R,U))
rng=random.Random(20261227)
best=-9;ge=0
for _ in range(999):
    c=b[:];rng.shuffle(c);s=score(dec(stream(c),O,FILL));best=max(best,s);ge+=s>=S
print('control 1, 999 shuffled bodies with the order fixed: best %.3f, at or above %d'%(best,ge))
best=-9;ge=0
for _ in range(999):
    o=list(range(len(O)));rng.shuffle(o);s=score(dec(q,o,FILL));best=max(best,s);ge+=s>=S
print('control 2, 999 random 29-column orders on the real stream: best %.3f, at or above %d'%(best,ge))
