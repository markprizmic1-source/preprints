import difflib
K={}
for l in open('key.tsv'):
    a,b,_=l.rstrip('\n').split('\t');K[a]=b.split('/')
T=S=Z=M=0;used={}
for l in open('transcription.tsv'):
    i,c,w=l.rstrip('\n').split('\t');n=w.replace(' ','')
    pos=0;d='';ok=0;c2=[x for x in c if x!='.'];Z+=c.count('.')
    d=''.join(K[x][0] for x in c2);nn=n.replace('j','i').replace('ü','u')
    m=sum(b.size for b in difflib.SequenceMatcher(None,d,nn,autojunk=False).get_matching_blocks())
    for x in c2: used[x]=used.get(x,0)+1
    T+=len(c2);S+=m;print(i,len(c2),m,d,'|',w)
print('signs',T,'explained',S,round(100*S/T,1),'blots/marks',Z);print(sorted(used.items(),key=lambda x:-x[1]),len(used))
