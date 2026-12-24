"""Recount: apply the rule to every group of transcriptions.txt, compare with key.tsv, count shares.
Rule (June 1911), group d1 d2 d3 d4 d5:
  4 digits a b c d      : label M = 10d+b,           row = 10c+a, page number n = M-79
  5 digits, d5 = 1      : label M = 100+10*d3+d2,    row = 10*d4+d1, n = M-79
  5 digits, d5 = 3..7   : label L = 100*d5+10*d3+d2, row = 10*d4+d1, n = (L-249)/2
  printed page = n for n <= 214; in the place list n+2 (Vila Real, Chaves) or n (Viana do Castelo, VIANA below)."""
import re,collections
VIANA={'29846','31197'}
def rule(g):
    d=[int(c) for c in g]
    if len(g)==4:
        return 10*d[3]+d[1]-79, 10*d[2]+d[0]
    if d[4]==1:
        return 100+10*d[2]+d[1]-79, 10*d[3]+d[0]
    L=100*d[4]+10*d[2]+d[1]
    if L%2==0 or not 251<=L<=721: return None
    n=(L-249)//2
    return (n if n<=214 or g in VIANA else n+2), 10*d[3]+d[0]
key={}
for l in open('key.tsv',encoding='utf-8'):
    if l[0].isdigit():
        g,p,r,e,s=l.rstrip('\n').split('\t'); key[g]=(p,r,e,s)
bad=[g for g,(p,r,e,s) in key.items() if p!='-' and rule(g)!=(int(p),int(r))]
print('key entries',len(key),'; rule disagrees with key.tsv for:',bad or 'none')
tot=collections.Counter();ok=collections.Counter();cur=None;alltok=[]
for l in open('transcriptions.txt',encoding='utf-8'):
    if l.startswith('#'):continue
    if l.startswith('@'):cur=l[1:6];continue
    for g in re.findall(r'(?<!\d)\d{4,5}(?!\d)',l):
        tot[cur]+=1;alltok.append(g)
        if g in key and key[g][3].startswith('ok'): ok[cur]+=1
for k in tot: print(k,'%d of %d groups read'%(ok[k],tot[k]))
print('all: %d of %d group tokens read (%.0f%%); different groups %d, read %d'%(sum(ok.values()),sum(tot.values()),100*sum(ok.values())/sum(tot.values()),len(set(alltok)),sum(1 for g in set(alltok) if key[g][3].startswith('ok'))))
print('groups missing from key:',[g for g in set(alltok) if g not in key])
