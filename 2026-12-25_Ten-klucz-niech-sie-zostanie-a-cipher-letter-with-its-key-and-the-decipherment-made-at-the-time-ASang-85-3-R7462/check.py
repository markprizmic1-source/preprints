#!/usr/bin/env python3
"""Recounts every number given in the paper from the data files. Run inside data/: python3 check.py"""
import re, csv, collections
T=[l.rstrip('\n') for l in open('transcription.txt',encoding='utf-8') if re.match(r'P\d\.\d\d ',l)]
key=list(csv.DictReader(open('key.tsv',encoding='utf-8'),delimiter='\t'))
col=list(csv.DictReader(open('collation.tsv',encoding='utf-8'),delimiter='\t'))
signs=star=words=starw=blots=0; freq=collections.Counter(); per={'P1':[0,0],'P2':[0,0]}
for l in T:
    pg=l[:2]; t=l.split(' ',1)[1]; blots+=t.count('{x}'); t=t.replace('{x}',' ')
    per[pg][0]+=1
    for w in t.split():
        words+=1; s=w.count('*'); star+=s; starw+=(s>0); w=w.replace('*','')
        signs+=len(w); per[pg][1]+=len(w); freq.update(w)
print('key letters:',len(key))
print('lines:',len(T),'| page 1:',per['P1'][0],'lines,',per['P1'][1],'signs | page 2:',per['P2'][0],'lines,',per['P2'][1],'signs')
print('signs:',signs,'| marked doubtful or of unusual form:',star,'| not so marked:',signs-star,'(%.1f%%)'%(100*(signs-star)/signs))
print('word pieces on the lines:',words,'| with a marked sign:',starw)
print('struck-out or blotted places:',blots)
print('different key letters used:',len(freq),'of',len(key),'| not used:',sorted(set(k['plain'] for k in key)-set(freq)))
print('commonest:',', '.join('%s %d'%(a,b) for a,b in freq.most_common(8)))
print('rarest:',', '.join('%s %d'%(a,b) for a,b in sorted(freq.items(),key=lambda x:x[1])[:8]))
kinds=collections.Counter(r['kind'] for r in col)
print('collation places:',len(col),dict(sorted(kinds.items())))
