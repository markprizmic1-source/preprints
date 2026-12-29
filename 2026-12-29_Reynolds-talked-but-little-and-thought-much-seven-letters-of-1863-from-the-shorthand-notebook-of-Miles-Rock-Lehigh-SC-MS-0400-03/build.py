import re
o=["letter\tdate\timage\tline\tpos\tword\tstatus"];L=None
for r in open('rock.txt',encoding='utf-8'):
    r=r.strip()
    if not r or r[0]=='#':continue
    if r[0]=='@':L=r[1:].split();n=0;continue
    n+=1;r=r.replace('com-','com-')
    for i,w in enumerate(r.split(),1):
        s='U' if w=='?' else 'T' if w.endswith('?') else 'F'
        o.append('\t'.join([*L,str(n),str(i),w if s=='U' else w.rstrip('?'),s]))
open('rock.tsv','w',encoding='utf-8').write('\n'.join(o)+'\n')
