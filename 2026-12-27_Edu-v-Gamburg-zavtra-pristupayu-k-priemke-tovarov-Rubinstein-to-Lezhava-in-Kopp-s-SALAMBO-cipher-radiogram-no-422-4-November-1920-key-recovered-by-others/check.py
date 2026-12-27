"""Check: decrypt radiogram 422 from transcription + key, recount words, rerun controls.
python3 -I check.py   (needs l4.bin: python3 -I lm.py <cyphersolver clone>)"""
import re,random,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
l4=np.fromfile('l4.bin',np.float32).reshape(-1)
def letters(f):
  t=open(f).read();t=re.sub(r'^#.*$','',t,flags=re.M);return [x for x in t if x.isalpha() or x=='?']
def dec(c,o,N,ins=()):
  T=[]
  for i in range(len(c)+1):
    T+=['.']*list(ins).count(i)
    if i<len(c):T.append(c[i])
  W=len(o);r,e=divmod(N,W);p=0;pt=['.']*N
  for j in o:
    for i in range(r+(j<e)):pt[i*W+j]=T[p];p+=1
  return ''.join(pt)
def sc(s):
  t=0;run=0;idx=0
  for a in s:
    if not 'a'<=a<='z':run=0;idx=0;continue
    idx=(idx*26+ord(a)-97)%456976;run+=1
    if run>=4:t+=l4[idx]
  return t/len(s)
def ctrl(c,o,N,ins,n=1000,seed=7):
  rng=random.Random(seed);real=sc(dec(c,o,N,ins));xs=[]
  for _ in range(n):
    p=o[:];rng.shuffle(p);xs.append(sc(dec(c,p,N,ins)))
  return real,np.mean(xs),np.std(xs),max(xs),(real-np.mean(xs))/np.std(xs)
o937=[12,1,11,13,16,2,22,3,21,5,6,7,9,14,17,18,0,10,4,20,8,15,19]
o422=[13,15,4,11,0,25,1,17,22,24,28,18,20,26,2,16,19,7,12,27,3,6,10,23,21,5,9,8,14]
I422=[80]*5+[128,192,199]
c422=letters('transcription.txt')
assert len(c422)==243
for name,c,o,N,I in(('422',c422,o422,251,I422),):
  raw=dec(c,o,N,I);seg=open(f'seg{name}.txt').read()
  toks=seg.split();s=''.join(t.lstrip('?') for t in toks);assert len(s)==len(raw)
  p=0;E=C=U=0
  for t in toks:
    w=t.lstrip('?');r=raw[p:p+len(w)];p+=len(w)
    if w in('x','stop','stp'):continue
    if t[0]=='?':U+=1
    elif w==r:E+=1
    else:C+=1
  n=E+C+U;ch=sum(a!=b for a,b in zip(s,raw))
  R=ctrl(c,o,N,I)
  print(f'{name}: words {n}, exact {E} ({E/n:.1%}), identified {E+C} ({(E+C)/n:.1%}), not read {U}; cells {N}, changed/filled {ch}')
  print(f'   key score {R[0]:.3f}; 1000 shuffled orders mean {R[1]:.3f} sd {R[2]:.3f} max {R[3]:.3f}; z = {R[4]:.1f}')
