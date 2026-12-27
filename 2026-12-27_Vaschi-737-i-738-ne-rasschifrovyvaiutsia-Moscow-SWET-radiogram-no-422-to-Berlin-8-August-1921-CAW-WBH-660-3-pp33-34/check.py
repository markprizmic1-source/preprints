#!/usr/bin/env python3
"""Recount every number in the paper on SWET radiogram no. 422 (CypherSolver cat. 9042).
usage: python3 -I check.py /path/to/cyphersolver   (a clone of github.com/dbourdeau/cyphersolver)
Uses only CypherSolver's frozen files: swet1921/decimal.txt and pool.tsv (Order 082),
swet1921_latin/key.tsv (+ extended_key.tsv for cells 35=c and 98=y), swet1921_latin/de-trim.u32.gz,
and the Russian readings in swet1921/texts/*/ru.txt (transliterated, for the Russian part of the model)."""
import csv,glob,gzip,hashlib,random,re,sys
from pathlib import Path
import numpy as np
CS=Path(sys.argv[1]);T=CS/'targets';H=Path(__file__).resolve().parent
def tsv(p,k,v): return {r[k]:r[v] for r in csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
LA=tsv(T/'swet1921_latin/key.tsv','pair','value'); LX=tsv(T/'swet1921_latin/extended_key.tsv','pair','value')
DIG={x:str(i) for i,row in enumerate(open(T/'swet1921/decimal.txt')) for x in row.split()}
POOL={r['code']:list(map(int,r['order'].split())) for r in csv.DictReader(open(T/'swet1921/pool.tsv'),delimiter='\t')}
O=POOL['082']; assert len(O)==19
# ---- transcription and framing
g=[x for l in open(H/'transcription_CAW_660-3_pp33-34.txt',encoding='utf-8') if not l.startswith('#') for x in l.split()]
opener,raw=g[0],g[1:]
body=[x for x in raw if x!='00025']
print('opener',opener,'(odd: German/French table) | body groups',len(body),'| counters removed',len(raw)-len(body))
lab=lambda s:DIG[s[:2]]+DIG[s[2:4]]+s[4]
e=''.join(x[2] for x in body[:10]); l=''.join(body[-3:-1])
a,c,b,ee=lab(e[:5]),lab(e[5:]),lab(l[5:]),lab(l[:5])
print('indicators: early a=%s c=%s; late e=%s b=%s'%(a,c,ee,b)); assert (a,c,ee,b)==('082','226','082','226')
def stream(bd): return ''.join(x[:2]+x[3:] if i<10 else x for i,x in enumerate(bd) if i not in(len(bd)-3,len(bd)-2))
x=stream(body); print('stream',len(x),'digits = 226 +',len(x)-226,'fill'); assert x[226:]=='0000'; x=x[:226]
def invert(s,o):
    n=len(s);r=[None]*n;p=[i for k in o for i in range(k,n,len(o))]
    for q,ch in zip(p,s): r[q]=ch
    return ''.join(r)
K={**LA,**LX}
def dec(t,k): return [(t[i:i+2],k.get(t[i:i+2],'?')) for i in range(0,len(t),2)]
P=dec(invert(x,O),K)
ext=''.join(v if v!='?' else f'[{p}]' for p,v in P)
print('decoded (extended cells):',' '.join(v if v!='?' else f'[{p}]' for p,v in P))
# ---- words
div=open(H/'division.txt',encoding='utf-8').read().split()
assert ''.join(w.split('~')[0] for w in div)==ext,'division does not match decode'
words=[w for w in div if w!='.']; lit=[w for w in words if '~' not in w]
flags=[]
for p,v in P:
    vv=v if v!='?' else f'[{p}]'; flags+=[p in LX and LA.get(p,'?')=='?']*len(vv)
pos=0;frozen=0
for w in div:
    s=w.split('~')[0];span=flags[pos:pos+len(s)];pos+=len(s)
    if w!='.' and '~' not in w and not any(span): frozen+=1
print(f'words {len(words)}: literal {len(lit)} ({100*len(lit)/len(words):.1f}%); frozen table only {frozen} ({100*frozen/len(words):.1f}%); one-figure repairs {len(words)-len(lit)}')
assert (len(words),len(lit),frozen)==(25,21,19)
# ---- the five repairs: (body group, figure position, as written, needed)
REP=[(24,3,'7','8'),(15,1,'9','6'),(15,2,'2','9'),(27,5,'2','3')]
bd=body[:]
for gi,fp,w,n in REP:
    assert bd[gi-1][fp-1]==w; bd[gi-1]=bd[gi-1][:fp-1]+n+bd[gi-1][fp:]
fixed=''.join(v if v!='?' else f'[{p}]' for p,v in dec(invert(stream(bd)[:226],O),K))
print('with the four one-figure repairs:',fixed)
# ---- scoring model: German (swet1921_latin de-trim) + Russian readings transliterated, 4-grams over Latin letters
raw4=np.frombuffer(gzip.decompress((T/'swet1921_latin/de-trim.u32.gz').read_bytes()),'<u4').astype(float)
de=[];s0=0
for n in range(1,5): de.append(raw4[s0:s0+26**n]); s0+=26**n
tr=dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя','a b v g d e j z i i k l m n o p r s t u f h c ch sch sch _ y _ e iu ia'.split()))
ru=' '.join(open(f,encoding='utf-8').read().lower().replace('ё','е') for f in sorted(glob.glob(str(T/'swet1921/texts/*/ru.txt'))))
ru=''.join(tr.get(ch,'').replace('_','') for ch in ru)
xr=np.frombuffer(ru.encode(),np.uint8).astype(int)-97; rc=[]
for n in range(1,5):
    v=np.zeros(len(xr)-n+1,int)
    for j in range(n): v=v*26+xr[j:len(xr)-n+1+j]
    rc.append(np.bincount(v,minlength=26**n).astype(float))
cs=[de[n]+rc[n]*(de[3].sum()/rc[3].sum()) for n in range(4)]
Pm=[None,(cs[0]+2)/(cs[0].sum()+52)]
for n,w in ((2,50),(3,25),(4,12)): Pm.append((cs[n-1]+w*np.tile(Pm[-1],26))/np.repeat(cs[n-1].reshape(-1,26).sum(1)+w,26))
Lg=[None]+[np.log(p) for p in Pm[1:]]
def score(t):
    letters=[K.get(t[i:i+2],'?') for i in range(0,len(t)-1,2)]
    tot=0.0;cnt=0;h=''
    for v in letters:
        if v in('?','.'): h='';continue
        for ch in v:
            h2=h[-3:];ix=0
            for q in h2+ch: ix=ix*26+ord(q)-97
            tot+=Lg[len(h2)+1][ix]-Lg[1][ord(ch)-97];cnt+=1;h=h2+ch
    return tot/max(cnt,1)
real=score(invert(x,O)); print(f'score of the reading (Order 082): {real:.3f}')
rng=random.Random(9042); sh=[]
for _ in range(999):
    m=body[10:-3]; rng.shuffle(m); sh.append(score(invert(stream(body[:10]+m+body[-3:])[:226],O)))
print(f'999 shuffled bodies under Order 082: best {max(sh):.3f}; at or above the reading: {sum(v>=real for v in sh)}')
rng=random.Random(422); ro=[]
for _ in range(999):
    o=list(range(19)); rng.shuffle(o); ro.append(score(invert(x,o)))
print(f'999 random 19-column orders: best {max(ro):.3f}; at or above: {sum(v>=real for v in ro)}')
bank=sorted(((score(invert(x,o)),k) for k,o in POOL.items()),reverse=True)
print('rank of 082 among the',len(POOL),'pool orders:',[k for s,k in bank].index('082')+1,'| next best',bank[1][1],round(bank[1][0],3))
