#!/usr/bin/env python3
"""Recounts every number in the paper from the transcription files and the key tables. Run: python3 check.py
Two counts. "settled": the number has a settled value in its place (the count of version 1); only u/ numbers fail.
"in read words": stricter; the number must also stand in a word that is read, on a figure that is not doubtful,
and must not be a supposed null. u/, w/ and p/ numbers and nulls fail."""
import re,csv
def key(n): return dict(list(csv.reader(open(f'key_{n}.tsv',encoding='utf8'),delimiter='\t'))[1:])
tot=[0,0,0]
for f,kn in (('no215_R4820.txt','L'),('no216_R4820.txt','V'),('no270_R4825.txt','V'),('no380_R4833.txt','P')):
    K=key(kn); num=code=let=uns=lost=lines=strict=0; print('\n==',f,'key',kn)
    for l in open(f,encoding='utf8'):
        if l[0]=='#' or not l.strip(): continue
        lab,rest=l.rstrip('\n').split(' ',1); o=''; has=False
        for t in re.findall(r'\[[^\]]*\]|\S+',rest):
            if t[0]=='[': o+=' '+t+' '; continue
            if t=='~': lost+=1; o+='~'; continue
            has=True; num+=1
            if t[:2]=='N:': code+=1; o+='<'+t[2:]+'>'; continue
            p=t[0] if t[:2] in ('u/','w/','p/') else ''; t=t[2:] if p else t; t=t.rstrip('?'); let+=1; uns+=p=='u'
            assert t in K,(f,t)
            strict+=(p=='' and K[t]!='(null)')
            o+={'':'%s','u':'{%s}','w':'{%s}','p':'(%s)'}[p]%K[t].replace('(null)','_')
        lines+=has; print(lab,o)
    print(f'cipher lines {lines}; numbers {num}; name or word codes {code}; letter or syllable numbers {let}; not settled {uns}; settled {let-uns} of {let} = {100*(let-uns)/let:.1f}%; in read words {strict} of {let} = {100*strict/let:.1f}%; places lost {lost}')
    tot[0]+=let-uns; tot[1]+=let; tot[2]+=strict
print(f'\nALL FOUR: settled {tot[0]} of {tot[1]} = {100*tot[0]/tot[1]:.1f}%; in read words {tot[2]} of {tot[1]} = {100*tot[2]/tot[1]:.1f}%')
