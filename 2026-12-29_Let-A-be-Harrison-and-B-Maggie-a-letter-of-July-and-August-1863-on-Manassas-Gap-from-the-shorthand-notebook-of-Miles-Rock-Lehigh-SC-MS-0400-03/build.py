import sys;sys.path.insert(0,'.')
from align import load,al,n
rows=[];L=None;k=0
for r in open('rock.txt',encoding='utf-8'):
    r=r.strip()
    if not r or r[0]=='#':continue
    if r[0]=='@':L=r[1:].split();k=0;continue
    k+=1
    for i,w in enumerate(r.split(),1):
        s='L' if w[0]=='|' else 'U' if w=='?' else 'T' if w.endswith('?') else 'F'
        rows.append([*L,str(k),str(i),w.lstrip('|') if s=='L' else w if s=='U' else w.rstrip('?'),s,'-'])
W=[r for r in rows if r[6]!='L' ];f=[(r[5],r[6]) for r in rows]
H=[]
for X in('reading_1_blind.txt','reading_2_blind.txt'):
    H.append([bool(y and y[1]!='U' and n(x[0])==n(y[0])) for x,y in al(f,load(X)) if x])
for r,a,b in zip(rows,*H):
    if r[6] in'FT':r[7]='both' if a and b else 'review'
open('rock.tsv','w',encoding='utf-8').write('letter\tdate\timage\tline\tpos\tword\tstatus\tbasis\n'+''.join('\t'.join(r)+'\n' for r in rows))
