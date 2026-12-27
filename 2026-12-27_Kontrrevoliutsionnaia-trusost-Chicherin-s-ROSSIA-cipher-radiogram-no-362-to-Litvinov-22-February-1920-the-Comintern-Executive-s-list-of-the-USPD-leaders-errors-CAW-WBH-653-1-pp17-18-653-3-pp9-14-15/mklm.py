"""Build lm.bin: interpolated letter 4-gram model (27 symbols) from CypherSolver's stomoniakov1921 Russian
Wikipedia corpus, transliterated as in the 1920 telegrams, plus the rossia1920 decryptions (weight 15).
Usage: python3 mklm.py /path/to/cyphersolver"""
import re,glob,gzip,random,array,sys,os
CS=sys.argv[1] if len(sys.argv)>1 else 'cs'
import numpy as np
txt=gzip.open(os.path.join(CS,'targets/stomoniakov1921/ru_wiki_corpus.txt.gz'),'rt',encoding='utf-8').read().lower()
M=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя',['a','b','v','g','d','e','e','j','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','ch','sh','sc','','y','q','e','iu','ia']))
rng=random.Random(1); o=[]
for ch in txt:
    if ch in M:o.append(M[ch])
    elif ch==',' and rng.random()<.2:o.append('zpt')
    elif ch=='.' and rng.random()<.3:o.append(rng.choice(['tochka','tchk','x']))
tr=''.join(o); print(len(tr),tr[:200])
dec=''.join(re.sub('[^a-z\n]','',open(f).read()).replace('\n','') for f in sorted(glob.glob(os.path.join(CS,'targets/rossia1920/*/decryption.txt')))); print(len(dec))
def cnt(s,k):
    a=np.frombuffer(s.encode(),dtype=np.uint8).astype(np.int64)-97; i=np.zeros(len(a)-k+1,dtype=np.int64)
    for j in range(k): i=i*26+a[j:len(a)-k+1+j]
    return np.bincount(i,minlength=26**k).astype(float)
P=None
for k in range(1,5):
    c=cnt(tr,k)+15*cnt(dec,k)
    ctx=c.reshape(-1,26).sum(1,keepdims=True)
    lam=5.0*(1 if k<4 else 1)
    low=np.full((1,26),1/26) if P is None else np.tile(P.reshape(-1,26),(26,1)) if k>2 else np.tile(P.reshape(1,26),(26,1))
    c=c.reshape(-1,26); types=(c>0).sum(1,keepdims=True)
    P=(c+ (types+1)*low)/(ctx+types+1)
    P=P.reshape(-1)
Q=np.log(P).reshape(26,26,26,26).astype(np.float32)
full=np.full((27,)*4,0,np.float32); full[:26,:26,:26,:26]=Q
m=float(np.log(1/26)); 
for ax in range(4):
    sl=[slice(None)]*4; sl[ax]=26; full[tuple(sl)]=m
full.tofile('lm.bin'); print(full.shape)
