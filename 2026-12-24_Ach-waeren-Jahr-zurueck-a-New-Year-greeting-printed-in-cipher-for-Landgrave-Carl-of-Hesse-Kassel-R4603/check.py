# Checks that each segment is a one-to-one substitution and recounts the numbers in the paper.
import csv, collections
R=list(csv.DictReader(open('transcription.tsv'),delimiter='\t'))
tw=tl=once=0
for r in R:
    c,p=r['cipher'].split(),r['plain'].split()
    assert [len(x) for x in c]==[len(x) for x in p]
    k,inv={},{}
    for a,b in zip(''.join(c),''.join(p)):
        assert k.setdefault(a,b)==b and inv.setdefault(b,a)==a
    f=collections.Counter(''.join(c)); tw+=len(c); tl+=sum(f.values()); once+=sum(v==1 for v in f.values())
    print(r['segment'],r['indicator'],' '.join('%s=%s'%(x,k[x]) for x in sorted(k)))
print('segments',len(R),'| words',tw,'| text letters',tl,'| indicator letters',2*len(R),'| letters whose sign occurs once in its segment',once)
