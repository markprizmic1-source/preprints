#!/usr/bin/env python3
"""Recompute the counts in the paper from readings_1901_jul_dec.tsv.
coded_words_read: the coded words of each notice in plain form, "_" for a coded word not read.
For each notice the key is applied to the UNCORRECTED scan text; a word counts as "exact" when it comes
out of the scan text letter for letter, without any repair. The rest rest on a repair of the scan text."""
import csv,re,unicodedata
A26='abcdefghijklmnopqrstuvwxyz';A25=A26.replace('w','')
def fold(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe')) if c.isascii())
def sh(t,k,A):return ''.join(A[(A.index(c)+k)%len(A)] if c in A else c for c in t)
def rev(t):return re.sub('[a-z]+',lambda m:m[0][::-1],t)
def dec(k,t):
    A=A25 if '25 letters' in k else A26
    if k.startswith('shift 1 the other'):return sh(t,1,A26)
    if k.startswith('shift'):
        t=sh(t,-int(k.split()[1].strip(',')),A);return rev(t) if 'backwards' in k else t
    if k.startswith('reversed alphabet'):return ''.join(A26[25-A26.index(c)] if c in A26 else c for c in t)
    if k.startswith('vowels'):return t.translate(str.maketrans('aueo3','uaoei'))
    return rev(t)
R=list(csv.DictReader(open('readings_1901_jul_dec.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
W=U=X=n90=0
print('no\tdate\tsignature\tcoded\tread\t%\texact from scan\twords resting on a repair')
for r in R:
    t=fold(re.sub(r"(?<=\w)['’](?=\w)",'',r['scan_text_uncorrected'].replace(' / ',' ')))
    have=re.findall('[a-z0-9]+',dec(r['key'],t))+re.findall('[0-9]+',t)
    pool=list(have);w=r['coded_words_read'].split();rd=[x for x in w if x!='_'];bad=[]
    for x in rd:
        if x in pool:pool.remove(x)
        else:bad.append(x)
    p=100*len(rd)/len(w);W+=len(w);U+=len(w)-len(rd);X+=len(rd)-len(bad);n90+=p>=90
    print(r['no'],r['date'],r['signature'],len(w),len(rd),round(p),len(rd)-len(bad),' '.join(bad),sep='\t')
print(f'notices {len(R)}; at 90% or more {n90}; coded words {W}; read {W-U} ({100*(W-U)/W:.1f}%); exact from the uncorrected scan text {X} ({100*X/W:.1f}% of all); resting on a repair {W-U-X}')
