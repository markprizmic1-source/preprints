#!/usr/bin/env python3
"""Per-word decode of R5547. Usage: python3 R5547_decode_perword.py run_key.txt words.txt quad22.bin R5547_transcription.txt [label=value ...]
run_key.txt: line 2 = "KEY label=value ..." (see R5547_solver_run.txt). words.txt: Italian word list with log10 frequencies;
quad22.bin: 22^4 float32 log10 quadgram table over a..z (21 letters, no j k w y) plus word space. The models are not included."""
import sys,re,math,itertools,struct
# decode with a key; signs in AMB may take any of several letters; choose per word by lexicon + quadgram
key=dict(kv.split('=',1) for kv in open(sys.argv[1]).read().splitlines()[1].split()[1:])
WORDS=sys.argv[2]; QUAD=sys.argv[3]; CT=sys.argv[4]
for a in sys.argv[5:]:
    k,v=a.split('=',1); key[k]=v
AMB={'d':'ld','o':'hbs','b':'td','8':'al','s':'ae','p':'lr','f':'pt'}
lex={}
for l in open(WORDS):
    w,p=l.split(); lex[w]=float(p)
A="abcdefghilmnopqrstuxz_"; ix={c:i for i,c in enumerate(A)}
Q=struct.unpack('%df'%(22**4),open(QUAD,'rb').read())
def qs(s):
    s='_'+s+'_'; t=0
    for i in range(3,len(s)):
        a,b,c,d=(ix.get(ch,21) for ch in s[i-3:i+1]); t+=Q[((a*22+b)*22+c)*22+d]
    return t
def best(tokens):
    opts=[]
    for t in tokens:
        if t in AMB: opts.append(list(AMB[t]))
        else:
            v=key.get('Q' if t=='?' else t,'?'); opts.append([v if v not in ('0','_') else ''])
    cands=[''.join(c) for c in itertools.product(*opts)] if len(opts)<12 else [''.join(o[0] for o in opts)]
    sc=lambda w: (lex.get(w,-7.0)*2+qs(w))
    return max(cands,key=sc)
for l in open(CT):
    if l.startswith('#') or not l.strip(): continue
    lab,t=l.rstrip('\n').split(' ',1)
    t=t.replace('q','4'); out=[]
    for w in t.split():
        if w in ('.b.','.d.'): out.append('['+w+']'); continue
        w=w.replace('.',''); toks=[];i=0
        while i<len(w):
            if w[i:i+3] in ('R^o','R^u'): toks.append(w[i:i+3]); i+=3
            else: toks.append(w[i]); i+=1
        out.append(best(toks))
    print(lab,' '.join(out))
