import re,math,collections,unicodedata,json,os,pickle,random,sys
A26='abcdefghijklmnopqrstuvwxyz';A25=A26.replace('w','')
def fold(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isascii())
if not os.path.exists('ns.pkl'):
    import coded as C
    q=collections.Counter();voc=C.voc
    for k,r in enumerate(C.R.values()):
        if k%3:continue
        s=re.sub('[^a-z]','',fold(r['text'][5000:100000]))
        for i in range(len(s)-3):q[s[i:i+4]]+=1
    pickle.dump((dict(q),dict(voc)),open('ns.pkl','wb'))
Q,V=json.load(__import__('gzip').open('ns.json.gz','rt')) if os.path.exists('ns.json.gz') else pickle.load(open('ns.pkl','rb'));N=sum(Q.values());VN=sum(V.values())
LQ={k:math.log(v/N) for k,v in Q.items()};F=math.log(.02/N)
def qs(s):
    s=re.sub('[^a-z]','',s);return sum(LQ.get(s[i:i+4],F) for i in range(len(s)-3))/max(1,len(s)-3)
LV={w:math.log(c/VN) for w,c in V.items() if c>=3 and (len(w)>1 or w in 'ayltdjsnm')}
def seg(s):
    s=re.sub('[^a-z]','',s);b=[(0,-1)]
    for i in range(1,len(s)+1):
        best=(-1e9,0)
        for j in range(max(0,i-18),i):
            w=s[j:i];x=b[j][0]+(LV.get(w,-12-3.2*len(w)));
            if x>best[0]:best=(x,j)
        b.append(best)
    o=[];i=len(s)
    while i>0:j=b[i][1];o.append(s[j:i]);i=j
    return ' '.join(o[::-1])
def sub(t,A,f):
    o=''
    for ch in t:
        c=fold(ch)[:1] if fold(ch) else ch
        if c in A and c.isalpha():
            r=A[f(A.index(c))%len(A)];o+=r.upper() if ch.isupper() else r
        else:o+=ch
    return o
def variants(t):
    for nm,A in(('26',A26),('25',A25)):
        n=len(A)
        for k in range(n):
            yield f'back{n-k if k else 0}/{nm}',sub(t,A,lambda i:i+k)
            yield f'atb{k}/{nm}',sub(t,A,lambda i:k-i)
def rev(t):return re.sub(r"[^\W\d_]+",lambda m:m[0][::-1],t)
def best(t,n=3,p=True):
    r=[]
    for a,b in(('',t),('rev+',rev(t)),('allrev+',t[::-1])):
        for k,x in variants(b):r.append((qs(fold(x)),a+k,x))
    r.sort(reverse=True)
    if p:
        for s,k,x in r[:n]:print(round(s,2),k,x,'||',seg(fold(x)))
    return r
def hill(t,it=20,seed=0):
    s=re.sub('[^a-z]','',fold(t));rnd=random.Random(seed);bestg=(-99,)
    for r in range(it):
        k=list(A26);rnd.shuffle(k);
        m=dict(zip(A26,k));c=qs(''.join(m[x] for x in s));
        T=1.0
        for n in range(6000):
            a,b=rnd.sample(A26,2);m[a],m[b]=m[b],m[a];d=qs(''.join(m[x] for x in s))
            if d>c or rnd.random()<math.exp((d-c)/(.25*(1-n/6000)+.002)):c=d
            else:m[a],m[b]=m[b],m[a]
        if c>bestg[0]:bestg=(c,dict(m),''.join(m[x] for x in s))
    return bestg
