import glob,re,unicodedata,collections,math,random
ws=[]
for f in glob.glob('cd1/**/*.tbf',recursive=True): ws+=re.findall(r'\(\S+ (\S+) \S+\)',open(f,encoding='latin-1').read())
t=' '.join(w.replace('_',' ') for w in ws if '*' not in w).lower().replace('ñ','n')
t=''.join(c for c in unicodedata.normalize('NFD',t) if 'a'<=c<='z')
print(len(t))
hold=t[-20000:]; t=t[:-20000]
q=collections.Counter(t[i:i+4] for i in range(len(t)-3)); N=sum(q.values()); fl=math.log10(.02/N)
with open('q.bin','w') as g:
    for a in range(26**4):
        s=''.join(chr(97+(a//26**k)%26) for k in (3,2,1,0)); g.write('%.4f\n'%(math.log10(q[s]/N) if q[s] else fl))
ct="""32 88 47 34 33 91 33 87 19 82 29 98 89 38 92 17 86 12 18 12 30 84 32 88 33 17 16 93 92 77 98 39 12 39 82 17 16 82 97 12 18 10 82 18 39 82 82 17 16 98 87 91 32 17 16 92 18 39 12 87 11 73 22 39 23 92 17 16 33 10 93 32 77 15 14 92 18 33 97 93 15 80 93 25 33 37 32 18 93 17 86 33 10 73 99 14 32 99 98 33""".split()
m=[({'7':'2','8':'1','9':'3'}.get(x[0],x[0])+x[1]) for x in ct]; S=sorted(set(m)); real=[S.index(x) for x in m]
random.seed(5); out=[real]
for i in range(5):
    s=real[:]; random.shuffle(s); out.append(s)
for i in range(5):
    k=random.randrange(len(hold)-100); s=hold[k:k+100]; U=sorted(set(s)); out.append([U.index(c) for c in s]); print('control',i,s)
open('ct.txt','w').write('\n'.join(' '.join(map(str,[max(o)+1]+o)) for o in out)); print(len(S))
