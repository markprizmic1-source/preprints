import collections
K=dict(l.rstrip('\n').split('\t')[:2] for l in open('key.tsv') if not l.startswith('sign'))
n=d=w=0;u=collections.Counter()
for l in open('transcription.txt'):
    if l[0]=='#':continue
    lab,t=l.rstrip('\n').split('\t');s=''
    for x in t.split():
        if x=='/':s+=' ';continue
        if x in '.,':s+=x;continue
        if x[-1]=='!':d+=1;x=x[:-1]
        s+=K[x];n+=1;u[x]+=1
    w+=len(s.split());print(lab,s)
print('signs',n,'doubtful',d,'sign types',len(u),'words',w);print(u.most_common())
