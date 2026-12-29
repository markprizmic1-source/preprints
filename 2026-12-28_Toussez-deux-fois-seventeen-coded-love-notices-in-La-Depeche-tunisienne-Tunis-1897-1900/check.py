"""Recount every number in the paper from readings.tsv.
Words are counted outside square brackets. A word is unread if listed as doubtful.
Strict count: each figure sign left unread (a bracketed group containing a digit,
e.g. [15], [3b]) also counts as one unread word; the signature signs
[B15] and [B25A] are read as signatures and not counted."""
import csv,re,collections
R=list(csv.DictReader(open('readings.tsv'),delimiter='\t'))
def wc(r):
    w=len(re.findall(r"[A-Za-zÀ-ÿ']+",re.sub(r'\[[^\]]*\]','',r['french']).replace('-',' ')))
    d=len([x for x in r['doubtful'].split(';') if x])
    s=len([g for g in re.findall(r'\[([^\]]*\d[^\]]*)\]',r['french']) if not re.match(r'B\d',g)])
    return w,d,s
print('id\tdate\tseries\tclaim\twords\tdoubtful\tsigns\tread%\tstrict%')
low=(101,'')
for r in R:
    w,d,s=wc(r); p=100*(w-d)/w; q=100*(w-d)/(w+s)
    print(f"{r['id']}\t{r['date']}\t{r['series']}\t{r['claim']}\t{w}\t{d}\t{s}\t{p:.1f}\t{q:.1f}")
    assert q>=80, r['id']
    if r['claim']!='edition only' and q<low[0]: low=(q,r['id'])
c=collections.Counter(r['claim'] for r in R)
new=[r for r in R if r['claim']!='edition only']
W=sum(wc(r)[0] for r in new); D=sum(wc(r)[1] for r in new); S=sum(wc(r)[2] for r in new)
print('notices',len(R),dict(c))
print('claimable',len(new),'words',W,'doubtful',D,f'read {100*(W-D)/W:.1f}%','| unread signs',S,f'strict {100*(W-D)/(W+S):.1f}%')
print('at 90%+ (strict):',sum(1 for r in new if 100*(wc(r)[0]-wc(r)[1])/(wc(r)[0]+wc(r)[2])>=90),'| lowest strict',f'{low[0]:.1f}',low[1])
ed=[r for r in R if r['claim']=='edition only']
print('edition',len(ed),'words',sum(wc(r)[0] for r in ed),'doubtful',sum(wc(r)[1] for r in ed))
