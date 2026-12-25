import csv,sys,collections
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
L=sum(int(r['letters']) for r in rows); M=sum(int(r['matched']) for r in rows)
print('words',len(rows),'letters',L,'matched',M,'share %.1f%%'%(100*M/L))
by=collections.OrderedDict()
for r in rows:
    a=by.setdefault(r['line'],[0,0]); a[0]+=int(r['letters']); a[1]+=int(r['matched'])
for k,(l,m) in by.items(): print(k,m,'of',l,'%.0f%%'%(100*m/l))
full=sum(1 for r in rows if r['letters']==r['matched']); print('words fully matched',full,'of',len(rows))
live=[r for r in rows if r['line'] not in('C-1','C0','C10','C11')]
l=sum(int(r['letters']) for r in live); m=sum(int(r['matched']) for r in live)
print('unstruck lines C1-C9: %d of %d, %.1f%%'%(m,l,100*m/l))
last=[r for r in rows if r['line'] in('C10','C11')]
l=sum(int(r['letters']) for r in last); m=sum(int(r['matched']) for r in last)
print('struck lines C10-C11: %d of %d, %.0f%%'%(m,l,100*m/l))
