import pyarrow.parquet as pq,requests,io,time
U="https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/resolve/main/gallica_presse_%d.parquet"
class R(io.RawIOBase):
    def __init__(s,u):
        s.S=requests.Session();s.u=u;s.p=0;r=s.S.get(u,headers={'Range':'bytes=0-3'});s.n=int(r.headers['Content-Range'].split('/')[1]);s.got=0;s.final=r.url
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):
        s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def read(s,k=-1):
        if k<0:k=s.n-s.p
        if k==0:return b''
        for t in range(5):
            try:
                r=s.S.get(s.u,headers={'Range':f'bytes={s.p}-{s.p+k-1}'},timeout=120)
                if r.status_code==206:break
            except Exception as e: pass
            time.sleep(3)
        s.p+=len(r.content);s.got+=len(r.content);return r.content
    def readinto(s,b):
        d=s.read(len(b));b[:len(d)]=d;return len(d)
if __name__=='__main__':
    t=time.time();r=R(U%1);f=pq.ParquetFile(r);m=f.metadata
    print(r.n,m.num_rows,m.num_row_groups,f.schema_arrow.names,time.time()-t)
    g=m.row_group(0)
    for i in range(g.num_columns):
        c=g.column(i);print(c.path_in_schema,c.total_compressed_size,c.has_offset_index,c.compression)
    t=time.time();T=f.read(columns=['file_id','title','date']);print(T.num_rows,r.got,time.time()-t)
