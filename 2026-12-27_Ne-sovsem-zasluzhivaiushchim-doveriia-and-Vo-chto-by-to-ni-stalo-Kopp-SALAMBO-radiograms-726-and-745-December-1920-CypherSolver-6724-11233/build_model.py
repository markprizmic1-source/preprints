import gzip,glob,re,numpy as np,sys
M=dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюяё',['a','b','v','g','d','e','j','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','ch','sh','sh','','y','q','e','iu','ia','e']))
t=gzip.open('targets/stomoniakov1921/ru_wiki_corpus.txt.gz','rt',encoding='utf8').read().lower()
t=re.sub('[^a-z]','',''.join(M.get(c,c if c.isascii() else '') for c in t))
A=26
def cnt(ts):
    C=np.zeros(A**4)
    for s in ts:
        a=np.frombuffer(s.encode(),dtype=np.uint8).astype(int)-97
        if len(a)<4: continue
        i=((a[:-3]*26+a[1:-2])*26+a[2:-1])*26+a[3:]
        np.add.at(C,i,1)
    return C
ex=sys.argv[2:]
own=[]
for f in glob.glob('targets/*/decryption*.txt'):
    if not re.search(r'19(19|20|21)',f) or any(e in f for e in ex): continue
    s=open(f,encoding='utf8').read().lower()
    if not s.isascii() or re.search(r'\d{4}',s): continue
    s=re.sub(r'[^a-z?]','',s); 
    v=re.sub('[^a-z]','',s)
    if len(v)<100: continue
    q=v.count('q')/len(v); 
    if q<0.005: continue
    own+=s.split('?')
print(len(t),sum(map(len,own)))
C=cnt([t])*min(1,3e6/len(t))+15*cnt(own)
def sm(C):
    C4=C.reshape(26,26,26,26);C3=C4.sum(3);C2=C3.sum(2);C1=C2.sum(1)
    p1=(C1+1)/(C1.sum()+26)
    p2=(C2+20*p1[None])/(C2.sum(1,keepdims=True)+20)
    p3=(C3+10*p2[None])/(C3.sum(2,keepdims=True)+10)
    p4=(C4+5*p3[None])/(C4.sum(3,keepdims=True)+5)
    return np.log(p4)-np.log(p1)[None,None,None,:],np.log(p2)-np.log(p1)[None],np.log(p3)-np.log(p1)[None,None]
L4,L2,L3=sm(C)
L4.clip(-6).astype('f4').tofile(sys.argv[1])
