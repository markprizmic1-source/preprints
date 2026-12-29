import sys,json,os,time,requests,ctypes as C,re
import numpy as np
from concurrent.futures import ProcessPoolExecutor as X
from itertools import accumulate
from probe import U
from win import struct_,get
S_=C.CDLL('./sn.so');S_.dec.restype=C.c_long;S_.recs.restype=C.c_long
CAP=60_000_000
def decode(b):
    o=C.create_string_buffer(CAP+16);best=None
    for p in range(0,400):
        e=C.c_long();q=S_.dec(b,C.c_long(p),C.c_long(len(b)),o,C.c_long(CAP),C.byref(e))
        if q>0 and e.value>len(b)-100000:
            out=o.raw[65536:q]
            if best is None:best=out;return out
    return None
def records(out):
    M=4000;P=(C.c_long*M)();B=(C.c_long*M)();H=(C.c_long*M)()
    n=S_.recs(out,C.c_long(len(out)),P,B,H,C.c_long(M));return [(P[i],B[i],H[i]) for i in range(n)]
def go(k,years=('1900',)):
    d=json.load(open(f'meta/{k}.json'));hs=[h for h in d['hits'] if h[2][:4] in years]
    if not hs:return k,0,[]
    have=set()
    fn=f'out/{k}.jsonl'
    if os.path.exists(fn):have={json.loads(l)['row'] for l in open(fn)}
    s=requests.Session();u=U%k;cc=d['cc'];cum=[0]+list(accumulate(cc))
    pg=[];p=d['off'];r0=0
    while r0<len(cc):
        b=get(s,u,p,p+300);h,q=struct_(b,0);nv=h[5][1];pg.append((r0,r0+nv,p+q,h[3],h[2]));r0+=nv;p+=q+h[3]
    if d['off']>5_000_000 and pg[0][3]<1_000_000:
        st=p-d['size'];b=get(s,u,st,st+300);h,q=struct_(b,0);assert h[1]==2,h
        pg[0]=(pg[0][0],pg[0][1],st+q,h[3],h[2])
    n=0;miss=[]
    for i,id_,dt in hs:
        if i in have:continue
        r=[x for x in pg if x[0]<=i<x[1]][0];A,Z=r[2],r[2]+r[3];a0,a1=cum[r[0]],cum[r[1]];ratio=r[3]/(a1-a0)
        c=A+int((cum[i]-a0+cc[i]/2)*ratio);half=3_000_000;t=None;log=[]
        for tr in range(8):
            a=max(A,c-half);z=min(Z-1,c+half);out=decode(get(s,u,a,z))
            if out is None:log.append('nodec');half+=700_000;continue
            rec=records(out);lens=[x[2] for x in rec]
            f=[x for x in rec if x[2]==cc[i]]
            if f:
                x=f[0];t=out[x[0]+4:x[0]+4+x[1]].decode('utf8','replace');break
            # locate by run of 3 lengths
            loc=None
            for j in range(len(lens)-2):
                tri=lens[j:j+3]
                for m in range(r[0],r[1]-2):
                    if cc[m]==tri[0] and cc[m+1]==tri[1] and cc[m+2]==tri[2]:loc=(m,a+int(rec[j][0]/len(out)*(z-a)));break
                if loc:break
            log.append((len(rec),loc and loc[0]-i))
            if loc: c=loc[1]+int((cum[i]-cum[loc[0]]+cc[i]/2)*ratio);half=min(half+500_000,5_000_000)
            else:half+=1_500_000
        if t:
            n+=1
            with open(fn,'a') as o:o.write(json.dumps(dict(id=id_,date=dt[:10],k=k,row=i,text=t))+'\n')
        else:miss.append((i,id_,dt,log))
    return k,n,miss
def g(a):
    try:return go(*a)
    except Exception as e:return a[0],-1,[repr(e)]
if __name__=='__main__':
    ys=tuple(sys.argv[1].split(','));ks=range(1,321) if len(sys.argv)<3 else map(int,sys.argv[2].split(','))
    with X(1) as x:
        for r in x.map(g,[(k,ys) for k in ks]):
            if r[1] or r[2]:print(*r,flush=True)
