"""Recount every number in the paper.  python3 -I check.py /path/to/cyphersolver
Needs a clone of github.com/dbourdeau/cyphersolver (its published decryptions of the 1920 SALAMBO/ROSSIA traffic
train the letter model; no key or order is taken from it).  Python 3 standard library only."""
import sys,os,re,glob,json,math,random,statistics as st
from collections import Counter
H=os.path.dirname(os.path.abspath(__file__))
CS=(sys.argv[1] if len(sys.argv)>1 else '../cyphersolver').rstrip('/')+'/targets/'
def corpus():
    o=[]
    for d in sorted(glob.glob(CS+'*')):
        n=os.path.basename(d)
        if re.match(r'(salambo|kopp1920|chicherin1920|karakhan1920|moscow1920|lezhava1920)',n) and os.path.exists(d+'/decryption.txt'):
            o.append(re.sub('[^a-z?]','',open(d+'/decryption.txt',errors='ignore').read().lower()))
    for f in sorted(glob.glob(CS+'rossia1920/*/decryption.txt')): o.append(re.sub('[^a-z?]','',open(f).read().lower()))
    return o
class M:
    def __init__(s,T):
        s.u=Counter();s.b=Counter();s.t=Counter();s.q=Counter()
        for x in T:
            for i in range(len(x)):
                for n,c in((1,s.u),(2,s.b),(3,s.t),(4,s.q)):
                    g=x[i:i+n]
                    if len(g)==n and '?' not in g: c[g]+=1
        s.N=sum(s.u.values());s.c={}
    def lp(s,g):
        if g in s.c:return s.c[g]
        p=(s.u[g[-1]]+1)/(s.N+26);pu=p
        for n,c,cc,k in((2,s.b,s.u,8),(3,s.t,s.b,6),(4,s.q,s.t,5)):
            if len(g)>=n: p=(c[g[-n:]]+k*p)/(cc[g[-n:-1]]+k)
        s.c[g]=r=math.log(p/pu);return r
    def score(s,t):
        S=n=0
        for i in range(1,len(t)):
            a=t[max(0,i-3):i+1]
            if a[-1]=='?':continue
            a=a[a.rfind('?')+1:]
            if len(a)<2:continue
            S+=s.lp(a);n+=1
        return S/max(n,1)
def dec(ct,o):
    W=len(o);N=len(ct);q,r=divmod(N,W);b=['?']*N;p=0
    for c in o:
        for i in range(q+(c<r)): b[i*W+c]=ct[p];p+=1
    return ''.join(b)
def load(f): return re.sub('[^a-z?]','',''.join(l for l in open(os.path.join(H,f)) if not l.startswith('#')))
k=json.load(open(os.path.join(H,'key.json')));o=k['send_order_plain_columns'];tape=k['tape']
raw=load('transcription.txt')
assert tape.replace('?','')==raw.replace('?',''), 'tape letters differ from the transcription'
print(f"received letters {len(raw.replace('?',''))}; tape {len(tape)} cells = indicator length {k['cells']}; unknown cells {tape.count('?')}; width {len(o)}")
m=M(corpus());p=dec(tape,o)
assert p==''.join(l.strip() for l in open(os.path.join(H,'decryption.txt')) if not l.startswith('#')),'decryption.txt differs'
s=m.score(p);R=random.Random(20261227);v=[m.score(dec(tape,R.sample(o,len(o)))) for _ in range(1000)]
print(f'letter-model score {s:.4f}; 1000 shuffled column orders: mean {st.mean(v):.4f}, sd {st.pstdev(v):.4f}, best {max(v):.4f}; z = {(s-st.mean(v))/st.pstdev(v):.1f}; shuffles at or above: {sum(x>=s for x in v)}')
sh=list(tape.replace('?',''));random.Random(7).shuffle(sh)
print('letter-shuffled control (same order, letters of the tape shuffled): score %.4f'%m.score(dec(''.join(sh)+'?'*tape.count('?'),o)))
words=open(os.path.join(H,'reading.txt')).read().split();R2=''.join(words)
assert len(R2)==len(p)
assert all(a==b for a,b in zip(R2,p) if a.islower()),'a lower-case letter of the reading is not what the key gives'
rows=[];E=C=U=0
for w in words:
    if w.lower()=='x': continue
    stt='U' if '.' in w else ('C' if any(c.isupper() for c in w) else 'E')
    wt=max(1,round(len(w)/6.5)) if stt=='U' else 1
    rows+= [stt]*wt
n=len(rows);E=rows.count('E');C=rows.count('C');U=rows.count('U')
print(f'words {n}: {E} whole from the key ({E/n:.1%}); {C} with corrected or filled letters; identified {E+C} ({(E+C)/n:.1%}); {U} not read')
same=sum(1 for a in R2 if a.islower());up=sum(a.isupper() for a in R2);dot=R2.count('.')
print(f'cells: {same} as the key gives them, {up} corrected or filled, {dot} not read (of {len(R2)})')
