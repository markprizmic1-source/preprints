"""SWET radiogram no. 520 (17 June 1921): decrypt, compare with the reading, count words, shuffled-order control.
Needs key.tsv (CypherSolver targets/swet1921/key.tsv) and transcription.txt beside it."""
import csv, random, math
KEY={r['pair']:r['text'] for r in csv.DictReader(open('key.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
ORDER=[6,0,10,15,18,17,19,5,9,2,7,12,16,4,14,20,3,8,13,1,11]   # order 065 (CypherSolver pool.tsv)
g=[x for l in open('transcription.txt',encoding='utf-8') if l.strip() and l[0]!='#' for x in l.split()]
body=g[1:]; assert len(body)==72
seq=[c for i,f in enumerate(body) if i not in (69,70) for d,c in enumerate(f,1) if i>=10 or d!=3]
assert len(seq)==340; seq=seq[:336]
def pairs(order):
    row=[None]*336
    for p,c in zip([i for o in order for i in range(o,336,21)],seq): row[p]=c
    return [row[i]+row[i+1] for i in range(0,336,2)]
P=pairs(ORDER)
# word | pairs meant (as sent = same pair) | class E exact, R restored, U unread
W=[l.rstrip('\n').split('\t') for l in open('words.tsv',encoding='utf-8')][1:]
k=0; n={'E':0,'R':0,'U':0}; adj=slips=0
def near(a,b): return sum(abs(int(x)-int(y)) for x,y in zip(a,b))==1
for word,meant,cls in W:
    m=meant.split(); s=P[k:k+len(m)]; k+=len(m)
    if cls=='E': assert s==m,(word,s,m)
    if cls=='R':
        assert s!=m,(word,s)
        for a,b in zip(s,m):
            if a!=b and '?' not in a: slips+=1; adj+=near(a,b)
    if cls!='-': n[cls]+=1
assert k==168
t=sum(n.values())
print('sent :',''.join(KEY.get(p,'·') for p in P))
print('words',t,n,'exact %.1f%%  read %.1f%%'%(100*n['E']/t,100*(n['E']+n['R'])/t))
print('wrong pairs in restored words:',slips,'of which one step away in the 10x10 table:',adj)
# control: share of adjacent-pair texts, scored with letter pairs of the reading's own language model
txt=open('ru_sample.txt',encoding='utf-8').read(); B={}; U={}
for a,b in zip(txt,txt[1:]): B[a+b]=B.get(a+b,0)+1; U[a]=U.get(a,0)+1
def score(o):
    s=''.join(KEY.get(p,'') for p in pairs(o)); s=''.join(c for c in s if c.isalpha())
    return sum(math.log((B.get(a+b,0)+.5)/(U.get(a,0)+16)) for a,b in zip(s,s[1:]))/len(s)
random.seed(1); c=[score(random.sample(ORDER,21)) for _ in range(2000)]; r=score(ORDER)
mu=sum(c)/len(c); sd=(sum((x-mu)**2 for x in c)/len(c))**.5
print('score %.3f; 2000 shuffled orders: mean %.3f, best %.3f, z=%.1f'%(r,mu,max(c),(r-mu)/sd))
