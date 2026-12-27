"""Recounts every number given for catalogue 11449 (CEHM CCCLXXX.1.73) against CCCLXXX.1.74."""
import random
from collections import defaultdict
G73=[[18,33,35,10,60,30],[27,37,36,35,63,38,67],[39,29,27,31,69,61],[48,37,65,35,52]]
C74=[45,12,33,77,17,11,20,10,16,13,32,15,30,14,24,50,31,34,11,45,10,13,33,29]
P=['parque','notrajo','sinese','porel']
# Clave uno circular from OTHER telegrams only (canseco1914 for 1.48 and 1.71; glosses on 1.56 and 1.72); 77 and 45 from 1.74 itself
K1={10:'o',11:'e',12:'a',13:'r',14:'s',15:'j',16:'t',17:'u',20:'n',24:'i',29:'l',50:'n'}
text=''.join(P); flat=[c for g in G73 for c in g]
assert [len(g) for g in G73]==[len(p) for p in P]==[6,7,6,5] and len(C74)==len(flat)==24
print('1.74 letters agreeing with key values known from other telegrams:',sum(K1.get(c)==t for c,t in zip(C74,text)),'of',sum(c in K1 for c in C74))
def stats(flat,text):
    v=defaultdict(list)
    for c,t in zip(flat,text): v[c].append(t)
    rep=sum(len(x)*(len(x)-1)//2 for x in v.values()); repok=sum(x[i]==x[j] for x in v.values() for i in range(len(x)) for j in range(i))
    maj={c:max(sorted(set(x)),key=x.count) for c,x in v.items()}
    prs=[(c,c+30) for c in maj if c+30 in maj]; ok=sum(maj[a]==maj[b] for a,b in prs)
    return rep,repok,len(prs),ok,prs,maj
rep,repok,n,ok,prs,maj=stats(flat,text)
print('repeated-code pairs same letter:',repok,'of',rep); print('codes 30 apart:',n,'pairs, same letter:',ok,[(a,b,maj[a],maj[b]) for a,b in prs])
random.seed(1914); N=200000; hit=0; hr=0
for _ in range(N):
    t=list(text); random.shuffle(t); a=stats(flat,t); hit+= a[3]>=ok and a[1]>=repok; hr+=a[3]>=ok
print(f'shuffled plaintext, {N} trials: >= {ok} agreeing 30-apart pairs: {hr}; and repeats as good too: {hit}')
# strict grid: cell = (tens mod 3, units)
cell=defaultdict(list)
for c,t in zip(flat,text): cell[(c//10%3,c%10)].append((c,t))
strict=0
for k,x in sorted(cell.items()):
    L=[t for _,t in x]; m=max(set(L),key=L.count); print(k,x); strict+=L.count(m)
print('groups agreeing with the grid majority:',strict,'of 24')
