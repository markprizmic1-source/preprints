"""Shuffle control. Scores each Hungarian reading with a four-letter model and compares it with 2,000 keys in which
the vowel values are dealt out again among the vowel numbers and the consonant values among the consonant numbers.
model.npz: log probabilities of four-letter sequences, 34 letters, counted by the author from the printed text of
Gergely, Teleki Mihály levelezése VII-VIII (Budapest 1916, 1926). Run: python3 control.py (needs numpy)"""
import re,csv,random,glob,numpy as np
M=np.load('model.npz');L=M['L'].astype(np.float32);ix={u:i for i,u in enumerate(M['units'])}
key=lambda n:dict(list(csv.reader(open(f'key_{n}.tsv',encoding='utf8'),delimiter='\t'))[1:])
def runs(f,K):
    out=[[]]
    for l in open(f,encoding='utf8'):
        if l[0]=='#' or not l.strip():continue
        for t in re.findall(r'\[[^\]]*\]|\S+',l.split(' ',1)[1]):
            q=re.sub(r'^[up]/','',t).rstrip('?')
            if t=='|':continue
            if q in K:out[-1].append(q)
            else:out.append([])
    return [r for r in out if len(r)>3]
def score(rs,K):
    v=[L[ix[K[r[i]]],ix[K[r[i+1]]],ix[K[r[i+2]]],ix[K[r[i+3]]]] for r in rs for i in range(len(r)-3)]
    return float(np.mean(v)),len(v)
random.seed(1)
for f,n in [('no221_R4821.txt','V'),('no236_R4822.txt','F'),('no258_R4824.txt','V'),('no273_R4826.txt','V')]:
    if not glob.glob(f):continue
    K=key(n);rs=runs(f,K);s,c=score(rs,K);use=sorted({t for r in rs for t in r});W='aeiouöü'
    A=[t for t in use if K[t] in W];B=[t for t in use if K[t] not in W];b=[]
    for _ in range(2000):
        a=[K[t] for t in A];d=[K[t] for t in B];random.shuffle(a);random.shuffle(d);b.append(score(rs,dict(zip(A+B,a+d)))[0])
    print(f"{f}: reading {s:.2f}; best of 2,000 shuffled keys {max(b):.2f}, mean {np.mean(b):.2f}; {c} four-letter sequences")
