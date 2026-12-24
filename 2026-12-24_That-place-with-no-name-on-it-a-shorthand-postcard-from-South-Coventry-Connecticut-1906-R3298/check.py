"""Recounts every count and date stated in paper.md. Usage: python3 check.py"""
import csv,collections,datetime,re
C='R3298'
R=list(csv.DictReader(open(C+'_outlines.tsv',encoding='utf8'),delimiter='\t'))
P=open('paper.md',encoding='utf8').read()
k=collections.Counter(r['status'] for r in R);n=len(R)
print(C,'outlines',n,dict(k),'firm %.1f%%'%(100*k['firm']/n),'with doubtful %.1f%%'%(100*(k['firm']+k['doubtful'])/n))
def ok(t,c): print('OK  ' if c else 'FAIL',t); assert c
ok('abstract counts',f"Of {n} outlines, {k['firm']} are read firmly, {k['doubtful']} are doubtful and {k['unread']} are not read" in P)
ok('total in section 4',f'The list of all {n} outlines' in P)
W={3:'three',5:'five',6:'six',7:'seven'}
ok('unread in words',f"{W[k['unread']]} outlines not read" in P)
ok('to is supplied','and get (to)' in [r['reading'] for r in R])
ok('number of lines',f"in {W[len({r['line'] for r in R})]} lines" in P)
ok('Table 1 has twelve entries',2*len(re.findall(r'^\| (?!Word)[^|]+\|[^|]+\|[^|]+\|[^|]+\|$',P,re.M))==12)
D=datetime.date
ok('24 Nov 1906 is a Saturday',D(1906,11,24).weekday()==5)
ok('last Thursday of Nov 1906 is the 29th',max(d for d in range(1,31) if D(1906,11,d).weekday()==3)==29)
