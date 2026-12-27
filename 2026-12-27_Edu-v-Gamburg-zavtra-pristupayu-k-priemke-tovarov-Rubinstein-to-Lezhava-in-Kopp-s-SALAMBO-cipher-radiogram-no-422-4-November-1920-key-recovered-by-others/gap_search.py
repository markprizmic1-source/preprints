import numpy as np,itertools,sys
l4=np.fromfile('l4.bin',np.float32).reshape(-1)
c=[ord(x)-97 if x.isalpha() else -1 for x in open("transcription.txt").read() if x.isalpha() or x=='?']
o=[13,15,4,11,0,25,1,17,22,24,28,18,20,26,2,16,19,7,12,27,3,6,10,23,21,5,9,8,14];W=29
def plain(ins,N):
  t=[];
  for i in range(len(c)+1):
    t+=[-1]*ins.count(i)
    if i<len(c):t.append(c[i])
  r,e=divmod(N,W);p=0;pt=[-1]*N
  for j in o:
    h=r+(j<e)
    for i in range(h):pt[i*W+j]=t[p];p+=1
  return pt
def sc(pt):
  s=0;run=0;idx=0
  for a in pt:
    if a<0:run=0;idx=0;continue
    idx=(idx*26+a)%456976;run+=1
    if run>=4:s+=l4[idx]
  return s
for N in(250,251):
  k=N-len(c)-5;best=[]
  for comb in itertools.combinations_with_replacement(range(0,len(c)+1),k):
    ins=[80]*5+list(comb);best.append((sc(plain(ins,N)),comb))
  best.sort(reverse=True)
  print(N,[(round(float(s),1),cb) for s,cb in best[:6]])
  pt=plain([80]*5+list(best[0][1]),N);print(''.join('.' if a<0 else chr(a+97) for a in pt))
