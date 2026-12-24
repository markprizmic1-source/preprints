# Decodes the twelve cipher passages of R4941 and counts the letters that agree with the reading (i = j).
import difflib
k={}
for p in "am bi cp du eg fv hl kx nq oy rz st".split(): k[p[0]]=p[1]; k[p[1]]=p[0]
T=S=0
for l in open('runs.tsv',encoding='utf-8'):
    if l[0]=='#': continue
    n,c,w=l.rstrip('\n').split('\t'); d=''.join(k[x] for x in c); r=w.replace(' ','').replace('j','i')
    m=sum(b.size for b in difflib.SequenceMatcher(None,d,r,autojunk=False).get_matching_blocks())
    T+=len(c); S+=m; print(n,len(c),m,d,'' if m==len(c) else '<> '+r)
print('cipher letters',T,'agree',S,f'{100*S/T:.1f}%')
