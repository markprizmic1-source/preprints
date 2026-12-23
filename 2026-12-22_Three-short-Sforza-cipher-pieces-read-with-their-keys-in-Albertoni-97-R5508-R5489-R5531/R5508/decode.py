import re,sys,collections
key={}
for l in open('key_f133r.tsv',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p,s,*n=l.rstrip('\n').split('\t'); key.setdefault(s,p)
tot=collections.Counter(); use=collections.Counter()
for l in open('R5508_transcription.tsv',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    n,t=l.rstrip('\n').split('\t'); out=[]; 
    clear=re.findall(r'\{(.*?)\}',t); t2=re.sub(r'\{.*?\}','',t)
    for tok in t2.split():
        if tok=='[': out.append('['); continue
        if tok.startswith('|') and tok.endswith('|'): tot['struck']+=1; continue
        torn=tok.endswith('['); tok=tok.rstrip('[')
        v=key.get(tok,'?'); tot['signs']+=1; use[tok]+=1
        if v=='?': tot['unknown']+=1
        elif len(v)==1: tot['letters']+=1
        else: tot['words']+=1
        out.append(v if len(v)==1 else ' '+v+' ')
        if torn: out.append('[')
    print(n,''.join(out), ('{'+' / '.join(clear)+'}') if clear else '')
print(dict(tot)); print(len(use),'sign types',dict(use.most_common()))
