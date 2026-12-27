#!/usr/bin/env python3
"""check.py - recounts every number in the paper for CypherSolver catalogue 9204.
   python3 check.py                      -> decryption, word classes, shares
   python3 check.py /path/to/cyphersolver -> also the 1000-shuffle control with a Russian 4-gram model
                                             built only from CypherSolver's targets/stomoniakov1921/ru_wiki_corpus.txt.gz
"""
import json,sys,random,gzip
from collections import Counter
cfg=json.load(open('reading.json'))
def groups():
    G=[]
    for li,l in enumerate(open('transcription.txt').read().split('\n')):
        for gi,g in enumerate(l.split()):
            for ci,c in enumerate(g): G.append(c)
    return G
def build(O,L,ev):
    G=groups();wire=[];r=0;ev=sorted(ev);i=0
    while len(wire)<L:
        while i<len(ev) and ev[i][0]<=r:
            p,d=ev[i];i+=1
            if d>0: wire+=['?']*d
            else: r+=-d
        if len(wire)>=L: break
        wire.append(G[r] if r<len(G) else '?');r+=1
    wire=wire[:L];W=len(O);q,rem=divmod(L,W);P=[None]*L;o=0
    for c in O:
        for row in range(q+(c<rem)): P[row*W+c]=wire[o];o+=1
    return P
L=cfg['L'];O=cfg['order'];ev=[tuple(e) for e in cfg['events']];W=len(O)
P=build(O,L,ev);dec=''.join(P)
print(f"received letters: {sum(c.isalpha() for c in ''.join(open('transcription.txt').read().split()))}; cells {L}; width {W}; lost cells placed: {sum(d for p,d in ev)}")
open('decryption.txt','w').write('\n'.join(dec[i:i+W] for i in range(0,L,W))+'\n')
AMB={frozenset(p) for p in ['kh','ce','ov','nu','ao','rv','ij','qg']}
txt=cfg['text'];prop=txt.replace(' ','').lower();assert len(prop)==L
i=0;C=Counter();rows=[]
for t in txt.split():
    seg=dec[i:i+len(t)];i+=len(t)
    if set(t)=={'#'}: k='unread';n=max(1,round(len(t)/6))
    elif t=='X': k='separator';n=0
    else:
        n=1;ch=[(a,b) for a,b in zip(t.lower(),seg) if a!=b]
        if not ch: k='exact'
        elif all(b=='?' for a,b in ch): k='restored'
        elif all(b=='?' or frozenset((a,b)) in AMB for a,b in ch): k='glyph'
        else: k='repaired'
    C[k]+=n;rows.append((t,seg,k,n))
open('words.tsv','w').write('word\tkey_output\tclass\twords\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows))
N=sum(v for k,v in C.items() if k!='separator')
print('words (x separators not counted):',N,dict(C))
print('exact %.1f%% | exact+glyph %.1f%% | +restored %.1f%% | read in some form %.1f%%'%tuple(100*x/N for x in (C['exact'],C['exact']+C['glyph'],C['exact']+C['glyph']+C['restored'],N-C['unread'])))
if len(sys.argv)>1:
    import numpy as np
    TR=dict(zip('абвгдеёжзийклмнопрстуфхцъыьэ',['a','b','v','g','d','e','e','j','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','','y','q','e']));TR.update({'ч':'ch','ш':'sh','щ':'sc','ю':'iu','я':'ia'})
    rng=random.Random(1);t=gzip.open(sys.argv[1]+'/targets/stomoniakov1921/ru_wiki_corpus.txt.gz','rt').read().lower();o=[]
    for ch in t:
        if ch in TR:o.append(TR[ch])
        elif ch in '.,' and rng.random()<.35:o.append('stop' if ch=='.' else 'x')
    w=''.join(o);a=np.frombuffer(w.encode(),dtype=np.uint8).astype(int)-97
    c4=np.zeros((26,)*4);np.add.at(c4,(a[:-3],a[1:-2],a[2:-1],a[3:]),1)
    p1=c4.sum((0,1,2))+1;p1/=p1.sum();p4=c4+.02*c4.sum()*np.einsum('i,j,k,l->ijkl',p1,p1,p1,p1);p4/=p4.sum()
    for j in range(4):
        sh=[1]*4;sh[j]=26;p4=.9*p4+.1*p4.sum(j,keepdims=True)*p1.reshape(sh)
    p3=p4.sum(0);p2=p3.sum(0);q=p2.sum(0);l1=np.log(q);T=np.zeros((27,)*4)
    T[:26,:26,:26,:26]=np.log(p4/p4.sum(3,keepdims=True))-l1;T[26,:26,:26,:26]=np.log(p3/p3.sum(2,keepdims=True))-l1;T[:,26,:26,:26]=np.log(p2/p2.sum(1,keepdims=True))-l1
    def sc(P):
        x=np.array([26,26,26]+[26 if c=='?' else ord(c)-97 for c in P]);return T[x[:-3],x[1:-2],x[2:-1],x[3:]].mean()
    s0=sc(P);r=random.Random(1);S=[]
    for k in range(1000):
        o2=O[:];r.shuffle(o2);S.append(sc(build(o2,L,ev)))
    S=np.array(S);print(f'control (wiki-only model): key order {s0:.3f}; 1000 shuffled orders {S.mean():.3f} +/- {S.std():.3f}, best {S.max():.3f}; z = {(s0-S.mean())/S.std():.1f}; {(S>=s0).sum()} of 1000 reach it')
