# Decodes data.txt with keys.tsv, sets every cipher passage beside its intended text in readings.txt and counts.
# In key A the sign 26 (_) stands between words; it is counted as a sign and left out of the comparison.
import re
K={}
for l in open('keys.tsv',encoding='utf8').read().split('\n')[1:]:
    if l: k,a,b,_=l.split('\t'); K.setdefault(k,{})[a]=b
R={l[:2]:l[3:].split(' / ') for l in open('readings.txt',encoding='utf8').read().split('\n') if l and l[0]=='T'}
def dist(a,b):                    # edit distance (sign added, lost or changed)
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
T=[0,0]
for b in open('data.txt',encoding='utf8').read().split('\n#T')[1:]:
    h,t=b.split('\n',1); f=[x.strip() for x in h.split('|')]; k=K[f[4]]; runs=[m.split() for m in re.findall(r'\[([^\]]+)\]',t)]
    r=R['T'+f[0]]; assert len(r)==len(runs); n=s=0; out=[]
    for g,x in zip(runs,r):
        u=[k.get(c,'{'+c+'}') for c in g]; w=list(x.lower().replace(' ','')); v=[y for z in u if z!='_' for y in (list(z) if z=='ll' else [z])]
        d=dist(v,w); n+=len(g); s+=d; out.append(f"   {''.join(u)}  ->  {x}"+(f"  ({d})" if d else ''))
    T[0]+=n; T[1]+=s
    print(f"T{f[0]}  key {f[4]}  signs {n}  slips {s}  exact from the key {100*(n-s)/n:.0f}%"); print('\n'.join(out))
print('all: signs',T[0],'| slips mended',T[1])
