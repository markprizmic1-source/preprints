"""R7466: decode transcription.txt with key.tsv and recount the numbers used in reading.md."""
import os
H=os.path.dirname(os.path.abspath(__file__)); key={}
for l in open(os.path.join(H,'key.tsv'),encoding='utf8').read().split('\n')[1:]:
    if l.strip(): a,b=l.split('\t')[:2]; key[a]=b
out={}; signs=[]
for l in open(os.path.join(H,'transcription.txt'),encoding='utf8'):
    if l[0]=='L' and l[1] in '12': n,*t=l.split(); t=[x for x in t if x[0]!='[']; signs+=t; out[n]=''.join({'lb':'L'}.get(key[x],key[x]) for x in t)
print(out); used=set(signs)
assert out=={'L1':'slachcicpolskimadoku','L2':'niawaiewodakaliskimuoneprzysLak'}
mut=[a for a in used if key.get(key[a])==a]
print('signs',len(signs),'| different',len(used),'| in mutual pairs',len(mut),'=',len(mut)//2,'pairs'); assert (len(signs),len(used),len(mut))==(51,19-0,14)
words='slachcic polski ma doku- / -nia wa(o)iewoda kaliski mu one przysLa(L)'.split(); words=[w for w in words if w!='/']
print('cipher words',len(words),'| cut by the hole',sum(w[0]=='-' or w[-1]=='-' for w in words)); assert len(words)==10
