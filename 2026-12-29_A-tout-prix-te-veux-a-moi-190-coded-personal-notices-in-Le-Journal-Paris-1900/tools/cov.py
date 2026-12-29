import json,glob,datetime
ds={}
for f in glob.glob('out/*.jsonl'):
    for l in open(f):
        r=json.loads(l);ds.setdefault(r['date'],[]).append(r['id'])
for y in (1899,1900,1901):
    d=datetime.date(y,1,1);a=[str(d+datetime.timedelta(i)) for i in range(365)]
    print(y,sum(x in ds for x in a),[x for x in a if x not in ds][:70],[ (x,ds[x]) for x in a if len(ds.get(x,[]))>1])
