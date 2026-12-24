"""Recounts every number in the paper from the transcription files and the key tables. Run: python3 check.py"""
import re,csv,glob,sys
def key(n):
    r=list(csv.reader(open(f'key_{n}.tsv',encoding='utf8'),delimiter='\t'))[1:];return dict(r)
SET=[s for s in [('no221_R4821.txt','V'),('no236_R4822.txt','F'),('no242_R4823.txt','V'),('no258_R4824.txt','V'),('no273_R4826.txt','V'),('no274_R4827.txt','L')] if glob.glob(s[0])]
T=dict(lines=0,num=0,let=0,code=0,firm=0,prob=0,uns=0,lost=0)
for f,kn in SET:
    K=key(kn);c=dict.fromkeys(T,0);codes={};used={};sett={};nn=0;nset=0
    print('\n==',f,'key',kn)
    for l in open(f,encoding='utf8'):
        if l[0]=='#' or not l.strip():continue
        lab,rest=l.rstrip('\n').split(' ',1);o='';has=False
        for t in re.findall(r'\[[^\]]*\]|\S+',rest):
            if t[0]=='[':o+=' '+t+' ';continue
            if t=='|':continue
            if t=='~':c['lost']+=1;o+='~';continue
            has=True;p='';name=False
            if t[:2] in('u/','p/'):p,t=t[0],t[2:]
            if t[:2]=='N:':name,t=True,t[2:]
            t=t.rstrip('?');c['num']+=1
            v=None if name else K.get(t)
            if v is None and p!='u':c['code']+=1;codes[t]=codes.get(t,0)+1;o+='<'+t+'>';continue
            nn+=1;nset+=p!='u'
            m=len(re.sub('[^a-z]','',v)) if kn=='L' and v else 1
            c['let']+=m;c['uns' if p=='u' else 'prob' if p=='p' else 'firm']+=m
            used[t]=used.get(t,0)+1
            if p!='u':sett[t]=sett.get(t,0)+1
            o+={'':'%s','u':'{%s}','p':'(%s)'}[p]%(v or t)
        c['lines']+=has;print(lab,o)
    for k in T:T[k]+=c[k]
    print(f"cipher lines {c['lines']}, numbers {c['num']}: {c['let']} letters, {c['code']} name or word codes ({len(codes)} different), places lost {c['lost']}")
    print(f"letters in read words {c['firm']} of {c['let']} = {100*c['firm']/c['let']:.1f}%; probable {c['prob']}; with them {c['firm']+c['prob']} = {100*(c['firm']+c['prob'])/c['let']:.1f}%; not settled {c['uns']}")
    if kn=='L':print(f"key-L numbers with a settled value in place: {nset} of {nn} = {100*nset/nn:.1f}%; different numbers {len(used)}; with a settled value {len(sett)}, of which once only {sum(v==1 for v in sett.values())}")
    print('codes:',', '.join(f'{k} x{v}' for k,v in sorted(codes.items())))
print('\nTOTAL',T)
