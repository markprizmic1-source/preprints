import sys,re;import coded as C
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
