#!/usr/bin/env python3
"""Recount every number in the note on Berlin SWET radiogram no. 288 (23 April 1921).
usage: python3 check.py /path/to/cyphersolver"""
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
        if ch=='_': c='  ';continue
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
    return ''.join('_' if '?' in a+b else KEY.get(a+b,'?') for a,b in zip(row[::2],row[1::2]))
K=json.load(open(os.path.join(H,'key.json'),encoding='utf8')); O=K['order']; N=K['payload_digits']; L=K['lost_groups']
g=[x for l in open(os.path.join(H,'transcription_CAW_660-4_p28.txt'),encoding='utf8') if not l.startswith('#') for x in l.split()]
b=g[1:]; print('opener',g[0],'body groups',len(b),'indicators',ind(b))
def build(b,pos): return b[:pos]+['?????']*L['count']+b[pos:]
for pos in range(28,35): print('gap before body %d: score %.4f'%(pos,score(inv(stream(build(b,pos)),O,N))))
bb=build(b,L['insert_before_body_index']); s=stream(bb); print('stream digits %d (25 lost), payload %d, fill %d'%(len(s),N,len(s)-N))
t=inv(s,O,N); print('decode, order %s width %d: score %.4f\n%s'%(K['order_code'],len(O),score(t),t))
assert t+'\n'==open(os.path.join(H,'reading_literal.txt'),encoding='utf8').read()
W=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'words.tsv'),encoding='utf8') if l.strip() and not l.startswith('#')]
assert ''.join(w[0] for w in W).replace('.','')==t.replace('.',''), 'spans do not rebuild the text'
c=Counter(w[1] for w in W); n=len(W)
print('words: %d; literal %d (%.0f%%); doubtful or restored %d (%.0f%% with them); holes %d'%(n,c['L'],100*c['L']/n,c['D'],100*(c['L']+c['D'])/n,c['H']))
obs=score(t); rng=random.Random(288)
ctl=[]
for _ in range(999):
    x=b[:]; rng.shuffle(x); ctl.append(score(inv(stream(build(x,L['insert_before_body_index'])),O,N)))
print('fixed order, 999 shuffled bodies: %d reach %.4f; best %.4f'%(sum(v>=obs for v in ctl),obs,max(ctl)))
ro=[]
for _ in range(999):
    o=list(range(23)); rng.shuffle(o); ro.append(score(inv(s,o,N)))
print('999 random width-23 orders: %d reach %.4f; best %.4f'%(sum(v>=obs for v in ro),obs,max(ro)))
