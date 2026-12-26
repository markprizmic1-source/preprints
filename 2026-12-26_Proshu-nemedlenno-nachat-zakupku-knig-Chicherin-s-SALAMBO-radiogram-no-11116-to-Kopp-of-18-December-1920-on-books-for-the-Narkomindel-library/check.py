"""Recount every number in the paper from transcription.txt, key.json and reading.tsv.
Standard library only. Run: python3 check.py"""
import json,re,random,csv,collections,pathlib
D=pathlib.Path(__file__).resolve().parent
K=json.load(open(D/'key.json'));W=K['width'];order=[c-1 for c in K['columns_in_sending_order_from_1']]
groups=(D/'transcription.txt').read_text().split()
s=''.join(groups)
def dec(s,order):
    n=len(s);g=['']*n;p=0
    for c in order:
        m=len(range(c,n,W));g[c::W]=s[p:p+m];p+=m
    return ''.join(g)
p=dec(s,order)
print('groups on the sheet:',len(groups),'| letters received:',len(s),'| grid: %d full rows of %d and %d letters'%(len(s)//W,W,len(s)%W))
assert len(s)==K['cells']
rows=list(csv.DictReader(open(D/'reading.tsv'),delimiter='\t'))
q=0
for r in rows:
    L=len(r['reading']);assert p[q:q+L]==r['received'],(r,p[q:q+L]);q+=L
assert q==len(p)
C=collections.Counter(r['status'] for r in rows)
words=C['L']+C['R']+C['U']
print('words (name markers x left out):',words,'| as received:',C['L'],'| corrected:',C['R'],'| unread:',C['U'],'| name markers:',C['M'])
print('words read: %d of %d (%.1f%%)'%(C['L']+C['R'],words,100*(C['L']+C['R'])/words))
reading=''.join(r['reading'] for r in rows)
agree=lambda t:sum(a==b for a,b in zip(t,reading) if b!='?')
lett=sum(1 for b in reading if b!='?')
a=agree(p);print('letters of the decryption equal to the reading: %d of %d (%.1f%%)'%(a,lett,100*a/lett))
rng=random.Random(20261226);b=[]
for _ in range(200):
    o=order[:];rng.shuffle(o);b.append(agree(dec(s,o)))
print('control, 200 shuffled column orders: mean %.1f, max %d, reaching %d: %d of 200'%(sum(b)/200,max(b),a,sum(x>=a for x in b)))
