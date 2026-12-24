from key import *
import sys,collections
tot=0;st=collections.Counter();un=collections.Counter()
for l in open('transcription.txt'):
    if l.startswith('#') or not l.strip(): continue
    name,body=l.split('|',1)
    out=[]
    for part in re.findall(r'\{[^}]*\}|\S+',body):
        if part[0]=='{': out.append(part); continue
        v=val(part); tot+=1
        if v is None: st['name code, not read']+=1; un[part]+=1; out.append('['+part+']')
        elif v=='': st['null']+=1; out.append('·')
        else: st['read']+=1; out.append(v)
    print(name.strip(),' '.join(out))
print(tot,dict(st)); print(un)
