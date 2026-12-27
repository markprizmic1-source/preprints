#!/usr/bin/env python3
"""Recount every number in the paper on Berlin SWET radiogram no. 263 (19 April 1921).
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
# 1. copies
P2=groups('transcription_P2_CAW_660-4_pp93-95.txt'); P1=groups('transcription_P1_CAW_660-4_pp8-9.txt')
CNT=['00025','00950','00075','00100','00125','00150','00175']
pos=[i for i,x in enumerate(P2) if x in CNT]
print('P2: %d groups; counters at positions %s (opener = position 0); body groups %d'%(len(P2),pos,len(P2)-1-len(pos)))
assert pos==[25*k+k-1 for k in range(1,8)][:0] or all(pos[k]==26*(k+1)-1 for k in range(7)), 'counters out of place'
b2=[x for x in P2[1:] if x not in CNT]; b1=P1[1:]
assert P1[0]==P2[0]
diff=[i for i in range(len(b1)) if b1[i]!=b2[i]]
print('P1: %d body groups (breaks off); differs from P2 at body %s'%(len(b1),diff))
print('P1 alone, indicators (last groups missing):',ind(b1))
print('P2 indicators:',ind(b2),'; stream digits',len(stream(b2)),'; payload',N,'fill',len(stream(b2))-N)
# 2. collation
coll=b2[:]
rows=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'collation.tsv'),encoding='utf8')][1:]
for i,p1,p2,tk,why in rows:
    i=int(i)
    if i<len(b1): assert b1[i]==p1 and b2[i]==p2
    coll[i]=tk
assert coll==groups('transcription_collated.txt')[1:]; print('collated body: %d groups, %d collation points; equals transcription_collated.txt'%(len(coll),len(rows)))
# 3. decode and count
for name,b in (('P2 as transcribed',b2),('collated',coll)):
    print('%s: order %s width %d length %d score %.4f'%(name,K['order_code'],len(O),N,score(inv(stream(b),O,N))))
t=inv(stream(coll),O,N); print('reading:\n'+t)
assert t+'\n'==open(os.path.join(H,'reading_literal.txt'),encoding='utf8').read()
W=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'words.tsv'),encoding='utf8') if l.strip() and not l.startswith('#')]
assert ''.join(w[0] for w in W)==t.replace('.',''), 'word spans do not rebuild the text'
c=Counter(w[1] for w in W); n=len(W)
print('words: %d; literal %d (%.1f%%); one-pair repairs %d (%.1f%% with them); unread %d'%(n,c['L'],100*c['L']/n,c['D'],100*(c['L']+c['D'])/n,c['H']))
# 4. controls
obs=score(t); rng=random.Random(263)
ctl=[score(inv(stream(rng.sample(coll,len(coll))),O,N)) for _ in range(999)]
print('fixed order, 999 shuffled bodies: %d reach %.4f; best %.4f'%(sum(x>=obs for x in ctl),obs,max(ctl)))
ro=[]
for _ in range(999):
    o=list(range(23)); rng.shuffle(o); ro.append(score(inv(stream(coll),o,N)))
print('999 random width-23 orders: %d reach %.4f; best %.4f'%(sum(x>=obs for x in ro),obs,max(ro)))
