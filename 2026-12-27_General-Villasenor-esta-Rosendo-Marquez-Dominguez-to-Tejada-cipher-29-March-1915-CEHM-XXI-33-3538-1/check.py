"""Recounts every number given for catalogue 11452 (CEHM XXI.33.3538.1)."""
import random   # N = n-tilde, L = ll (one sign, as in Clave Extra 3)
from collections import defaultdict,Counter
S=[('38 84 32 94 60 64','maNana'),('55 64 53 59 57','parte'),('89 18 40 93 18 97','fondos'),
   ('39 52 36 64 87 57 32 18 13','viLaseNor'),('53 78 87 77 30 83 78','rosendo'),('38 84 53 56 50 57 64','marquez'),('53 77 89 50 57 53 34 58','refuerzo')]
ROW={1:0,5:0,7:0,3:1,4:1,6:2,8:2,9:2}   # tens digits that share a row
tok=[(int(c),l) for s,p in S for c,l in zip(s.split(),p)]
assert all(len(s.split())==len(p) for s,p in S)
read=[(c,l) for c,l in tok if l!='?']
print('groups',len(tok),'different',len({c for c,_ in tok}),'given a letter',len(read))
def grid(read,row):
    cell=defaultdict(Counter)
    for c,l in read: cell[(row[c//10],c%10)][l]+=1
    return cell
cell=grid(read,ROW); ok=sum(max(x.values()) for x in cell.values())
print('groups agreeing with one letter per cell:',ok,'of',len(read)); 
for r in range(3): print('row',r,[t for t in ROW if ROW[t]==r],' '.join(f"{u}:{'/'.join(cell.get((r,u),{})) or '.'}" for u in range(10)))
multi=[(k,dict(x)) for k,x in cell.items() if len(x)>1]; print('conflicts',multi)
# letters in more than one cell
w=defaultdict(set)
for k,x in [(k,x) for k,x in cell.items() if x]: w[max(x,key=x.get)].add(k)
print('letters whose main value sits in more than one cell:',{l:sorted(v) for l,v in w.items() if len(v)>1})
rep=[c for c,n in Counter(k for k in [(ROW[c//10],c%10) for c,_ in read]).items() if n>1]; print('cells used more than once:',len(rep),'covering',sum(1 for c,_ in read if (ROW[c//10],c%10) in rep))
random.seed(1915);N=100000;h=0;best=0
L=[l for _,l in read];C=[c for c,_ in read]
for _ in range(N):
    random.shuffle(L); g=grid(zip(C,L),ROW); s=sum(max(x.values()) for x in g.values()); best=max(best,s); h+=s>=ok
print(f'shuffled plaintext: best {best} of {len(read)}; {h} of {N} reach {ok}')
print('leave-one-group-out: letters of each group given by the other six groups alone (. = cell not seen elsewhere)')
hit=n=0
for i,(s,p) in enumerate(S):
    g=grid([(int(c),l) for j,(a,b) in enumerate(S) if j!=i for c,l in zip(a.split(),b)],ROW)
    out=''
    for c,l in zip(map(int,s.split()),p):
        x=g.get((ROW[c//10],c%10)); y=x.most_common(1)[0][0] if x else '.'
        out+=y
        if y!='.': n+=1; hit+= y==l
    print('  ',p,'->',out)
print('predicted letters right:',hit,'of',n)
