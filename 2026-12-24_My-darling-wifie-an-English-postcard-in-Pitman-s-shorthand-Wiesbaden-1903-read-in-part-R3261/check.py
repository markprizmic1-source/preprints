import csv,collections
c=collections.defaultdict(collections.Counter); t=collections.defaultdict(list)
for r in csv.DictReader(open('outlines_R3261.tsv',encoding='utf8'),delimiter='\t'):
    c[r['card']][r['status']]+=1
    t[r['card'],r['line']].append({'read':'%s','doubtful':'[%s]','unread':'[...]%.0s'}[r['status']]%r['reading'])
for k,v in t.items(): print(*k,' '.join(v))
for k,v in c.items(): n=sum(v.values()); print(k,'groups',n,dict(v),'firm %.1f%%'%(100*v['read']/n),'with doubtful %.1f%%'%(100*(v['read']+v['doubtful'])/n))
