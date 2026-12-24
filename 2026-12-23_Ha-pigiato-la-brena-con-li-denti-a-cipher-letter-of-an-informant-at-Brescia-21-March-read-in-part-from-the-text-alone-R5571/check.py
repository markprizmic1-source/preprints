#!/usr/bin/env python3
"""Recount for R5571: aligns reading.txt with transcription.txt under key.json (each sign has one or more allowed values)."""
import json,re,sys
K=json.load(open('key.json')); NULLS={'=3','.'}
def toks(l):
    s=' '.join(l.split()[1:]); s=(' '+s+' ').replace(' 2 9 ',' CON ').replace(' 2 - ',' PER ').strip(); return s.split()
T={l.split()[0]:toks(l) for l in open('transcription.txt') if l.strip() and not l.startswith('#')}
R={l.split()[0]:l.split(None,1)[1].strip() for l in open('reading.txt') if l.strip() and not l.startswith('#')}
tot=nul=read=unread=slip=noval=0; ok=True
for ln,ts in T.items():
    # reading -> list of units: (text, state) state 0 read,1 unread, 2 slip(one sign), 3 no-value sign
    r=R[ln]; units=[]; i=0; st=0
    while i<len(r):
        ch=r[i]
        if ch==' ': i+=1; continue
        if ch=='<':
            j=r.index('>',i); body=r[i+1:j]
            if body=='': units.append(('',3))
            else: units.append((body,1))
            i=j+1; continue
        if ch=='[':
            j=r.index(']',i); units.append((r[i+1:j],2)); i=j+1; continue
        j=i
        while j<len(r) and r[j] not in ' <[': j+=1
        units.append((r[i:j],0)); i=j
    # flatten to chars with state; slips and no-value consume exactly one sign
    # DP over tokens
    from functools import lru_cache
    seq=[]  # list of ('c',char,state) or ('S',state)
    for t,s in units:
        if s==2: seq.append(('S',2))
        elif s==3: seq.append(('S',3))
        else: seq+= [('c',c,s) for c in t]
    sys.setrecursionlimit(10000)
    @lru_cache(None)
    def go(ti,si):
        # returns tuple(counts) or None : (read,unread,slip,noval,nul)
        if ti==len(ts): return (0,0,0,0,0) if si==len(seq) else None
        t=ts[ti]
        if t in NULLS:
            r_=go(ti+1,si); 
            return None if r_ is None else (r_[0],r_[1],r_[2],r_[3],r_[4]+1)
        if si<len(seq) and seq[si][0]=='S':
            r_=go(ti+1,si+1)
            if r_ is not None:
                if seq[si][1]==2: return (r_[0]+1,r_[1],r_[2]+1,r_[3],r_[4])
                return (r_[0],r_[1]+1,r_[2],r_[3]+1,r_[4])
            return None
        for v in K.get(t,['']):
            if v=='': continue   # a sign may stand without a value only where the reading has <>
            n=len(v)
            if si+n<=len(seq) and all(seq[si+k][0]=='c' and seq[si+k][1]==v[k] for k in range(n)):
                r_=go(ti+1,si+n)
                if r_ is not None:
                    if seq[si][2]==0: return (r_[0]+1,r_[1],r_[2],r_[3],r_[4])
                    return (r_[0],r_[1]+1,r_[2],r_[3],r_[4])
        return None
    res=go(0,0)
    if res is None: ok=False; print('MISMATCH',ln); continue
    read+=res[0]; unread+=res[1]; slip+=res[2]; noval+=res[3]; nul+=res[4]; tot+=len(ts)
L=tot-nul
print('every line aligns with the transcription under the key:',ok)
print(f"signs {tot}, nulls {nul}, value-bearing {L}, in read words {read} ({100*read/L:.1f}%), of these slips {slip} (strict {100*(read-slip)/L:.1f}%), unread {unread}, of these without a value {noval}")
