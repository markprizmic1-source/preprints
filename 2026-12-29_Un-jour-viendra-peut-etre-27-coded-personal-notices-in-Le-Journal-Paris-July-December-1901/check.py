#!/usr/bin/env python3
"""Recompute the counts in the paper from readings_1901_jul_dec_v3.tsv.
coded_words_printed and coded_words_read are aligned word for word; "_" = not read.
The key is applied to every coded word as printed. "exact" = it gives the reading letter for letter
(accents, apostrophes and line-end hyphens dropped). Every other word is listed: printed > result = reading."""
import csv,unicodedata
A26='abcdefghijklmnopqrstuvwxyz';A25=A26.replace('w','')
fold=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isascii())
sh=lambda t,k,A:''.join(A[(A.index(c)+k)%len(A)] if c in A else c for c in t)
def dec(k,t):
    t=fold(t);A=A25 if '25 letters' in k else A26
    if k.startswith('shift 1 the other'):return sh(t,1,A26)
    if k.startswith('shift'):
        t=sh(t,-int(k.split()[1].strip(',')),A);return t[::-1] if 'backwards' in k else t
    if k.startswith('reversed alphabet'):return ''.join(A26[25-A26.index(c)] for c in t)
    if k.startswith('vowels'):return t.translate(str.maketrans('aueo3','uaoei'))
    return t[::-1]
W=R=X=n9=0;w9=r9=x9=0
print('no\tdate\tsignature\tcoded\tread\t%\texact\tnot exact')
rows=list(csv.DictReader(open('readings_1901_jul_dec_v3.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
for r in rows:
    a=r['coded_words_printed'].split();b=r['coded_words_read'].split();assert len(a)==len(b)
    rd=sum(y!='_' for y in b);bad=[f'{x} not read' if y=='_' else f"{x} > {dec(r['key'],x)} = {y}" for x,y in zip(a,b) if y=='_' or dec(r['key'],x)!=y]
    ex=len(a)-len(bad);W+=len(a);R+=rd;X+=ex
    if rd/len(a)>=.9:n9+=1;w9+=len(a);r9+=rd;x9+=ex
    print(r['no'],r['date'],r['signature'],len(a),rd,round(100*rd/len(a)),ex,'; '.join(bad),sep='\t')
print(f'all: {len(rows)} notices, {W} coded words, {R} read ({100*R/W:.1f}%), {X} exact as printed ({100*X/W:.1f}%), {R-X} read as misprints, {W-R} not read')
print(f'at 90% or more: {n9} notices, {w9} coded words, {r9} read ({100*r9/w9:.1f}%), {x9} exact as printed')
