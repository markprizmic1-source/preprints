import re,collections
from key import val
tr=[]
for l in open('transcription.txt'):
    if l.startswith('#') or not l.strip(): continue
    b=re.sub(r'\{[^}]*\}',' ',l.split('|',1)[1]); tr+=b.split()
W=[l.rstrip('\n').split('\t') for l in open('words.tsv') if l.strip() and l[0]!='#']
used=[t for w in W for t in w[1].split()]
nonnull=[t for t in tr if val(t)!='']
assert collections.Counter(used)==collections.Counter(nonnull),(collections.Counter(used)-collections.Counter(nonnull),collections.Counter(nonnull)-collections.Counter(used))
print('groups',len(tr),'nulls',sum(val(t)=='' for t in tr),'name codes unread',sum(val(t) is None for t in tr),'read',sum(bool(val(t)) for t in tr))
print('distinct unread name codes',sorted({t for t in tr if val(t) is None}))
print('words',len(W),'read',sum(w[2]!='?' for w in W),'unread',sum(w[2]=='?' for w in W),'read and glossed at the time',sum(w[2]!='?' and w[3]=='g' for w in W),'read, no gloss',sum(w[2]!='?' and w[3]=='-' for w in W))
for w in W:
    if w[2]!='?': print(w[0],''.join(val(t) for t in w[1].split()),'=',w[2],w[3])
