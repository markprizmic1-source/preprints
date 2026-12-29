#!/usr/bin/env python3
"""check.py: recount for SALAMBO radiograms nos. 483 and 700 (CypherSolver cat. 6905, 6638).
Usage: python3 check.py [path/to/cyphersolver]  (path only for the language-model control)"""
import json,re,sys,os,gzip,math,random
D=os.path.dirname(os.path.abspath(__file__))
def decrypt(ct,w,bf):
    L=len(ct);R=-(-L//w);f=L-(R-1)*w
    h=[R if c<f else R-1 for c in range(w)]
    cfb=[None]*w
    for c,b in enumerate(bf): cfb[b]=c
    cols={};p=0
    for b in range(w):
        c=cfb[b]; cols[c]=ct[p:p+h[c]]; p+=h[c]
    return ''.join(cols[c][r] for r in range(R) for c in range(w) if r<h[c])
sc=None
if len(sys.argv)>1:
    m={'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'j','з':'z','и':'i','й':'i','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'h','ц':'c','ч':'ch','ш':'sh','щ':'sc','ъ':'q','ы':'y','ь':'q','э':'e','ю':'w','я':'ia'}
    t=gzip.open(os.path.join(sys.argv[1],'targets/stomoniakov1921/ru_wiki_corpus.txt.gz'),'rt').read().lower()
    t=re.sub('[^a-z]','',''.join(m.get(c,'') for c in t))
    from collections import Counter
    C=Counter(t[i:i+4] for i in range(len(t)-3)); N=sum(C.values())
    def sc(s):
        v=[math.log10(C.get(s[i:i+4],0.1)/N) for i in range(len(s)-3) if '?' not in s[i:i+4]]
        return sum(v)/len(v)
for no in (483,700):
    K=json.load(open(os.path.join(D,f'key_{no}.json')))
    raw=open(os.path.join(D,f'ct_{no}.txt')).read()
    ct=re.sub('[^a-z?]','',''.join(l for l in raw.splitlines(True) if not l.startswith('#')).lower())
    c=list(ct)
    for i,a in K['swaps']: c[i]=a
    ct=''.join(c)
    full=ct
    for off,n in K['gaps']: full=full[:off]+'?'*n+full[off:]
    w=K['width']; bf=K['block_for_plain_col']; p=decrypt(full,w,bf)
    ns={}; exec(open(os.path.join(D,f'alignment_{no}.py')).read(),ns); S=[(a,'?'*len(a) if b=='*' else b) for a,b in ns['S']]
    assert ''.join(a for a,b in S)==p,'alignment mismatch'
    words=[];cur=[]
    for a,b in S:
        assert len(a)==len(b.replace(' ',''))
        i=0
        for ch in b+' ':
            if ch==' ':
                if cur: words.append(cur); cur=[]
            else: cur.append((a[i],ch)); i+=1
    W=[x for x in words if not all(y=='#' for _,y in x)]
    rec=sum(all(a==b for a,b in x) for x in W); un=[x for x in W if any(b=='?' for _,b in x)]
    ident=len(W)-len(un); ul=sum(len(x) for x in un)
    print(f'== no. {no}: {len(full)} cells, {len(K["swaps"])} letter changes to the transcription')
    print('reading:',' '.join(''.join(b for _,b in x) for x in words).replace('#','x'))
    print(f'identified words {ident} (as received {rec}, repaired {ident-rec}); unread stretches {len(un)} holding {ul} letters ({100*ul/len(full):.1f}% of cells)')
    print(f'share if each unread stretch counted as one word: {100*ident/len(W):.1f}%; if unread letters counted at 6 per word: {100*ident/(ident+ul/6):.1f}%')
    if sc:
        real=sc(p); random.seed(1); null=[]
        for _ in range(1000):
            b=list(range(w)); random.shuffle(b); null.append(sc(decrypt(full,w,b)))
        mu=sum(null)/len(null); sd=(sum((x-mu)**2 for x in null)/len(null))**.5
        print(f'control: key {real:.4f}, 1000 random orders mean {mu:.4f} sd {sd:.4f} max {max(null):.4f}, z = {(real-mu)/sd:.1f}')
