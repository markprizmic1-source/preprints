"""Recount every number in the paper from readings.tsv."""
import csv,re
R=list(csv.DictReader(open('readings.tsv'),delimiter='\t'))
tot=dict(n=0,w=0,d=0)
print('id\tdate\tseries\tclaim\twords\tdoubtful\tread%')
for r in R:
    w=len(re.findall(r"[A-Za-zÀ-ÿ']+",re.sub(r'\[[^\]]*\]','',r['french']).replace('-',' '))); d=len([x for x in r['doubtful'].split(';') if x])
    pct=100*(w-d)/w
    print(f"{r['id']}\t{r['date']}\t{r['series']}\t{r['claim']}\t{w}\t{d}\t{pct:.1f}")
    assert pct>=90, r['id']
import collections
c=collections.Counter(r['claim'] for r in R)
new=[r for r in R if r['claim']!='edition only']
W=sum(len(re.findall(r"[A-Za-zÀ-ÿ']+",re.sub(r'\[[^\]]*\]','',r['french']).replace('-',' '))) for r in new); D=sum(len([x for x in r['doubtful'].split(';') if x]) for r in new)
print('notices',len(R),dict(c))
print('claimable',len(new),'words',W,'doubtful',D,f'read {100*(W-D)/W:.1f}%')

