import sys,json,re,struct,cramjam,os,time,requests
from concurrent.futures import ProcessPoolExecutor as X
from itertools import accumulate
from probe import U
def vi(b,p):
    r=s=0
    while 1:
        c=b[p];p+=1;r|=(c&127)<<s;s+=7
        if c<128:return r,p
def zz(b,p):
    r,p=vi(b,p);return (r>>1)^-(r&1),p
def skip(b,p,t):
    if t in(1,2):return p
    if t==3:return p+1
    if t in(4,5,6):return vi(b,p)[1]
    if t==7:return p+8
    if t==8:
        n,p=vi(b,p);return p+n
    if t in(9,10):
        h=b[p];p+=1;n=h>>4
        if n==15:n,p=vi(b,p)
        for _ in range(n):p=skip(b,p,h&15)
        return p
    if t==12:return struct_(b,p)[1]
    raise ValueError
def struct_(b,p,d=0):
    out={};f=0
    while 1:
        h=b[p];p+=1
        if h==0:return out,p
        t=h&15
        if h>>4:f+=h>>4
        else:f,p=zz(b,p)
        if t in(4,5,6):out[f],p=zz(b,p)
        elif t==12:out[f],p=struct_(b,p,d+1)
        elif t in(1,2):out[f]=t==1
        else:p=skip(b,p,t)
def pages(b):
    i=0
    pat=re.compile(rb'\x15[\x00\x04\x06]\x15')
    while 1:
        m=pat.search(b,i)
        if not m:return
        p=m.start()
        try:
            h,q=struct_(b,p)
            if h.get(1) in(0,2,3) and 1000<h[3]<6e7 and h[2]<2e8 and (5 in h or 8 in h or 7 in h):
                if q+h[3]>len(b):
                    i=p+1;continue
                raw=bytes(cramjam.snappy.decompress_raw(b[q:q+h[3]])) if h[1]!=3 else None
                if raw is not None and len(raw)==h[2]:
                    yield p,h,raw;i=q+h[3];continue
        except Exception:pass
        i=p+1
def vals(h,raw):
    if h[1]==0 and h[5].get(2)==0: # PLAIN
        n=struct.unpack('<I',raw[:4])[0];p=4+n if n<2000 else 0
    elif h[1]==2:p=0
    else:return
    while p+4<=len(raw):
        n=struct.unpack('<I',raw[p:p+4])[0];p+=4
        yield raw[p:p+n];p+=n
def get(s,u,a,z):
    for t in range(6):
        try:
            r=s.get(u,headers={'Range':f'bytes={a}-{z}'},timeout=180)
            if r.status_code==206:return r.content
        except Exception:pass
        time.sleep(20)
    raise IOError
def go(k):
    d=json.load(open(f'meta/{k}.json'))
    if not d['hits']or os.path.exists(f'out/{k}.jsonl'):return k,0,[]
    cc=d['cc'];cum=[0]+list(accumulate(cc));where={}
    for i,c in enumerate(cc):where.setdefault(c,[]).append(i)
    base=d['dic'] or d['off'];S=d['size'];s=requests.Session();u=U%k;done=[];miss=[]
    for i,id_,dt in d['hits']:
        c=base+int(S*(cum[i]+cc[i]/2)/cum[-1]);half=int(2.5e6);ok=None
        for tr in range(7):
            a=max(base,c-half);z=min(base+S-1,c+half);b=get(s,u,a,z);mp=[]
            for p,h,raw in pages(b):
                for v in vals(h,raw):
                    try:t=v.decode()
                    except:continue
                    L=len(t);w=where.get(L)
                    if L==cc[i] and i in w:
                        if len(w)==1 or re.search(r'JOURNAL',t[:3000]):ok=t
                    if w and len(w)==1:mp.append((w[0],a+p))
                if ok:break
            if ok:break
            if mp:
                j,pos=min(mp,key=lambda x:abs(x[0]-i))
                c2=pos+int(S*(cum[i]-cum[j])/cum[-1])
                half=int(half*1.6) if abs(c2-c)<5e5 else half
                c=c2
            else:half*=2
        if ok:done.append(dict(id=id_,date=dt[:10],k=k,row=i,text=ok))
        else:miss.append((i,id_,dt))
    with open(f'out/{k}.part','w') as o:
        for r in done:o.write(json.dumps(r)+'\n')
    os.rename(f'out/{k}.part',f'out/{k}.jsonl');return k,len(done),miss
if __name__=='__main__':
    ks=range(1,321) if len(sys.argv)<2 else map(int,sys.argv[1].split(','))
    with X(6) as x:
        for r in x.map(go,ks):
            print(*r,flush=True)
