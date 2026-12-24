# Recounts the R4933 word list: S sure, P probable, D doubtful
from collections import Counter
k={}
for p in "am bi cp du eg fv hl kx nq oy rz st".split(): k[p[0]]=p[1]; k[p[1]]=p[0]
R=[l.rstrip('\n').split('\t') for l in open('words.tsv') if l.strip()]
w=Counter(r[2] for r in R); n=len(R); c=Counter()
for r in R: c[r[2]]+=len(r[0])
print('words',n,dict(w),'read (S+P)',w['S']+w['P'],f"{100*(w['S']+w['P'])/n:.1f}%",'sure',f"{100*w['S']/n:.1f}%")
print('letters',sum(c.values()),dict(c))
for r in R:
    if r[2]!='S': print(r[0],''.join(k.get(x,x) for x in r[0]),r[1],r[2])
