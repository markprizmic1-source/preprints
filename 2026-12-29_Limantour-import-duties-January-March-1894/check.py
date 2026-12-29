# Counts the words of Libro7.501 by status (python3 check.py)
import csv,collections
W=list(csv.DictReader(open('words.tsv',encoding='utf8'),delimiter='\t'))
n=collections.Counter(r['status'] for r in W)
print(len(W),'words:',dict(n)); code=[r for r in W if r['status']!='clear']
print('code words',len(code),'; read to a single value or a bounded figure:',len(W)-n['open'])
print(' '.join(r['value'] for r in W))
# January check: 1,000,000 + paque + palet against the published 1,339,290
for p in range(260000,341000,5000):
    pl=1339290-1000000-p
    if 31000<=pl<=35000: print('January fits: paque',p,'palet',pl)
