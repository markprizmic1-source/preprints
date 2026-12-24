#!/usr/bin/env python3
"""Recounts every figure in the tables of the paper from readings.tsv, and compares the paper's text with it."""
import collections,re,os
rows=[l.rstrip('\n').split('\t') for l in open('readings.tsv',encoding='utf-8') if l.strip() and l[0]!='#']
small={'le','la','les',"l'",'de','du','des',"d'",'et','en','à','un','une','au','aux','à la','de la'}
pct=lambda a,b:f'{100*a/b:.1f}%'
tot=collections.Counter(); rl=[]
def line(name,k):
    n=k['S']+k['C']+k['U']; rd=k['S']+k['C']
    return f"| {name} | {n} | {k['S']} ({pct(k['S'],n)}) | {k['C']} | {k['U']} | {rd} ({pct(rd,n)}) |"
for c in ('1','3','4','5','6','7'):
    k=collections.Counter(r[6] for r in rows if r[0]==c); tot+=k; rl.append(line('no. '+c,k))
rl.append(line('all six',tot)); print('\n'.join(rl))
w=[r for r in rows if r[6]!='L' and r[5] not in small]
a,b=sum(r[6]!='U' for r in w),len(w)
print(f"longhand groups inside the text, not counted: {tot['L']}")
print(f'without small words: {a} of {b} ({pct(a,b)})')
assert all((r[5]=='')==(r[6]=='U') for r in rows)
if os.path.exists('paper.md'):
    p=open('paper.md',encoding='utf-8').read()
    miss=[x for x in rl if x not in p]
    print('table rows missing from paper.md:',miss or 'none')
    q=sum(p.count(f'[{r}?]') for r in set(r[5] for r in rows if r[6]=='C'))
    t=p.split('# 3. The text')[1].split('# 4.')[0]; t='\n'.join(l for l in t.split('\n') if l.startswith('> '))
    print('context marks in the printed text:',len(re.findall(r'\[[^\]…]+\?\]',t)),'of',tot['C'])
