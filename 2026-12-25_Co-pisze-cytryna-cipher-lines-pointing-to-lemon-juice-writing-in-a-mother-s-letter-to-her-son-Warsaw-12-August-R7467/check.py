"""R7467: decode transcription.txt with key.tsv and count what reads (version 2)."""
import os,re
H=os.path.dirname(os.path.abspath(__file__))
key={}
for l in open(os.path.join(H,'key.tsv'),encoding='utf8').read().split('\n')[1:]:
    if l.strip():
        s,v,st=l.split('\t')[:3]; key[s]=(v,st)
show={'e-nasal':'ę','a-nasal':'ą','l-stroke':'ł','?':'?'}
groups=[]
for l in open(os.path.join(H,'transcription.txt'),encoding='utf8'):
    if l[0]!='L': continue
    l=re.sub(r'\[.*?\]','',l); g,*t=l.split()
    out=''.join(show.get(key[x.rstrip('?')][0],key[x.rstrip('?')][0]) for x in t)
    groups.append((g,t,out)); print(g,' '.join(t),'->',out)
# READ = a word or a clear part of one, every sign sure or the word fixed by its neighbours; PROB = see reading.md
READ={'L1.04':'co','L1.05':'piszę','L1.06':'cytryną','L2.09':'dziesz','L2.10':'dobre','L2.11':'rady','L2.12':'ktore','L2.13':'ci','L2.14':'bardzo',
      'L2.15':'zyczę','L3.20':'sercu','L3.21':'tak','L3.22':'kochaiący','L4.25':'elle','L4.26':'ne','L4.27':'cherche','L4.28':'que','L4.29':'votre','L4.30':'bien'}
PROB={'L1.02':'zar','L1.02b':'pod','L1.03':'tym','L1.07':'aeapisane','L1.08':'znat','L2.16':'słu','L3.17':'chac','L3.18':'mozez','L3.19':'ufac','L3.23':'nas','L3.24':'matki'}
for g,t,out in groups:
    if g in READ: assert out==READ[g],(g,out)
    if g in PROB: assert out==PROB[g],(g,out)
n=len(groups); toks=sum(len(t) for g,t,o in groups); rt=sum(len(t) for g,t,o in groups if g in READ); pt=sum(len(t) for g,t,o in groups if g in PROB)
types={x.rstrip('?') for g,t,o in groups for x in t}
print('groups',n,'| read',len(READ),'| probable or part-read',len(PROB),'| open',n-len(READ)-len(PROB))
print('signs',toks,'| in read groups',rt,'| in probable groups',pt,'| in open groups',toks-rt-pt)
print('different signs',len(types),'| with a value',sum(key[x][0]!='?' for x in types),'| sure',sum(key[x][1]=='sure' for x in types))
print('read or probable: %d of %d groups = %.0f%%; read only: %.0f%%'%(len(READ)+len(PROB),n,100*(len(READ)+len(PROB))/n,100*len(READ)/n))
assert (n,len(READ),len(PROB))==(31,19,11)
