"""Recounts every count and date stated in paper.md. Usage: python3 check.py"""
import csv,collections,datetime,re
C='R3260'
R=list(csv.DictReader(open(C+'_outlines.tsv',encoding='utf8'),delimiter='\t'))
P=open('paper.md',encoding='utf8').read()
k=collections.Counter(r['status'] for r in R);n=len(R)
print(C,'outlines',n,dict(k),'firm %.1f%%'%(100*k['firm']/n),'with doubtful %.1f%%'%(100*(k['firm']+k['doubtful'])/n))
def ok(t,c): print('OK  ' if c else 'FAIL',t); assert c
ok('abstract counts',f"Of {n} outlines, {k['firm']} are read firmly, {k['doubtful']} are doubtful and {k['unread']} are not read" in P)
ok('total in section 4',f'The list of all {n} outlines' in P)
W={5:'five',6:'six',7:'seven'}
ok('unread in words',f"{W[k['unread']]} outlines not read" in P)
ok('number of lines',f"in {W[len({r['line'] for r in R})]} lines" in P)
D=datetime.date
ok('3 Oct 1939 is a Tuesday',D(1939,10,3).weekday()==1)
m=[r['reading'] for r in R if 'name mark' in r['outline']]
ok('name marks: Charlie twice, Sunday, Supreme Court, closing name',sorted(m)==['Charlie','Charlie','M...','Sunday','Supreme Court'])
