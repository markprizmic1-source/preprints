"""Rebuild the letter model l4.bin used by check.py.
python3 -I lm.py /path/to/cyphersolver   (a clone of github.com/dbourdeau/cyphersolver)
Model: 4-gram log-ratio, trained on CypherSolver's published 1919-21 Soviet letter-cipher decryptions
(weight 3) and its frozen Russian Wikipedia sample targets/stomoniakov1921/ru_wiki_corpus.txt.gz (weight 1),
both transliterated to the Latin alphabet of the radiograms."""
import glob,re,os,sys,gzip,numpy as np
R=os.path.join(sys.argv[1],'targets');H=os.path.dirname(os.path.abspath(__file__))
T=[];seen=set()
for d in sorted(os.listdir(R)):
  if re.search(r'^(kopp1920|salambo|chicherin19|karakhan1920|moscow1920|violet|raion|stomon|lejava|lezhava|voikov|rossia|bronski|eiduk|krassin1921|grzhebin|novoselov|litvinov1920)',d):
    for f in sorted(glob.glob(f'{R}/{d}/**/decryption*.txt',recursive=True)+glob.glob(f'{R}/{d}/**/literal-latin.txt',recursive=True)):
      t='\n'.join(l for l in open(f,errors='ignore').read().split('\n') if not l.startswith('#'))
      t=re.sub(r'[^a-z]','',t.lower())
      if len(t)>80 and t[:60] not in seen: seen.add(t[:60]);T.append(t)
own=''.join(t+'x' for t in T)
m=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя',['a','b','v','g','d','e','e','j','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','ch','sh','sch','q','y','q','e','iu','ia']))
wl=''.join(m.get(c,'') for c in gzip.open(f'{R}/stomoniakov1921/ru_wiki_corpus.txt.gz','rt').read().lower())
def cnt(t,n):
  a=np.frombuffer(t.encode(),dtype=np.uint8).astype(int)-97;idx=0
  for i in range(n): idx=idx*26+a[i:len(a)-n+1+i]
  return np.bincount(idx,minlength=26**n).astype(float)
C={n:3*cnt(own,n)+cnt(wl,n) for n in(1,2,3,4)}
p=C[1]/C[1].sum();u=np.log(p)
for n in(2,3,4):
  c=C[n].reshape(-1,26);s=c.sum(1,keepdims=True);low=np.tile(p.reshape(-1,26),(26,1)) if n>2 else np.tile(p,(26,1))
  p=((c+8*low)/(s+8)).reshape(-1)
(np.log(p).reshape(-1,26)-u).astype(np.float32).tofile(os.path.join(H,'l4.bin'))
print('texts',len(T),'letters',len(own),'+ wiki',len(wl))
