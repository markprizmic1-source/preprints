#!/usr/bin/env python3
"""Recount every number in the paper on Berlin SWET radiogram no. 183 (5 April 1921).
usage: python3 check.py /path/to/cyphersolver   (a clone of github.com/dbourdeau/cyphersolver)
Reads, unchanged: targets/swet1921/key.tsv (the SWET table), decimal.txt (indicator rows),
texts/*/ru.txt (Russian sample for the trigram score)."""
import glob,json,math,os,random,re,sys
from collections import Counter
CS=sys.argv[1]; T=os.path.join(CS,'targets','swet1921'); H=os.path.dirname(os.path.abspath(__file__))
KEY={p[0]:p[1] for p in (l.rstrip('\n').split('\t') for l in open(T+'/key.tsv',encoding='utf8')) if p[0]!='pair' and len(p)>1}
DIG={x:str(i) for i,row in enumerate(open(T+'/decimal.txt')) for x in row.split()}
ABC='абвгдежзийклмнопрстуфхцчшщъыьэюя'; tri,bi=Counter(),Counter()
for f in glob.glob(T+'/texts/*/ru.txt'):
    s='  '+re.sub(f'[^{ABC}]','',open(f,encoding='utf8').read().lower().translate(str.maketrans('ёй','еи')))
    for i in range(2,len(s)): tri[s[i-2:i+1]]+=1; bi[s[i-2:i]]+=1
def score(t):
    s=n=0;c='  '
    for ch in t:
        if ch=='?': c='  ';s-=1.5;n+=1;continue
        if ch not in ABC: continue
        s+=math.log((tri[c+ch]+.3)/(bi[c]+.3*32))+math.log(32);n+=1;c=(c+ch)[-2:]
    return s/max(n,1)
lab=lambda s:DIG.get(s[:2],'?')+DIG.get(s[2:4],'?')+s[4]
def ind(b):
    e=''.join(x[2] for x in b[:10]);l=''.join(b[-3:-1]);return dict(a=lab(e[:5]),c=lab(e[5:]),e=lab(l[:5]),b=lab(l[5:]))
def stream(b): return ''.join((x[:2]+x[3:]) if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
def inv(seq,o,size):
    w=len(o);row=[None]*size
    for p,c in zip((i for col in o for i in range(col,size,w)),seq[:size]):row[p]=c
    return ''.join(KEY.get(a+b,'?') for a,b in zip(row[::2],row[1::2]))
def groups(fn): return [x for l in open(os.path.join(H,fn),encoding='utf8') if not l.startswith('#') for x in l.split()]
K=json.load(open(os.path.join(H,'key.json'),encoding='utf8')); O=tuple(K['order']); N=K['payload_digits']
# typed copy: drop counters, keep the first transmission, drop the resend between the two 0050
g=groups('transcription_typed.txt'); op=g[0]; body=[]; i=1; seen50=0
while i<len(g):
    x=g[i]
    if x in('00250','00075','00100','00125'): i+=1; continue
    if x=='0050':
        seen50+=1; i+=1
        if seen50==1:
            j=g.index('0050',i); print('typed: resend of',j-i,'groups after the first 0050 removed'); i=j
        continue
    body.append(x); i+=1
print('typed: opener',op,'body groups',len(body),'payload digits',len(stream(body)),'indicators',ind(body))
Hh=groups('transcription_handwritten.txt')[1:]; print('handwritten: body groups',len(Hh))
# collation
coll=body[:]; var=0
for l in open(os.path.join(H,'collation.tsv'),encoding='utf8').read().split('\n')[1:]:
    if not l: continue
    k,t,h,tk,why=l.split('\t'); k=int(k)-1; assert body[k]==t; coll[k]=tk; var+=1
assert coll==groups('transcription_collated.txt')[1:], 'collated file differs'
print('collation: variant groups',var,'; collated body equals transcription_collated.txt')
for name,b in (('typed',body),('collated',coll)):
    s=stream(b); t=inv(s,O,N); print(f'{name}: order {K["order_code"]} width {len(O)}, {len(s)} digits, fill {len(s)-N}, score {score(t):.4f}')
print('reading (collated):\n'+t)
assert t+'\n'==open(os.path.join(H,'reading_literal.txt'),encoding='utf8').read()
D=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'words.tsv'),encoding='utf8') if l.strip() and not l.startswith('#')]
L=sum(d[1]=='L' for d in D); Dd=sum(d[1]=='D' for d in D)
print('words: %d literal, %d restored, %d holes, %d in all: %.1f%% literal, %.1f%% with restored'%(L,Dd,len(D)-L-Dd,len(D),100*L/len(D),100*(L+Dd)/len(D)))
obs=score(t); rng=random.Random(14); ctl=[]
for _ in range(999):
    bb=coll[:]; rng.shuffle(bb); ctl.append(score(inv(stream(bb),O,N)))
print('fixed order, 999 shuffled bodies: %d score >= %.4f; best %.4f'%(sum(x>=obs for x in ctl),obs,max(ctl)))
S=[float(l.split('\t')[1]) for l in open(os.path.join(H,'search_controls.tsv')) if l.strip()]
print('full search on %d shuffled bodies (search_controls.tsv, 4-gram score of solver/sa4.c): best %.4f; the real typed copy reaches 1.1511'%(len(S),max(S)))
