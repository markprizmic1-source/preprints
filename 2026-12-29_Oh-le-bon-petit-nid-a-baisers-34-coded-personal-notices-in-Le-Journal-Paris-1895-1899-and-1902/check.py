#!/usr/bin/env python3
"""Decode every transcription in readings_1895-1902.tsv by its key and recompute the counts in the paper.
mended = coded words with a printer's or writer's slip, settled by the sense; open = words not settled.
Run: python3 check.py"""
import csv,re,collections
A=[chr(97+i) for i in range(26)];B=[c for c in A if c!='w']
DIG=dict(zip('123456789','aeioulmnr'))
def shift(s,k,al): return ''.join(al[(al.index(c.lower())-k)%len(al)] if c.lower() in al else c for c in s)
atb=lambda s:''.join(A[25-A.index(c.lower())] if c.lower() in A else c for c in s)
def decode(k,s):
    m=re.match(r'shift (\d+), (\d+) letters',k)
    if m: return shift(s,int(m[1]),A if m[2]=='26' else B)
    if k.startswith('whole'): return atb(s)[::-1]
    if k.startswith('atbash'): return atb(s)
    if k.startswith('each word'): return re.sub(r"[^\W\d_]+",lambda m:m[0][::-1],s)
    if k.startswith('vowels'):
        V='aeiou';C=[x for x in A if x not in 'aeiouwy']      # plain = cipher moved on: vowels +3 of 5, consonants +2 of 19
        return ''.join(V[(V.index(x)+3)%5] if x in V else C[(C.index(x)+2)%19] if x in C else x for x in s.lower())
    return ''.join(DIG.get(c,c) for c in s)          # 3 also stands for s
R=list(csv.DictReader(open('readings_1895-1902.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
def tally(rows,name):
    T=M=O=n90=full=0
    for d in rows:
        w=[x for x in d['coded_words'].split() if x!='—'];o=len(d['open'].split());m=len(d['mended'].split())
        for x in d['open'].split()+d['mended'].split(): assert x in w,(d['no'],x)
        T+=len(w);M+=m;O+=o;n90+=(len(w)-o)/len(w)>=.9;full+=o==0
    print(f"{name}: notices {len(rows)}; read in full {full}; at 90%+ of words {n90}; coded words {T}; read {T-O} ({100*(T-O)/T:.1f}%); mended {M}; letter-exact {T-O-M} ({100*(T-O-M)/T:.1f}%)")
for d in R:
    w=[x for x in d['coded_words'].split() if x!='—'];o=len(d['open'].split())
    print(f"{d['no']:>3} {d['date']} {d['signature']:<16} {len(w)-o}/{len(w)}  {decode(d['key'],d['coded_words'])}")
new=[d for d in R if d['status']=='new']
tally(new,'NEW, scored');tally([d for d in new if d['no'][0]!='S'],'  from the list');tally([d for d in new if d['no'][0]=='S'],'  seen beside them')
tally([d for d in R if d['status']!='new'],'NOT COUNTED (Adams)')
print('new notices:',len(new),'| issues:',len({d['ark'] for d in new}))
print(collections.Counter(d['key'] for d in new).most_common()); print(sorted(collections.Counter(d['date'][:4] for d in new).items()))
