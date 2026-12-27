import pyarrow.parquet as pq,pyarrow.compute as pc,pyarrow as pa,sys,os,json
src,k=sys.argv[1:3]
f=pq.ParquetFile(src,memory_map=True)
m=f.read(columns=['file_id','title','date'])
with open(f'meta/{k}.tsv','w') as o:
    for i,t,d in zip(*[m[c].to_pylist() for c in('file_id','title','date')]): o.write(f"{i}\t{(t or '')[:80]}\t{d}\n".replace('\r',' '))
n=0
with open(f'out/{k}.jsonl.part','w') as o:
    for b in f.iter_batches(batch_size=200,columns=['file_id','title','date','complete_text']):
        for i,t in enumerate(b['title'].to_pylist()):
            if t and t.strip().lower()=='le journal':
                d=b['date'][i].as_py() or ''
                if '1892'<=d<'1905': o.write(json.dumps(dict(id=b['file_id'][i].as_py(),title=t[:80],date=d,text=b['complete_text'][i].as_py()))+'\n');n+=1
os.rename(f'out/{k}.jsonl.part',f'out/{k}.jsonl');print(k,n,flush=True)
