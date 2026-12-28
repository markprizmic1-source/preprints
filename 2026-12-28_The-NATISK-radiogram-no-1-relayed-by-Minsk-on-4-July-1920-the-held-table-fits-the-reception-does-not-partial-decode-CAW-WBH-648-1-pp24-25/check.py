"""check.py for CypherSolver catalogue 7079 (CAW-WBH I.301.8.648/1, pp. 24-25): NATISK radiogram no. 1, Minsk relay 652, 4 July 1920.
Recounts every number in paper.md from transcription.txt and natisk_table.json (the NATISK table of CypherSolver targets/natisk1920).
python3 check.py"""
import json,re
KEY=json.load(open('natisk_table.json'))['table']
runs=[];cur=''
for ln in open('transcription.txt',encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    tag,*toks=ln.split()
    if tag=='H': continue
    for t in toks:
        if t in ('STOP','OMITTED','GAP') or re.fullmatch(r'0{5}|10000|90000',t):
            if cur: runs.append(cur); cur=''
        else: cur+=t
if cur: runs.append(cur)
def val(p,s):
    return KEY.get(f'{(int(p)+s)%100:02d}') if p.isdigit() else None
def cover(r,s):
    best=(0,0)
    for ph in (0,1):
        ps=[r[i:i+2] for i in range(ph,len(r)-1,2)]
        h=sum(1 for p in ps if val(p,s)); t=sum(1 for p in ps if p.isdigit())
        if h>best[0]: best=(h,t)
    return best
print('runs',len(runs),'digits per run',[len(r) for r in runs],'digits',sum(len(r) for r in runs))
res=sorted(((sum(cover(r,s)[0] for r in runs),sum(cover(r,s)[1] for r in runs),s) for s in range(100)),reverse=True)
print('shift scan (pairs with a table value, pairs, shift): best',res[0],'next',res[1])
for i,r in enumerate(runs):
    rr=sorted(((cover(r,s)[0],s) for s in range(100)),reverse=True)
    print(f' run {i+1}: {len(r)//2} pairs, best shift {rr[0][1]} ({rr[0][0]}), next {rr[1]}')
# phase-tolerant decode at shift 0: pair boundary may move by one digit (lost or extra digit), cost 4
def path(r,SW=4.0):
    n=len(r); best=[-1e9]*(n+1); back=[None]*(n+1); best[0]=0
    for i in range(n+1):
        if best[i]<-1e8: continue
        if i+2<=n:
            v=val(r[i:i+2],0); s=best[i]+(2 if v else 0)
            if s>best[i+2]: best[i+2]=s; back[i+2]=(i,'p')
        if i+1<=n and best[i]-SW>best[i+1]: best[i+1]=best[i]-SW; back[i+1]=(i,'s')
    i=n; out=[]
    while i>0:
        j,k=back[i]; out.append(('[%s]'%r[j]) if k=='s' else (val(r[j:i],0) or '·')); i=j
    return ''.join(out[::-1])
dec=[path(r) for r in runs]
for i,d in enumerate(dec): print(f' decode run {i+1}: {d}')
letters=sum(len(r)//2 for r in runs)
words=[l.rstrip('\n').split('\t') for l in open('words.tsv',encoding='utf-8')][1:]
plain=[]
for i,r in enumerate(runs):
    for ph in (0,1):
        t=''.join(val(r[j:j+2],0) or '·' for j in range(ph,len(r)-1,2)); plain.append(t)
        print(f' plain run {i+1} phase {ph}: {t}')
ex=[w for w in words if w[3]=='exact']
for w in ex:
    hits=[k for k,t in enumerate(plain) if w[2] in t and k//2==int(w[0])-1]
    assert hits, w
    print(f' exact word {w[2]!r} found in run {w[0]} phase {hits[0]%2} as received')
est=round(letters/6.0)
print(f'letter pairs {letters}; estimated cipher words {est} (pairs / 6, mean word length assumed); exact words {len(ex)} ({100*len(ex)/est:.0f}%); holes listed {len(words)-len(ex)}')
