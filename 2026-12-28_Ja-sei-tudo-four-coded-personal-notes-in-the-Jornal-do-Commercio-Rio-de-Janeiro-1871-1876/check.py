"""Decode each note from its key and compare the result with the reading in readings.tsv.
Notes 1-3: figures for vowels (1=a 2=e 3=i 4=o 5=u) and, in notes 1-2, 6=l.
Note 4: the plain letter is the one after the printed letter (z -> a)."""
import csv,re,unicodedata
def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha() and c.isascii())
def words(s): return [w for w in (fold(x) for x in s.split()) if w]
def dec(c,key):
    if key=='letter+1':
        a='abcdefghijklmnopqrstuvwxyz'
        return ''.join(a[(a.index(x)+1)%26] if x in a else x for x in c.lower())
    t=dict(zip('12345','aeiou'))
    if key=='vowels+l=6': t['6']='l'
    return ''.join(t.get(x,x) for x in c)
R=list(csv.DictReader(open('readings.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
W=0
for r in R:
    d=dec(r['cipher'],r['key']); dw=words(d); rw=words(r['portuguese'])
    assert len(dw)==len(rw),(r['id'],dw,rw)
    L=same=ex=0
    for a,b in zip(dw,rw):
        ex+=a==b
        if len(a)==len(b): L+=len(b); same+=sum(x==y for x,y in zip(a,b))
        else: L+=len(b); print('   different length:',a,'->',b)
    W+=len(rw)
    print(f"note {r['id']} {r['date']}: {len(rw)} words, {ex} decode exactly; letters {same}/{L} ({100*same/L:.1f}%)")
    print('   decoded:',d)
    if ex<len(rw): print('   repaired:',', '.join(f'{a}->{b}' for a,b in zip(dw,rw) if a!=b))
print('total words',W)
