# Line-level finder of cipher notices. Letter statistics only; nothing is decoded.
import sys,re,csv,html
sys.argv=[sys.argv[0]]+sys.argv[1:]
import coded as C
YEAR=sys.argv[1]
def clean(l): return html.unescape(l)
def linescore(l):
    raw=re.findall(r"[^\s]+",l)
    sym=len(re.findall(r"[^\w\s.,;:!?'’\-()]",l)); let=len(re.findall(r"[^\W\d_]",l))
    if let<10 or sym>0.10*let: return None
    up=len(re.findall(r"[A-ZÀ-Þ]",l)); allcaps= up>0.8*let
    if up>0.30*let and not allcaps: return None
    toks=re.findall(r"[^\W\d_]+",l); s=0;n=0;mx=0;k=0
    for w in toks:
        f=re.sub('[^a-z]','',C.fold(w))
        if len(f)<3: continue
        b=C.bad(f); s+=b; n+=len(f); k+= b>1
        mx=max(mx,b)
    return s,n,k,let
MIX=re.compile(r"\b(?=\w*[a-z])(?=\w*\d)[a-z0-9]{4,}\b")
rows=[];cols=0;issues=0
for r in sorted(C.R.values(),key=lambda r:(r['date'],r['id'])):
    if r['date'][:4]!=YEAR: continue
    issues+=1
    ms=[m for m in C.HEAD.finditer(r['text'])]
    if not ms: continue
    c=C.col(r['text'])
    if not c: continue
    cols+=1
    off,seg=c; pos=0; cur=None
    for l in seg.split('\n'):
        a=off+pos; pos+=len(l)+1; L=clean(l)
        q=linescore(L); mix=len(MIX.findall(L)); num=C.NUM.search(L)
        hit=None
        if q and q[1]>=8 and q[0]>=4 and q[2]>=2 : hit='L'
        elif q and q[1]>=8 and q[0]>=9: hit='L'
        if mix>=3: hit='M'
        if num: hit='N'
        if hit:
            s=q[0] if q else 0
            if cur and a-cur[3]<=2: cur[3]=a+len(l);cur[4]+=s;cur[5]+=hit;cur[6]+=' | '+L
            else:
                if cur: rows.append(cur)
                cur=[r['id'],r['date'],a,a+len(l),s,hit,L]
        elif cur and a-cur[3]>2: rows.append(cur);cur=None
    if cur: rows.append(cur)
rows=[x for x in rows if x[4]>=8 or 'M' in x[5] or 'N' in x[5]]
if __name__=='__main__':
    w=csv.writer(open(f'cand_{YEAR}.tsv','w'),delimiter='\t');w.writerows([[*x[:4],round(x[4],1),*x[5:]] for x in rows])
    print(YEAR,'issues',issues,'with column',cols,'candidate notices',len(rows),'chars',sum(len(x[6]) for x in rows),'issues hit',len({x[0] for x in rows}))
