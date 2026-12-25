# Decodes radio message no. 134 and recounts every number in the paper. Python 3, no packages.
import csv, collections
ct=open('transcription.txt').read().split()
key={n:r['letter'] for r in csv.DictReader(open('key.tsv'),delimiter='\t') for n in r['number'].split(',')}
out=''.join(key[x] for x in ct)
fold=lambda x:{'7':'2','8':'1','9':'3'}.get(x[0],x[0])+x[1]
def ic(t):
    c=collections.Counter(t); n=len(t); return sum(v*(v-1) for v in c.values())/(n*(n-1))
# (word as decoded, state)
W=[('es','opening'),('y','opening'),('hagan','sure'),('movimiento','sure'),('sobre','sure'),('santa','place'),('exico','place'),
('con','sure'),('todos','sure'),('los','sure'),('coontingentes','sure'),('con','sure'),('qu','sure'),('?','open'),('cuenta','sure'),
('la','sure'),('expresada','sure'),('plaza','sure'),('de','sure'),('santa','sure'),('lucrecia','sure')]
assert ''.join(w for w,_ in W)==out
n=collections.Counter()
for w,s in W: n[s]+=len(w)
m=[fold(x) for x in ct]
pairs=[(a,b) for a in sorted(set(ct)) for b in sorted(set(ct)) if a<b and fold(a)==fold(b)]
print(' '.join(w for w,_ in W))
print('groups',len(ct),'| different',len(set(ct)),'| after folding the tens',len(set(m)))
print('index of coincidence %.3f, folded %.3f'%(ic(ct),ic(m)))
print('pairs with both members present',len(pairs),'| same letter in all:',all(key[a]==key[b] for a,b in pairs))
print('groups in sure words',n['sure'],'| probable opening',n['opening'],'| place after "sobre"',n['place'],'| open',n['open'])
