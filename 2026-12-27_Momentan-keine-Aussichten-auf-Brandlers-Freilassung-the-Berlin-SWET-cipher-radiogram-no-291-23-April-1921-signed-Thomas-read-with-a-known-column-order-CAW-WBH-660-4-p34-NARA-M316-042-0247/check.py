#!/usr/bin/env python3
"""Recount every number in the paper on Berlin SWET radiogram no. 291 (23 April 1921).
Usage: python3 check.py /path/to/cyphersolver   (a clone of github.com/dbourdeau/cyphersolver; Python 3 with numpy)."""
import sys,os,json,gzip,math,random,difflib,csv
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(sys.argv[1] if len(sys.argv)>1 else 'cyphersolver','targets')
def tsv(p): return {r[0]:r[1] for r in csv.reader(open(p,encoding='utf8'),delimiter='\t') if r and r[0]!='pair'}
BASE=tsv(T+'/swet1921_latin/key.tsv'); EXT=tsv(T+'/swet1921_latin/extended_key.tsv')
K=json.load(open(os.path.join(H,'key.json'),encoding='utf8')); O=K['order']; N=K['payload_digits']
DIG={x:str(i) for i,row in enumerate(open(T+'/swet1921/decimal.txt').read().splitlines()) for x in row.split()}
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
    e=''.join(x[2] for x in b[:10]);l=''.join(b[-3:-1]);return lab(e[:5]),lab(e[5:]),lab(l[:5]),lab(l[5:])
def stream(b): return ''.join((x[:2]+x[3:]) if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
def dec(b,key,o=O):
    s=stream(b); size=len(s)-(len(s)-N); w=len(o); row=[None]*N
    for q,c in zip((i for col in o for i in range(col,N,w)),s[:N]): row[q]=c
    return ''.join('?' if '?' in a+b2 else key.get(a+b2,'?') for a,b2 in zip(row[::2],row[1::2]))
def groups(fn): return [x for l in open(os.path.join(H,fn),encoding='utf8') if not l.startswith('#') for x in l.split()]
CNT={'%05d'%n for n in range(25,1000,25)}
A=groups('transcription_A_NARA_042-0247.txt'); P=groups('transcription_P_CAW_660-4_p34.txt')
assert A[-1]==P[-1]=='10000' and A[0]==P[0]=='79153'
a=[x for x in A[1:] if x not in CNT]; pb=[x for x in P[1:] if x not in CNT]
print('copy A: %d groups, %d body groups after opener and counters; copy P: %d groups, %d body groups'%(len(A),len(a),len(P),len(pb)))
# Rule 1: the doubled 54107 (both copies) is one group; A's 50095 55195 stand for P's one group 50195 (counter spacing).
i=a.index('54107'); assert a[i+1]=='54107'; del a[i]
i=pb.index('54107'); assert pb[i+1]=='54107'; del pb[i]
i=a.index('50095'); assert a[i+1]=='55195'; a[i:i+2]=['50195*']
sm=difflib.SequenceMatcher(None,[x.rstrip('*') for x in a],pb,autojunk=False)
coll=[];points=[];aonly=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': coll+=a[i1:i2]
    elif tag=='delete': coll+=a[i1:i2]; aonly+=i2-i1
    elif tag=='replace' and i2-i1==j2-j1:
        for x,y in zip(a[i1:i2],pb[j1:j2]): points.append((len(coll),x,y)); coll.append(x)
    else: raise SystemExit('unexpected alignment')
coll=[x.rstrip('*') for x in coll]
print('A-only groups (lost on P):',aonly,'; differing points:',len(points),'; body groups:',len(coll))
# Rule 2: where one copy has an illegible digit, take the other.
free=[]
for k,x,y in points:
    if '?' in x: coll[k]=y
    elif '?' in y: coll[k]=x
    else: free.append((k,x,y))
KEY=dict(BASE); KEY.update({k:v for k,v in EXT.items() if k in('27','30','75')}); KEY.update(K['proposed_pairs'])
# Rule 3: at points where both copies are legible and differ, take the combination with the best score.
def best(b):
    bs=None
    for m in range(2**len(free)):
        t=b[:]
        for j,(k,x,y) in enumerate(free): t[k]=y if m>>j&1 else x
        s=score(dec(t,KEY))
        if bs is None or s>bs[0]: bs=(s,t,m)
    return bs
s,coll,m=best(coll)
print('legible disagreements:',len(free),'; taken from P:',[f'{k}:{y}' for j,(k,x,y) in enumerate(free) if m>>j&1],'; from A:',[f'{k}:{x}' for j,(k,x,y) in enumerate(free) if not m>>j&1])
ref=groups('transcription_collated.txt')[1:]; assert ref==coll,'collated file differs from the rules'
e=ind(coll); print('indicators: early %s / %s, late %s / %s; stream %d digits, payload %d, fill %d'%(e+(len(stream(coll)),N,len(stream(coll))-N)))
t_base=dec(coll,BASE); t=dec(coll,KEY)
print('score with the CypherSolver table alone: %.3f; with 27/30/75 and the proposed 62/93: %.3f'%(score(t_base),score(t)))
assert t==open(os.path.join(H,'reading_literal.txt'),encoding='utf8').read().strip()
# words
W=[r for r in csv.DictReader(open(os.path.join(H,'words.tsv'),encoding='utf8'),delimiter='\t')]
assert ''.join(w['literal'] for w in W)==t.replace('.','')
n=sum(1 for w in W if w['status']!='-'); Lw=sum(w['status']=='L' for w in W); Dw=sum(w['status']=='D' for w in W)
prop=sum(1 for w in W if w['status']=='L' and 'proposed' in w['note'])
print('words: %d; literal %d (%.1f%%); one-pair repairs %d; literal without the two proposed pairs %d (%.1f%%)'%(n,Lw,100*Lw/n,Dw,Lw-prop,100*(Lw-prop)/n))
# controls
rng=random.Random(291)
mx=max(score(dec(coll,KEY,rng.sample(O,len(O)))) for _ in range(999)); print('999 random orders: best %.3f'%mx)
def shuf(b): return b[:10]+rng.sample(b[10:-3],len(b)-13)+b[-3:]
mx=max(score(dec(shuf(coll),KEY)) for _ in range(999)); print('999 shuffled bodies (order fixed): best %.3f'%mx)
mx=max(best(shuf(coll))[0] for _ in range(99)); print('99 shuffled bodies with the %d disagreement points free: best %.3f'%(len(free),mx))
