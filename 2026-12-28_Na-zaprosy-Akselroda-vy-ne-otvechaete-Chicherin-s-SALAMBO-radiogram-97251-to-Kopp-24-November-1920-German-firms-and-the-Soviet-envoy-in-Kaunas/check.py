"""Recount every number in the 9211 paper.
Needs: stream.txt (251-letter ciphertext as used, '?' = lost letter), words.tsv, col.py.
Optional: corpus2.txt (made by build_corpus.py) for the language-model test (see README); skipped if absent."""
import sys,os as _o; sys.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
import csv, os, random, statistics as st
from col import dec
O=[12,14,5,1,6,8,10,17,0,2,4,7,3,11,9,13,15,16]   # key-97 order, width 18
s=open('stream.txt').read().strip()
assert len(s)==251, len(s)
assert sorted(O)==list(range(18))
d=dec(s,O,'A')
print('letters', len(s), 'lost (?)', s.count('?'), '; width', len(O))
rows=list(csv.DictReader(open('words.tsv',encoding='utf-8'),delimiter='\t'))
assert ''.join(r['received'] for r in rows)==d, 'words.tsv does not rebuild the decryption'
print('words.tsv rebuilds the 251-letter decryption exactly')
W=[r for r in rows if r['class']!='S']
n={c:sum(r['class']==c for r in W) for c in 'ECU'}
tot=len(W)
print(f"words {tot}: exact {n['E']}, corrected {n['C']}, unread {n['U']}")
print(f"exact {100*n['E']/tot:.1f}%  identified {100*(n['E']+n['C'])/tot:.1f}%")
def pos(cand,at):
    L=len(cand); here=sum(a==b for a,b in zip(d[at:at+L],cand))
    other=[sum(a==b for a,b in zip(d[i:i+L],cand)) for i in range(len(d)-L+1) if abs(i-at)>2]
    return here,L,max(other)
for cand,anchor in [('vyneotvechaete','vyueotoechoate'),('xsoobscaetchto','xsrobsraxtokto'),('moesoobscen','moes?obscac'),('qilejave','gilejove')]:
    h,L,o=pos(cand,d.index(anchor)); print(f'positional {cand}: {h}/{L} in place, best elsewhere {o}')
if os.path.exists('corpus2.txt'):
    os.environ['CORP']='corpus2.txt'
    from lm import score
    t=score(d); r=random.Random(5); v=[]
    for k in range(200):
        Q=r.sample(range(18),18); v.append(score(dec(s,Q,'A')))
    print(f'quadgram per letter: key {t:.3f}; 200 shuffled orders mean {st.mean(v):.3f} sd {st.stdev(v):.3f} max {max(v):.3f}; z {(t-st.mean(v))/st.stdev(v):.1f}')
