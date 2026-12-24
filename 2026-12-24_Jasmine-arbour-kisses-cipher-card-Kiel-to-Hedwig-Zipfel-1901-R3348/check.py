import collections
D=['N','NE','E','SE','SW','W','NW'];K={d:'abcdefg'[i] for i,d in enumerate(D)}
it=iter('hiklmnopqrstuvwxyz')
for i in range(7):
    for j in range(i+1,7):
        try:K[D[i]+'+'+D[j]]=next(it)
        except StopIteration:pass
K['SW+E']=K['E+SW']
used=collections.Counter();n=d=0;out=''
for l in open('transcription.txt'):
    if l[0]=='#':continue
    lab,t=l.rstrip('\n').split('\t');s=''
    for x in t.split():
        if x in '.?"|':s+={'.':' ','|':' ','?':'? ','"':' " '}[x];continue
        if x[-1]=='!':d+=1;x=x[:-1]
        c=K[x];s+=c;n+=1;used[c]+=1
    print(lab,s);out+=s+('' if lab in('A5','A6') else ' ')
w=[x.strip('?') for x in out.split() if x.strip('?"')]
print('\nsigns',n,'doubtful',d,'letters used',len(used),''.join(sorted(used)));print('groups',len(w),'of which single-letter abbreviations',sum(len(x)==1 for x in w));print(used.most_common(8))
