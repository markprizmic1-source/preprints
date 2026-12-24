# Ciphertext-only attack on R3472: no use of the key. Each of the 25 signs gets a value; 28 letters plus ch, sch, eu.
import random,math,collections,sys
from array import array
A=' abcdefghijklmnopqrstuvwxyzäöüSCE'; ix={c:i for i,c in enumerate(A)}; N=len(A)
t=[ix[c] for c in open('corpus_tok.txt',encoding='utf8').read() if c in ix]
c4=collections.Counter(zip(t,t[1:],t[2:],t[3:])); c3=collections.Counter(zip(t,t[1:],t[2:])); c2=collections.Counter(zip(t,t[1:])); c1=collections.Counter(t); T0=len(t)
LP={}
def lp(a,b,c,d):
    k=(a,b,c,d); v=LP.get(k)
    if v is None: 
        p=(c1.get(d,0)+.5)/(T0+.5*N)              # interpolated model: an unseen context falls back to shorter ones
        p=(c2.get((c,d),0)+20*p)/(c1.get(c,0)+20)
        p=(c3.get((b,c,d),0)+10*p)/(c2.get((b,c),0)+10)
        p=(c4.get(k,0)+5*p)/(c3.get((a,b,c),0)+5)
        v=LP[k]=math.log(p)
    return v
toks=[]; prev=False
for l in open('R3472_transcription.txt',encoding='utf8'):
    if l[0]=='#': continue
    s=l.rstrip('\n').split('\t')[1]
    run=s.endswith('='); 
    for x in s.replace('=','').split():
        if x=='/': toks.append(' ')
        elif x in ',.!': pass
        else: toks.append(x.strip('{}'))
    if not run: toks.append(' ')
txt=[]
for x in toks:
    if x==' ' and (not txt or txt[-1]==' '): continue
    txt.append(x)
signs=sorted(set(txt)-{' '}); si={s:i for i,s in enumerate(signs)}
seq=[-1 if x==' ' else si[x] for x in txt]; seq=[-1]*3+seq
pos=collections.defaultdict(set)
for i,s in enumerate(seq):
    if s>=0:
        for j in range(i,min(i+4,len(seq))): pos[s].add(j)
def val(k,i): return 0 if seq[i]<0 else k[seq[i]]
def sc(k,idx): return sum(lp(val(k,i-3),val(k,i-2),val(k,i-1),val(k,i)) for i in idx if i>=3)
def run(seed,it=60000):
    r=random.Random(seed); L=list(range(1,N)); r.shuffle(L); k=L[:len(signs)]; free=L[len(signs):]; cur=sc(k,range(3,len(seq))); best=(cur,k[:])
    for n in range(it):
        T=6*(1-n/it)+.15; a=r.randrange(len(signs)); m=r.randrange(len(signs)+len(free))
        if m==a: continue
        idx=pos[a]|(pos[m] if m<len(signs) else set()); o=sc(k,idx)
        if m<len(signs): k[a],k[m]=k[m],k[a]
        else: k[a],free[m-len(signs)]=free[m-len(signs)],k[a]
        d=sc(k,idx)-o
        if d>=0 or r.random()<math.exp(d/T): cur+=d
        elif m<len(signs): k[a],k[m]=k[m],k[a]
        else: k[a],free[m-len(signs)]=free[m-len(signs)],k[a]
        if cur>best[0]+1e-6: best=(cur,k[:])
    return best
K={}
for l in open('key_R3472.tsv',encoding='utf8').read().split('\n')[1:]:
    if l: s,v,_=l.split('\t'); K[s]=v.split('/')[0]
M={'sch':'S','ch':'C','eu':'E'}
cnt=collections.Counter(x for x in txt if x!=' ')
res=[]
for sd in range(1,int(sys.argv[1])+1):
    b,k=run(sd); ok=[s for s in signs if A[k[si[s]]]==M.get(K[s],K[s])]
    print('restart',sd,'score %.1f'%b,'signs right',len(ok),'of',len(signs),'| occurrences right',sum(cnt[s] for s in ok),'of',sum(cnt.values()),flush=True); res.append((b,k,ok))
b,k,ok=max(res); 
print('BEST wrong:',[(s,A[k[si[s]]],K[s],cnt[s]) for s in signs if s not in ok])
print(''.join(A[val(k,i)] for i in range(3,len(seq))).replace('S','sch').replace('C','ch').replace('E','eu'))
