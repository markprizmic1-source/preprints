# Counts the words of the two cables by status (python3 check.py)
import csv,collections
R=list(csv.DictReader(open('words.tsv',encoding='utf8'),delimiter='\t'))
for c in ['584','492']:
    W=[r for r in R if r['cable']==c]; n=collections.Counter(r['status'] for r in W)
    code=[r for r in W if r['status']!='clear']
    print(f"Libro7.{c}: {len(W)} words; {dict(n)}; code words {len(code)}, exact {n['exact']}, bracketed {n['bracketed']}")
    print('  ',' '.join(r['value'] for r in W))
