import csv,random,unicodedata
f=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
K={int(r['code']):r for r in csv.DictReader(open('key.tsv',encoding='utf8'),delimiter='\t')}
W=list(csv.DictReader(open('words.tsv',encoding='utf8'),delimiter='\t'))
G=[int(g) for w in W for g in w['groups'].split()]
print('groups',len(G),'distinct',len(set(G)),'key values',len(K)); assert set(G)==set(K)
for w in W:
    s=''.join(K[int(g)]['value'] for g in w['groups'].split()); assert f(s)==f(w['word']),(s,w['word'])
print('words',len(W),'sure',sum(w['status']=='sure' for w in W),'probable',sum(w['status']!='sure' for w in W))
A={g for w in W if w['msg']=='A' for g in w['groups'].split()}
q=[g for w in W if w['msg']=='Q' for g in w['groups'].split()]
print('question Q:',len(q),'groups,',sum(g in A for g in q),'already valued from the answer A,',sum(g not in A for g in q),'new')
def pairs(v): return sum(a<=b for a,b in zip(v,v[1:]))
random.seed(1)
for name,block,codes in(('all syllables','syllable',None),('sure syllables','syllable','sure'),('words','word',None)):
    c=sorted(k for k,r in K.items() if r['block']==block and (codes is None or r['status']==codes))
    v=[f(K[k]['value'])[0 if block=='syllable' else slice(None)] for k in c]
    N=100000; o=pairs(v); best=0;hit=0;u=v[:]
    for _ in range(N):
        random.shuffle(u);p=pairs(u);best=max(best,p);hit+=p>=o
    print(f'{name}: {o} of {len(v)-1} neighbouring pairs in alphabetical order (initial letter for syllables); best of {N} shuffles {best}, {hit} reach it')

import re
T=open('transcription.txt',encoding='utf8').read()
part=lambda a,b:T[T.index(a):T.index(b)]
nums=lambda t,lo:[int(x) for x in re.findall(r'\d+',t)]
q1=part('conveniente 368','De La Barra'); a1=part('que 488','sin embargo')
for name,t in(('Q',q1),('A',a1)):
    w=[int(g) for x in W if x['msg']==name for g in x['groups'].split()]
    assert nums(t,0)==w,(name,nums(t,0),w)
print('transcription.txt and words.tsv give the same groups in the same order')
for x in 'AQ':
    r=[w for w in W if w['msg']==x]
    print(x,len(r),'code words,',sum(w['status']=='sure' for w in r),'sure,',sum(len(w['groups'].split()) for w in r),'groups')
