"""Conservative control: for each of 30 shuffled orders, re-fit the 6 movable lost letters by hill-climbing,
exactly as for the key, and compare. Run after build_corpus.py.  python3 -I gap_control.py"""
import sys,os as _o; sys.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
import os,random,statistics as st
os.environ.setdefault('CORP','corpus2.txt')
from col import dec
from lm import score
O=[12,14,5,1,6,8,10,17,0,2,4,7,3,11,9,13,15,16]
s=open('stream.txt').read().strip()
fixed=[i for i,c in enumerate(s) if c=='?']
raw=s.replace('?','')            # letters only; 8 lost letters to place (2 seen on the form + 6 fitted)
def build(G):
    t=raw
    for p in sorted(G,reverse=True): t=t[:p]+'?'+t[p:]
    return t
def fit(Q,seed):
    r=random.Random(seed); best=-99
    for st_ in range(2):
        G=sorted(r.randrange(len(raw)+1) for _ in range(8)); cur=score(dec(build(G),Q,'A'))
        for it in range(1500):
            H=G[:]; H[r.randrange(8)]=r.randrange(len(raw)+1); v=score(dec(build(H),Q,'A'))
            if v>=cur: G,cur=H,v
        best=max(best,cur)
    return best
key=score(dec(s,O,'A'))
r=random.Random(5); v=[fit(r.sample(range(18),18),k) for k in range(30)]
print(f'key with its lost letters: {key:.3f}; 30 shuffled orders, lost letters re-fitted: mean {st.mean(v):.3f} sd {st.stdev(v):.3f} max {max(v):.3f}; z {(key-st.mean(v))/st.stdev(v):.1f}')
