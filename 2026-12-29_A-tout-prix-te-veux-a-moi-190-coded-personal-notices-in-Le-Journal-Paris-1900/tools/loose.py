import sys;M=sys.argv[1];sys.argv=['x','1900']
import coded as C,colx,re,html
from cand_lib import ls
seen=set()
for r in sorted(C.R.values(),key=lambda r:r['date']):
    if not r['date'].startswith(M):continue
    iv,_=colx.region(r['text'])
    for a,z in iv:
        p=a
        for l in r['text'][a:z].split('\n'):
            L=html.unescape(l);q=p;p+=len(l)+1
            bad=[w for w in re.findall(r"\b[a-zà-ü]{4,}\b",L) if C.bad(re.sub('[^a-z]','',C.fold(w)))>3 and C.voc.get(re.sub('[^a-z]','',C.fold(w))[::-1],0)<1]
            rv=[w for w in re.findall(r"\b[a-zà-ü]{4,}\b",L) if C.voc.get(C.fold(w),0)<3 and C.voc.get(C.fold(w)[::-1],0)>=30]
            if len(bad)>=1 or len(rv)>=2:print(r['date'],q,'|',L[:150],'|',bad[:4],rv[:4])
