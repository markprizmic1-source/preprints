#!/usr/bin/env python3
"""Recompute the counts in the paper from readings_nice_jean.tsv.
coded_words_printed, keys (one letter per word) and coded_words_read are aligned; "_" = not read.
Keys: A = 2 back in the alphabet without w, then the word reversed; B = 1 back; C = 1 back, reversed; R = reversed.
The key is applied to every coded word as printed. u and v count as one letter, because the writers use them so."""
import csv,unicodedata
Z='abcdefghijklmnopqrstuvxyz'
fold=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c in 'abcdefghijklmnopqrstuvwxyz')
sh=lambda t,k:''.join(Z[(Z.index(c)-k)%25] for c in t)
K={'A':lambda t:sh(t,2)[::-1],'B':lambda t:sh(t,1),'C':lambda t:sh(t,1)[::-1],'R':lambda t:t[::-1]}
u=lambda s:s.replace('v','u')
W=R=X=n9=0;T={}
print('no\tdate\tsignature\tcoded\tread\t%\texact\tnot exact')
rows=list(csv.DictReader(open('readings_nice_jean.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
for r in rows:
    a=r['coded_words_printed'].split();k=r['keys'];b=r['coded_words_read'].split();assert len(a)==len(b)==len(k)
    for x in a: assert fold(x) in fold(r['printed_text']),(r['no'],x)
    bad=[f'{x} not read' if y=='_' else f'{x} > {K[j](fold(x))} = {y}' for x,j,y in zip(a,k,b) if y=='_' or u(K[j](fold(x)))!=u(y)]
    rd=sum(y!='_' for y in b);ex=len(a)-len(bad);W+=len(a);R+=rd;X+=ex;n9+=rd/len(a)>=.9
    for j in k:T[j]=T.get(j,0)+1
    print(r['no'],r['date'],r['signature'],len(a),rd,round(100*rd/len(a)),ex,'; '.join(bad),sep='\t')
print(f'{len(rows)} notices, {W} coded words, {R} read ({100*R/W:.1f}%), {X} exact as printed ({100*X/W:.1f}%), {R-X} read as misprints, {W-R} not read; {n9} notices at 90% or more')
print('words by key:',dict(sorted(T.items())))
