#!/usr/bin/env python3
"""check.py: recount for SALAMBO radiogram no. 513 (CypherSolver cat. 6900).
Usage: python3 check.py [path/to/cyphersolver]   (the path is needed only for the language-model control)
"""
import json,re,sys,os,gzip,math,random
CT=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'transcription_cyphersolver.txt')).read()
ct=re.sub('[^a-z?]','',''.join(l for l in CT.splitlines(True) if not l.startswith('#')).lower())
K=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'key.json')))
w=K['width']; bf=[0]*w
for b,c in enumerate(K['send_to_plain']): bf[c]=b
def decrypt(ct,bf):
    L=len(ct);R=-(-L//w);f=L-(R-1)*w
    h=[R if c<f else R-1 for c in range(w)]
    cfb=[None]*w
    for c,b in enumerate(bf): cfb[b]=c
    cols={};p=0
    for b in range(w):
        c=cfb[b]; cols[c]=ct[p:p+h[c]]; p+=h[c]
    return ''.join(cols[c][r] for r in range(R) for c in range(w) if r<h[c])
p=decrypt(ct,bf)
print('received cells',len(ct),'(declared',K['length'],')')
S=[('peedstaviteli','predstaviteli'),('ckntralgnooo','centralqnogo'),('homitesa','komiteta'),('pokigrafickeskek','poligraficheskogo'[:16]),
('proizvoa?tvx','proizvodstva'),('nellce','*'),('x','#'),('i','i'),('x','#'),('m?haikvv','mihailov'),('x','#'),
('takje','takje'),('komandirovan','komandirovan'),('m?isnda','*'),('x','#'),('harin','harin'),('x','#'),
('uostoovawtnon?mellennoi','nastaivawt na nemedlennoi'),('zokupkc','zakupke'),('monotipno?','monotipnoi'),('bumegi','bumagi'),('v','v'),
('koliehestve','kolichestve'),('dostato?hnom','dostatochnom'),('etia','dlia'),('mesiacrnoi','mesiachnoi'),('ili','ili'),('dvuh?eoiakknoi','dvuhmesiachnoi'),
('potrebnosti','potrebnosti'),('siop','stop'),('s?mma','summa'),('gokaza','zakaza'),('ot','ot'),('sta','sta'),('ao','do'),('dvuhsot','dvuhsot'),
('pi?tiaesiati','piatidesiati'),('tjsiaek','tysiach'[:7]),('maroa','marok'),('stop','stop'),('?ena','cena'),('p','#'),('erferieovamnoi','offerirovannoi'),('bnmogi','bumagi'),('d?oasatgtrenark?zakiko','dvadcatq tri marki za kilo'),('teleg?afiruite','telegrafiruite'),('yokay?tql?','pokupatq li'),('x','#'),('kopp','kopp'),('x','#')]
S=[(a,'?'*len(a) if b=='*' else b) for a,b in S]
assert ''.join(a for a,b in S)==p, 'alignment does not match key output'
words=[];cur=[]
for a,b in S:
    assert len(a)==len(b.replace(' ',''))
    i=0
    for ch in b+' ':
        if ch==' ':
            if cur: words.append(cur); cur=[]
        else: cur.append((a[i],ch)); i+=1
W=[x for x in words if not all(y=='#' for _,y in x)]
rec=sum(all(a==b for a,b in x) for x in W); un=sum(any(b=='?' for _,b in x) for x in W)
print('reading:',' '.join(''.join(b for _,b in x) for x in words).replace('#','x'))
print(f'words {len(W)}: as received {rec} ({100*rec/len(W):.1f}%), corrected {len(W)-rec-un}, unread {un}; identified {len(W)-un} ({100*(len(W)-un)/len(W):.1f}%)')
letters=[(a,b) for x in W for a,b in x if b!='?']
print(f'letters in identified words: {len(letters)}, given unchanged by the key {sum(a==b for a,b in letters)} ({100*sum(a==b for a,b in letters)/len(letters):.1f}%)')
if len(sys.argv)>1:
    m={'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'j','з':'z','и':'i','й':'i','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'h','ц':'c','ч':'ch','ш':'sh','щ':'sc','ъ':'q','ы':'y','ь':'q','э':'e','ю':'w','я':'ia'}
    t=gzip.open(os.path.join(sys.argv[1],'targets/stomoniakov1921/ru_wiki_corpus.txt.gz'),'rt').read().lower()
    t=re.sub('[^a-z]','',''.join(m.get(c,'') for c in t))
    from collections import Counter
    C=Counter(t[i:i+4] for i in range(len(t)-3)); N=sum(C.values())
    def sc(s):
        v=[math.log10(C.get(s[i:i+4],0.1)/N) for i in range(len(s)-3) if '?' not in s[i:i+4]]
        return sum(v)/len(v)
    real=sc(p); random.seed(1); null=[]
    for _ in range(1000):
        b=list(range(w)); random.shuffle(b); null.append(sc(decrypt(ct,b)))
    mu=sum(null)/len(null); sd=(sum((x-mu)**2 for x in null)/len(null))**.5
    print(f'control (Russian Wikipedia 4-grams, CypherSolver stomoniakov1921 sample): key {real:.4f}, 1000 random orders mean {mu:.4f} sd {sd:.4f} max {max(null):.4f}, z = {(real-mu)/sd:.1f}')
