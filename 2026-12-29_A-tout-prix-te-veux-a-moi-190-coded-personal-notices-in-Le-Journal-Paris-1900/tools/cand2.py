import sys;MON=sys.argv[1];sys.argv=['x','1900']
import coded as C,re,csv,html,json,colx
rev=[]
A='/home/claude/dl/cs/research/audit_2026-12-13_french_shifts/'
listed={}
for r in csv.DictReader(open(A+'review.tsv'),delimiter='\t'):
    ark=r['url'].split('/')[-1];m=re.search(r'\[(\d+):(\d+)\]',r['source_slice']);listed.setdefault(ark,[]).append((int(m[1]),int(m[2]),r['original_id']))
for f in('bg7.tsv','substitutions.tsv','transpositions.tsv'):
    for r in csv.DictReader(open(A+f),delimiter='\t'):
        u=(r.get('source') or r.get('url') or r.get('ark')).split('/')[-1]
        if r.get('start'):listed.setdefault(u,[]).append((int(r['start']),int(r['end']),(r.get('original_id') or r.get('id'))+'*'))
auto={}
MIX=re.compile(r"\b(?=\w*[a-z])(?=\w*\d)[a-z0-9]{4,}\b");NUM=re.compile(r"(?:\b\d{1,2}\b[\s.,;:\-]{1,3}){6,}\d{1,2}")
def ls(l):
    let=len(re.findall(r"[^\W\d_]",l))
    if let<6:return 0,0
    s=0;k=0
    for w in re.findall(r"[^\W\d_]+",l):
        f=re.sub('[^a-z]','',C.fold(w))
        if len(f)<3:continue
        b=C.bad(f)
        if len(f)>=4 and C.voc[f]<3 and C.voc[f[::-1]]>=20:b=max(b,4)
        if w.isupper():b=min(b,1)
        if w[0].isupper() and w[1:].islower():b-=1.5
        s+=max(b,-3);k+=b>1.5
    return s,k
tot=new=0;out=[]
for r in sorted(C.R.values(),key=lambda r:r['date']):
    if not r['date'].startswith(MON):continue
    iv,_=colx.region(r['text'])
    if not iv:continue
    L=[]
    for off,z in iv:
        p=off;L.append((off,off,'----'))
        for l in r['text'][off:z].split('\n'):
            L.append((p,p+len(l),html.unescape(l)));p+=len(l)+1
    hit=[]
    for a,b,l in L:
        s,k=ls(l);hit.append((s>=5 and k>=2) or (s>=6.5) or len(MIX.findall(l))>=2 or bool(NUM.search(l)))
    g=[];i=0
    while i<len(L):
        if hit[i]:
            j=i
            while j+1<len(L) and (hit[j+1] or (j+2<len(L) and hit[j+2])):j+=1
            g.append((i,j));i=j+1
        else:i+=1
    out.append(f"## {r['date']} {r['id']}")
    for i,j in g:
        a,b=L[i][0],L[j][1];ov=[x[2] for x in listed.get(r['id'],[]) if x[0]<b and x[1]>a]
        out.append(f"{a}{' ['+','.join(ov)+']' if ov else ''} "+' | '.join(x[2] for x in L[max(0,i-(0 if i==0 else 1)):j+2]))
print('\n'.join(out))
