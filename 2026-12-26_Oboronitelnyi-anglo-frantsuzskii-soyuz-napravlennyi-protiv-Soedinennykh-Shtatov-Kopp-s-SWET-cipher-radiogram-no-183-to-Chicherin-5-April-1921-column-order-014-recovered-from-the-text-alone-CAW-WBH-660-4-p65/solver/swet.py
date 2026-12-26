import glob,json,math,os,random,re,sys
from collections import Counter
T='/home/claude/w/cs/targets'
KEY={}
for ln in open(T+'/swet1921/key.tsv',encoding='utf8'):
    p=ln.rstrip('\n').split('\t')
    if p[0]!='pair' and len(p)>1: KEY[p[0]]=p[1]
DIGIT={x:str(i) for i,row in enumerate(open(T+'/swet1921/decimal.txt')) for x in row.split()}
BANK={}
def add(l,o,s):
    if o and sorted(o)==list(range(len(o))): BANK.setdefault(tuple(o),[]).append((l,s))
for ln in list(open(T+'/swet1921/pool.tsv'))[1:]:
    c,s,w,o=ln.rstrip('\n').split('\t'); add(c,list(map(int,o.split())),'pool')
for n,w in json.load(open(T+'/swet1921/wires.json')).items(): add(w.get('code','?'),w.get('order'),'wire '+n)
def walk(x,d,lab='?'):
    if isinstance(x,dict):
        lab=str(x.get('order_label',x.get('code',x.get('label',lab))))
        for v in x.values():
            if isinstance(v,list) and len(v)>=10 and all(isinstance(i,int) for i in v): add(lab,v,d)
            else: walk(v,d,lab)
    elif isinstance(x,list):
        for v in x: walk(v,d,lab)
for f in glob.glob(T+'/*1921*/**/key*.json',recursive=True)+glob.glob(T+'/*1921*/**/profile.json',recursive=True)*0:
    try: walk(json.load(open(f)),os.path.basename(os.path.dirname(f)))
    except Exception as e: pass
ABC='абвгдежзийклмнопрстуфхцчшщъыьэюя'
tri,bi=Counter(),Counter()
for f in glob.glob(T+'/swet1921/texts/*/ru.txt'):
    s='  '+re.sub(f'[^{ABC}]','',open(f,encoding='utf8').read().lower().translate(str.maketrans('ёй','еи')))
    for i in range(2,len(s)): tri[s[i-2:i+1]]+=1; bi[s[i-2:i]]+=1
def score(t):
    s=n=0;ctx='  '
    for ch in t:
        if ch=='_': ctx='  ';continue
        if ch=='?': ctx='  ';s-=1.5;n+=1;continue
        if ch not in ABC: continue
        s+=math.log((tri[ctx+ch]+.3)/(bi[ctx]+.3*32))+math.log(32);n+=1;ctx=(ctx+ch)[-2:]
    return s/max(n,1)
def load(p): g=open(p).read().split(); return g[0],g[1:]
def lab(s): return DIGIT.get(s[:2],'?')+DIGIT.get(s[2:4],'?')+s[4]
def ind(b):
    e=''.join(x[2] for x in b[:10]);l=''.join(b[-3:-1]); return dict(a=lab(e[:5]),c=lab(e[5:]),e=lab(l[:5]),b=lab(l[5:]))
def stream(b,tail=True):
    return ''.join((x[:2]+x[3:]) if i<10 else x for i,x in enumerate(b) if not(tail and i in(len(b)-3,len(b)-2)))
def inv(seq,order,size=None):
    size=size or len(seq); seq=seq[:size].ljust(size,'_'); w=len(order)
    row=[None]*size
    for p,c in zip((i for col in order for i in range(col,size,w)),seq): row[p]=c
    return ''.join('_' if '_' in a+b else '?' if '?' in a+b else KEY.get(a+b,'?') for a,b in zip(row[::2],row[1::2]))
