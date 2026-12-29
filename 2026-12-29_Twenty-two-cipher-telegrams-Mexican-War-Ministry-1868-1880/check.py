# Decodes data.txt with keys.tsv, sets every cipher run beside its intended text in readings.txt and counts.
import re
K={};
for l in open('keys.tsv',encoding='utf8').read().split('\n')[1:]:
    if l: k,a,b,_=l.split('\t'); K.setdefault(k,{})[a]=b
R={l[:3]:[x.strip() for x in re.split(r' / |^/ ',l[4:])] for l in open('readings.txt',encoding='utf8').read().split('\n') if l and l[0]=='S'}
def toks(s):                      # units of a reading: one per letter, one per WORD code, one per open sign
    out=[]
    for w in s.split():
        if w in CODES: out.append(w); continue
        for p in re.findall(r'\{\d+\}|.',w): out.append(p.lower().translate(str.maketrans('áéíóú','aeiou')))
    return out
def dist(a,b):                    # edit distance (sign added, lost or changed)
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
CODES={v for k in K.values() for v in k.values() if v.isupper()}
T=[0,0,0]
print('tel.  key  signs  open  slips  runs')
for b in open('data.txt',encoding='utf8').read().split('\n#S')[1:]:
    h,t=b.split('\n',1); f=[x.strip() for x in h.split('|')]; k=K[f[4]]; n=o=s=0; runs=[]
    for m in re.finditer(r'\b\d{1,3}(?: \d{1,3}\b)+',t):
        g=m[0].split(); u=[]
        for x in g:
            v=k.get(x)
            u+= ['{'+x+'}'] if v is None else [v] if v.isupper() else list(v)
        runs.append(u); n+=len(g); 
    r=R['S'+f[0]]; assert len(r)==len(runs),(f[0],len(r),len(runs))
    lines=[]
    for u,x in zip(runs,r):
        d=dist(u,toks(x)); s+=d; o+=len(re.findall(r'\{',x))
        if d: lines.append(f"      {''.join(' '+y+' ' if len(y)>2 and y[0]!='{' else y for y in u)}  ->  {x}  ({d})")
    print(f"S{f[0]}   {f[4]}   {n:4d}   {o:3d}   {s:4d}   {len(runs)}"); print('\n'.join(lines)) if lines else None
    T[0]+=n; T[1]+=o; T[2]+=s
print('all: signs',T[0],'| signs whose value is not proved',T[1],'| slips mended',T[2])
