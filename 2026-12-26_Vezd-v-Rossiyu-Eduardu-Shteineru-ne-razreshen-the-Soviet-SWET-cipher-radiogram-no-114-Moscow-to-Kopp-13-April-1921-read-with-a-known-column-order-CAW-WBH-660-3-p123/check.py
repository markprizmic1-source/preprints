"""Recount 9197 (no. 114). python3 -I check.py <cyphersolver clone>"""
import csv,json,math,random,re,sys
from collections import Counter
from pathlib import Path
R=Path(sys.argv[1]); sw=R/'targets/swet1921'; here=Path(__file__).parent
KEY={r['pair']:r['text'] for r in csv.DictReader(open(sw/'key.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
DIG={x:str(i) for i,row in enumerate(open(sw/'decimal.txt').read().splitlines()) for x in row.split()}
k=json.load(open(here/'key.json'))
g=' '.join(l for l in open(here/'transcription.txt') if not l.startswith('#')).split(); body=g[1:]
early=''.join(s[2] for s in body[:10]); late=''.join(body[-3:-1]); lab=lambda s:DIG[s[:2]]+DIG[s[2:4]]+s[4]
print('groups',len(g),'indicator labels a c e b =',lab(early[:5]),lab(early[5:]),lab(late[:5]),lab(late[5:]))
q=''.join(f if i>=10 else f[:2]+f[3:] for i,f in enumerate(body) if i not in(len(body)-3,len(body)-2))
def inv(q,o,f):
    q=q[:len(q)-f]; n=len(q); w=len(o); row=[None]*n; it=iter(q)
    for c in o:
        for i in range(c,n,w): row[i]=next(it)
    return [row[i]+row[i+1] for i in range(0,n-1,2)]
print('payload digits',len(q),'-> with fill',k['fill'],len(q)-k['fill'])
cor=re.sub('[^а-я]+','',' '.join(p.read_text(encoding='utf-8') for p in sw.glob('texts/*/ru.txt')).lower().replace('ё','е'))
c3=Counter(cor[i:i+3] for i in range(len(cor)-2));c2=Counter(cor[i:i+2] for i in range(len(cor)-1));c1=Counter(cor);N=len(cor)
def lp(a,b,c):
    p1=(c1[c]+1)/(N+32);p2=(c2[b+c]+8*p1)/(c1[b]+8);return math.log((c3[a+b+c]+5*p2)/(c2[a+b]+5)/p1)
def score(pr):
    s=re.sub('[^а-я]','',''.join(KEY.get(p) or '?' for p in pr).lower()); return sum(lp(*s[i:i+3]) for i in range(len(s)-2))/(len(s)-2)
pr=inv(q,k['order'],k['fill']); text=''.join(KEY.get(p) or '?' for p in pr); s0=score(pr)
print('decode:',text); print('score %.3f'%s0)
rng=random.Random(20261226); o=list(k['order']); ctl=[]
for _ in range(999): rng.shuffle(o); ctl.append(score(inv(q,o,k['fill'])))
print('shuffled orders: %d/999 >= observed; max %.3f mean %.3f'%(sum(c>=s0 for c in ctl),max(ctl),sum(ctl)/999))
W=list(csv.DictReader(open(here/'words.tsv',encoding='utf-8'),delimiter='\t'))
ex=sum(w['status']=='exact' for w in W); print('words exact %d / %d = %.1f%%'%(ex,len(W),100*ex/len(W)))
