"""Build ru29.bin, the 29-letter Russian 4-gram model used by check.py --controls.
Corpus: Cyrillic words of the Russian reading files (names matching ru.txt, -ru.md, ru.md, reading*.md/txt, *russian*)
in a CypherSolver clone (github.com/dbourdeau/cyphersolver; built from commit 7ddff143 on 28 Dec 2026).
й->и, э->е, ъ->ь, ё->е. Interpolated 4/3/2/1-gram probabilities 0.55/0.25/0.12/0.08.
python3 lm29.py /path/to/cyphersolver"""
import sys,os,re,glob,math,array,collections
root=sys.argv[1]; txt=[]
for p in glob.glob(os.path.join(root,'targets','**','*'),recursive=True):
    if not os.path.isfile(p) or os.path.getsize(p)>3_000_000: continue
    if not re.search(r'(ru\.txt|-ru\.md|ru\.md|reading.*\.(md|txt)|russian)',os.path.basename(p),re.I): continue
    try: s=open(p,encoding='utf-8').read()
    except Exception: continue
    w=re.findall(r'[А-Яа-яЁё]+',s)
    if len(w)>20: txt.append(' '.join(w))
s=' '.join(txt).lower().replace('ё','е').replace('й','и').replace('э','е').replace('ъ','ь')
A29='абвгдежзиклмнопрстуфхцчшщюяыь'; s=''.join(c for c in s if c in A29); A=29; N=len(s)
C=[collections.Counter(s[i:i+k] for i in range(len(s)-k+1)) for k in range(1,5)]
def p(k,ctx,d):
    if k==1: return C[0][d]/N
    cc=C[k-2][ctx]; return C[k-1][ctx+d]/cc if cc else 0.0
tab=array.array('f',[0.0]*A**4)
for i,a in enumerate(A29):
 for j,b in enumerate(A29):
  for k,c in enumerate(A29):
   for l,d in enumerate(A29):
    tab[((i*A+j)*A+k)*A+l]=math.log(0.55*p(4,a+b+c,d)+0.25*p(3,b+c,d)+0.12*p(2,c,d)+0.08*p(1,'',d))
open('ru29.bin','wb').write(tab.tobytes()); print('letters',N)
