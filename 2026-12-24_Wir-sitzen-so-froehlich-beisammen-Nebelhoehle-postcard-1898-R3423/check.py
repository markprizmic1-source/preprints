import collections
K=dict(l.rstrip('\n').split('\t')[:2] for l in open('key.tsv') if not l.startswith('sign'))
r=d=u=0;c=collections.Counter()
for l in open('transcription.txt'):
    if l[0]=='#':continue
    lab,t=l.rstrip('\n').split('\t');s=''
    for x in t.split():
        if x[-1]=='?':u+=1;s+='['+K[x[:-1]]+'?]';continue
        if x[-1]=='!':d+=1;x=x[:-1]
        r+=1;c[x]+=1;s+=K[x]
    print(lab,s)
print('signs',r+u,'read',r,'of these doubtful',d,'not read',u,'share read %.1f%%'%(100*r/(r+u)))
print('sign types',len(c),'seen once',sum(v==1 for v in c.values()))
# Outside check: lines 1-3 of the printed folk version (volksliederarchiv.de), "ss/tz" as the card spells them
song="wirsitzensofröhlichbeisammenundhabeneinandersoliebundwünschenimfrohengefühle"
txt='';cnt=0
for l in open('transcription.txt'):
    if l[0]!='#':
        for x in l.rstrip('\n').split('\t')[1].split():
            if len(txt)<len(song): txt+=K[x.rstrip('!?')];cnt+=1
print('signs under the song text',cnt);print(txt);print(song)

print('differences from the song',[(i+1,a,b) for i,(a,b) in enumerate(zip(txt,song)) if a!=b])
