import csv,re,collections,sys
exec(open('check.py').read().split("print('rows:'")[0])
FREQ=sorted(VOCAB,key=len)
PRE=collections.defaultdict(list)
for w in VOCAB:
    for i in range(2,min(len(w),6)+1): PRE[w[:i]].append(w)
def near(d):
    out=[]
    if d in VOCAB: return ['='+d]
    if len(d)>=2 and d in PRE: out.append('pre:'+','.join(sorted(PRE[d],key=len)[:3]))
    if len(d)>=4:
        for i in range(len(d)):
            for c in 'abcdefghijklmnopqrstuvxyz':
                x=d[:i]+c+d[i+1:]
                if x in VOCAB and x!=d: out.append('~'+x); break
            if len(out)>3: break
    return out[:4]
sel=[r for r in R if r['status'].startswith('new') and 20<=pct(r)<90]
for r in sel:
    rd=set(norm(r['french']).split()); fs=[f for f in candidates(r['key']) if callable(f)] or [lambda w:w]
    words=[w for w in norm(r['image_transcription']).split() if re.search('[a-z]',w)]
    if 'whole notice' in r['key']: words=[w[::-1] for w in words]
    un=[]
    for w in words:
        if w in rd or len(w)==1 or w in SHORT or (len(w)>=3 and w in VOCAB): continue
        if any(f(w) in rd for f in fs): continue
        opts={}
        for f in fs:
            d=f(w); n=near(d)
            if n: opts[d]=n
        un.append((w,opts))
    print('##',r['no'],r['signature'][:14],r['pct'],'|',r['key'][:50])
    print('   T:',r['image_transcription'][:300]); print('   F:',r['french'][:300])
    for w,o in un: print('     ',w,'->',dict(list(o.items())[:3]))
