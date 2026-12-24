"""Which Hungarian words fit the signs? Usage: python3 patterns.py hu_full.txt
hu_full.txt: H. Dave, FrequencyWords, content/2018/hu (word, frequency); not included."""
import re, sys, unicodedata
DG=[('dzs','D'),('ccs','Q'),('ssz','W'),('cs','C'),('sz','S'),('zs','Z'),('gy','G'),('ny','N'),('ty','T'),('ly','L'),('dz','X')]
V=set('aeiou')
def units(w):
    w=''.join(unicodedata.normalize('NFD',c)[0] for c in w); r=[]; i=0
    while i<len(w):
        for a,b in DG:
            if w.startswith(a,i): r.append(b); i+=len(a); break
        else: r.append(w[i]); i+=1
    return r
def fit(u,p):
    """vowels must match; same digit = same consonant; different digits = different consonants"""
    if len(u)!=len(p): return False
    m={}
    for x,c in zip(u,p):
        if c in V:
            if x!=c: return False
        elif x in V or m.setdefault(c,x)!=x: return False
    return len(set(m.values()))==len(m)
W=[]
for l in open(sys.argv[1],encoding='utf-8'):
    w,f=l.split()
    if int(f)>=5 and re.fullmatch('[a-záéíóöőúüű]+',w): W.append((w,int(f),units(w)))
print('word forms with frequency 5 or more:',len(W))
L=[(w,f) for w,f,u in W if fit(u,'1o2o3o4')]
print('line 1, ?o?o?o?:',len(L),'forms;',sum(w.endswith('m') for w,f in L),'end in -m; commonest:',', '.join(w for w,f in L[:6]))
print('  frequency: köszönöm',dict(L).get('köszönöm'),' csókolom',dict(L).get('csókolom'))
def pairs(p,thr):
    out=[]; A=[x for x in W if x[1]>=thr]
    for k in range(2,8):
        a=[x for x in A if fit(x[2],p[:k])]; b=[x for x in A if fit(x[2],p[k:])]
        for x in a:
            for y in b:
                u=x[2]+y[2]
                if fit(u,p) and u[2]=='c' and not {c for c in u if c not in V}&set('Cklm'): out.append((x[0]+' '+y[0],min(x[1],y[1])))
    return sorted(out,key=lambda t:-t[1])
for name,p,t in (('last two consonant signs different','1i2i3a4a5','pici száját'),('last two consonant signs the same','1i2i3a4a4','pici hátát')):
    r=pairs(p,50); print(f'line 2, {name}, c = c, nothing shared with cs k l m, frequency 50 or more: {len(r)} word pairs;',t,'fits:',t in dict(r))
    q=[w for w,f in r if w.startswith('pici ')]; e=[w for w in q if w.endswith('át')]
    print('   with "pici":',len(q),'; of these ending in -át (his/her/your ..., object):',', '.join(e))
