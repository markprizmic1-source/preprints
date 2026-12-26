"""Recounts every figure in the paper from words.tsv. Python 3, no packages."""
import csv, os, random
here=os.path.dirname(os.path.abspath(__file__))
D=[r for r in csv.DictReader(open(os.path.join(here,'words.tsv'),encoding='utf-8'),delimiter='\t')]
FIN=str.maketrans('ךםןףץ','כמנפצ'); ALEF='אבגדהוזחטיכלמנסעפצקרשת'
norm=lambda s:s.translate(FIN)
strip=lambda c,k=4:''.join(x for i,x in enumerate(c,1) if i%k)
def fit(items,k=4):
    m={};bad=tot=0
    for r in items:
        s,p=strip(r['cipher'],k),norm(r['reading'])
        if len(s)!=len(p): bad+=max(len(s),len(p));tot+=max(len(s),len(p));continue
        for a,b in zip(s,p):
            tot+=1; bad+=m.setdefault(a,b)!=b
    return m,bad,tot
def test(items,K):
    hit=wrong=unk=full=0
    for r in items:
        s,p=strip(r['cipher']),norm(r['reading']);ok=True
        for a,b in zip(s,p):
            if a not in K: unk+=1;ok=False
            elif K[a]==b: hit+=1
            else: wrong+=1;ok=False
        full+=ok
    return hit,wrong,unk,full
crib=[r for r in D if r['set']=='crib'];te=[r for r in D if r['set']=='test'];ty=[r for r in te if r['hand']=='typed']
K,b,t=fit(crib);print(f'crib words {len(crib)}, letters {t}, conflicts {b}; key letters {len(K)}, one-to-one {len(set(K.values()))==len(K)}')
print('letters missing from the crib key:',' '.join(x for x in ALEF if x not in K))
h,w,u,f=test(te,K);print(f'test words {len(te)}: letters {h+w+u}, right {h}, wrong {w}, not in crib key {u}, whole words {f}')
h,w,u,f=test(ty,K);print(f'of these typed {len(ty)}: letters {h+w+u}, right {h}, wrong {w}, not in crib key {u}, whole words {f}')
A,b,t=fit(D);inv={v:k for k,v in A.items()};print(f'all words {len(D)}: letters {t}, conflicts {b}, key letters {len(A)}, one-to-one {len(set(A.values()))==len(A)}')
print('plain  '+' '.join(ALEF));print('cipher '+' '.join(inv[x] for x in ALEF))
print('mismatched letters if the dummy is every k-th letter:',{('none' if k==99 else k):fit(D,k)[1] for k in (2,3,4,5,6,99)})
T=[r for r in D if r['page']=='27'];raw=sum(len(r['cipher']) for r in T);real=sum(len(strip(r['cipher'])) for r in T)
print(f'slip of p. 27: words {len(T)}, cipher letters {raw}, dummies {raw-real}, real letters {real}, read {sum(len(norm(r["reading"])) for r in T)}')
random.seed(1);best=0;al=list(K)
for _ in range(100000):
    v=list(K.values());random.shuffle(v);best=max(best,test(te,dict(zip(al,v)))[3])
print('best of 100,000 shuffled crib keys, whole test words:',best)
