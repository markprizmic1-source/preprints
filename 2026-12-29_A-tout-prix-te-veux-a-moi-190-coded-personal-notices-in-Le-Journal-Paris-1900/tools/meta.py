import sys,json
from concurrent.futures import ThreadPoolExecutor as X
from probe import R,U
import pyarrow.parquet as pq
def go(k):
    for t in range(4):
        try:
            r=R(U%k);f=pq.ParquetFile(r);c=[f.metadata.row_group(0).column(i) for i in range(f.metadata.num_columns)][-1]
            T=f.read(columns=['file_id','title','date','character_count']).to_pylist()
            o=dict(k=k,n=r.n,rgs=f.metadata.num_row_groups,off=c.data_page_offset,dic=c.dictionary_page_offset,size=c.total_compressed_size,cc=[x['character_count'] for x in T],
              hits=[(i,x['file_id'],x['date']) for i,x in enumerate(T) if (x['title'] or '').strip().lower()=='le journal' and '1899'<=(x['date'] or '')<'1902'],
              alt=[(i,x['file_id'],x['title'],x['date']) for i,x in enumerate(T) if (x['title'] or '').strip().lower().startswith('le journal (') and '1899'<=(x['date'] or '')<'1902'])
            json.dump(o,open(f'meta/{k}.json','w'));return k
        except Exception as e: err=e
    print(k,err)
with X(12) as x: list(x.map(go,range(1,321)))
