# usage: decode2.py key.tsv transcription.tsv
import re,sys,collections
key={}
for l in open(sys.argv[1],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p,s,*n=l.rstrip('\n').split('\t'); key.setdefault(s,p)
tot=collections.Counter(); use=collections.Counter()
for l in open(sys.argv[2],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    n,t=l.rstrip('\n').split('\t'); out=[]; syl=[]
    for part in re.split(r'(\{.*?\})',t):
        if part.startswith('{'): out.append(' '+part+' '); syl.append(part); continue
        for tok in part.split():
            if tok=='[': out.append('['); continue
            if len(tok)>2 and tok.startswith('|') and tok.endswith('|'): tot['struck']+=1; continue
            d=tok.endswith('?') and len(tok)>1
            if d: tok=tok[:-1]; tot['doubtful']+=1
            v=key.get(tok,'<'+tok+'>'); tot['signs']+=1; use[tok]+=1
            if v.startswith('<'): tot['unknown']+=1
            elif v=='[NULL]': tot['null']+=1; v=''
            elif len(v)==1: tot['letters']+=1
            elif len(v)==2: tot['syllables']+=1
            else: tot['words']+=1
            w=len(v)>2
            out.append((' '+v+' ') if w else v); syl.append(v+('?' if d else ''))
    print(n,re.sub(r' +',' ',''.join(out))); 
    if len(sys.argv)>3: print('   ','-'.join(syl))
print(dict(tot)); print(len(use),'sign types')
if len(sys.argv)>3: print(dict(use.most_common()))
