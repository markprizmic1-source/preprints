#!/usr/bin/env python3
"""Recount every number in the paper on Berlin SWET radiogram no. 271 (19 April 1921).
usage: python3 check.py /path/to/cyphersolver   (a clone of github.com/dbourdeau/cyphersolver)
Reads, unchanged: targets/swet1921_latin/key.tsv (the German/French SWET table),
targets/swet1921_latin/de.u32.gz (German letter counts), targets/swet1921/decimal.txt (indicator rows)."""
import gzip,json,math,os,random,sys
from collections import Counter
import numpy as np
CS=sys.argv[1]; T=os.path.join(CS,'targets'); H=os.path.dirname(os.path.abspath(__file__))
KL={p[0]:p[1] for p in (l.rstrip('\n').split('\t') for l in open(T+'/swet1921_latin/key.tsv',encoding='utf8')) if p[0]!='pair' and len(p)>1}
DIG={x:str(i) for i,row in enumerate(open(T+'/swet1921/decimal.txt')) for x in row.split()}
# German 4-gram score: counts n=1..4 over a-z, interpolated (Dirichlet 50/25/12); mean log-prob per letter relative to uniform
C=np.frombuffer(gzip.decompress(open(T+'/swet1921_latin/de.u32.gz','rb').read()),dtype='<u4').astype(float)
h=C[:26];st=26;p=(h+50/26)/(h.sum()+50);PR=[p]
for k,a in ((2,50),(3,25),(4,12)):
    old=h;h=C[st:st+26**k];st+=26**k;p=(h+a*np.tile(p,26))/np.repeat(old+a,26);PR.append(p)
L=[np.log(x)+math.log(26) for x in PR]
def score(t):
    s=n=0;ctx=[]
    for ch in t:
        if not('a'<=ch<='z'): ctx=[]
        if ch=='?': s-=1.0;n+=1;continue
        if not('a'<=ch<='z'): continue
        x=ord(ch)-97;idx=0
        for c in ctx: idx=idx*26+c
        s+=L[len(ctx)][idx*26+x];n+=1;ctx=(ctx+[x])[-3:]
    return s/max(n,1)
lab=lambda s:DIG.get(s[:2],'?')+DIG.get(s[2:4],'?')+s[4]
def ind(b):
    e=''.join(x[2] for x in b[:10]);l=''.join(b[-3:-1]);return dict(a=lab(e[:5]),c=lab(e[5:]),e=lab(l[:5]),b=lab(l[5:]))
def stream(b): return ''.join((x[:2]+x[3:]) if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
def inv(seq,o,size):
    w=len(o);row=[None]*size
    for q,c in zip((i for col in o for i in range(col,size,w)),seq[:size]):row[q]=c
    return ''.join('?' if (a is None or b is None or '?' in a+b) else KL.get(a+b,'?') for a,b in zip(row[::2],row[1::2]))
def groups(fn): return [x for l in open(os.path.join(H,fn),encoding='utf8') if not l.startswith('#') for x in l.split()]
K=json.load(open(os.path.join(H,'key.json'),encoding='utf8')); O=tuple(K['order']); N=K['payload_digits']
CNT={'00025','00050','00075','00100','00125'}
# 1. the three copies
A=groups('transcription_A_NARA_head.txt'); P1=groups('transcription_P1_CAW_660-4_pp16-17.txt'); P2=groups('transcription_P2_CAW_660-4_pp74-75.txt')
p2=[x for x in P2[1:] if x not in CNT]
print('A (NARA, opening block): %d groups incl. opener and counter; P1: %d groups; P2: %d groups, %d body groups after counters'%(len(A),len(P1),len(P2),len(p2)))
assert p2[3:5]==['22181','25181'], 'P2 dittography expected at 3-4'
p2=p2[:4]+p2[5:]; p2=p2[:10]+[None]+p2[10:]          # drop the repeated group; P2 lacks 81270 (A has it)
assert len(p2)==137
# 2. collation: start from the earlier two-copy text (A+P1); take majority where three copies, otherwise P2 unless defective
v0=groups('transcription_two_copy_collation_v0.txt')[1:]
col=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'collation.tsv'),encoding='utf8')][1:]
new=v0[:]; rule=Counter()
for i,a,b1,b2,tk,r in col:
    i=int(i); rule[r]+=1
    if r.startswith('no majority'): assert p2[i]==tk; new[i]=tk
    elif r.startswith('majority'): assert tk in (a,b1) and [a,b1,p2[i] or ''].count(tk)>=2; new[i]=tk
    else: new[i]=tk
diff_p2=[i for i in range(137) if p2[i]!=new[i]]
print('collation points:',len(col),dict(rule)); print('positions where the text departs from P2:',diff_p2)
coll=groups('transcription_collated.txt')[1:]; assert coll==new, 'collated file differs from the rule'
print('collated body: %d groups; equals the rule applied to the earlier text and P2'%len(coll))
# 3. indicators, decode, score
print('indicators (collated):',ind(coll),'; stream digits',len(stream(coll)),'payload',N,'fill',len(stream(coll))-N)
t0=inv(stream(v0),O,N); t=inv(stream(coll),O,N)
print('order %s width %d: two-copy text score %.4f; three-copy text score %.4f'%(K['order_code'],len(O),score(t0),score(t)))
assert t+'\n'==open(os.path.join(H,'reading_literal.txt'),encoding='utf8').read(); print('reading:\n'+t)
W=[l.rstrip('\n').split('\t') for l in open(os.path.join(H,'words.tsv'),encoding='utf8') if l.strip() and not l.startswith('#')]
assert ''.join(w[0] for w in W)==t.replace('.',''), 'word spans do not rebuild the decoded text'
c=Counter(w[1] for w in W); n=len(W)
print('words: %d; literal %d (%.1f%%); one-pair repairs %d (%.1f%% with them); unread %d'%(n,c['L'],100*c['L']/n,c['D'],100*(c['L']+c['D'])/n,c['H']))
# 4. controls
obs=score(t); rng=random.Random(271)
ctl=[]
for _ in range(999):
    bb=coll[:]; rng.shuffle(bb); ctl.append(score(inv(stream(bb),O,N)))
print('fixed order, 999 shuffled bodies: %d reach %.4f; best %.4f'%(sum(x>=obs for x in ctl),obs,max(ctl)))
ro=[]
for _ in range(999):
    o=list(range(23)); rng.shuffle(o); ro.append(score(inv(stream(coll),o,N)))
print('999 random width-23 orders on the collated text: %d reach %.4f; best %.4f'%(sum(x>=obs for x in ro),obs,max(ro)))
# collation freedom: on shuffled bodies, let every collation point take whichever of its two readings scores better
pts=[(int(r[0]),r[1],r[4]) for r in col if r[5].startswith('no majority') and r[1] not in('gap',) and '?' not in r[1]]
best=[]
for _ in range(199):
    perm=list(range(137)); rng.shuffle(perm)
    bb=[v0[j] for j in perm]; pos={j:k for k,j in enumerate(perm)}
    s=score(inv(stream(bb),O,N))
    for i,a,b in pts:
        k=pos[i]; cand=bb[:]; cand[k]=b; s2=score(inv(stream(cand),O,N))
        if s2>s: bb,s=cand,s2
    best.append(s)
print('shuffled bodies with free choice at the %d two-copy points (199 runs): best %.4f against %.4f'%(len(pts),max(best),obs))
