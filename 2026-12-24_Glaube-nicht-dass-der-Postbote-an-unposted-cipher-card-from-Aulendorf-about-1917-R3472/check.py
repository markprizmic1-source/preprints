import re,collections
key={}
for l in open('key_R3472.tsv',encoding='utf8').read().split('\n')[1:]:
    if l: s,v,_=l.split('\t'); key[s]=v.split('/')
T={l.split('\t')[0]:l.split('\t')[1] for l in open('R3472_transcription.txt',encoding='utf8') if l[0]!='#'}
P={l.split('\t')[0]:l.split('\t')[1].strip() for l in open('R3472_reading.txt',encoding='utf8')}
n=d=mis=0; use=collections.Counter(); words=0
for k in T:
    out=[]; plain=re.sub(r'[^\wäöü]','',P[k].lower()); i=0
    for t in T[k].split():
        if t in '/!,.=': continue
        if t[0]=='{': d+=1; t=t[1:-1]
        n+=1; use[t]+=1
        m=[v for v in key[t] if plain.startswith(v,i)]
        if m: i+=len(m[0])
        else: mis+=1; print('mismatch',k,t,plain[i:]); i+=len(key[t][0])
    if i!=len(plain): print('length',k,plain[i:])
    words+=len([w for w in P[k].split()])
brk=sum(p.endswith('=') for p in P.values())
print('signs',n,'doubtful',d,'mismatches',mis,'sign types',len(use),'words',words-brk)
print(use.most_common())
b=[l.rstrip('\n').split('\t') for l in open('blind_test.tsv')][1:]
print('blind test:',sum(r[3]=='yes' for r in b),'of',len(b),'labels agree')
