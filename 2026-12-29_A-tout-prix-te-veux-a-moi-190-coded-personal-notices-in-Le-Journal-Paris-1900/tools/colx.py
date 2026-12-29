import re,coded as C
K=re.compile(r"amiti[eé]s|baisers?\b|\blettres?\b|\blet\.|\bPens[eé]|\bpense|\bbur(?:eau)?\b\.?|T'|\bt'|\bjnal|\bEcri[sv]|\bAttend|\bAmit\.|\btouj|\bimposs|\brépond|\bRep\.|\btend",re.I)
def region(t):
    p=[m.start() for m in K.finditer(t) if m.start()>len(t)*.45]
    W=1500;blocks={}
    for x in p:blocks[x//W]=blocks.get(x//W,0)+1
    hot=sorted(b for b,n in blocks.items() if n>=14)
    out=[]
    for b in hot:
        if out and b-out[-1][1]<=2:out[-1][1]=b
        else:out.append([b,b])
    iv=[(max(0,(a-1)*W),(b+2)*W) for a,b in out]
    c=C.col(t)
    if c and iv and not any(a<c[0]+len(c[1]) and z>c[0] for a,z in iv):pass
    if c:iv.append((c[0],c[0]+len(c[1])))
    iv.sort();m=[]
    for a,z in iv:
        if m and a<=m[-1][1]:m[-1][1]=max(z,m[-1][1])
        else:m.append([a,z])
    return m,[ (b,blocks[b]) for b in hot]
if __name__=='__main__':
    for r in sorted(C.R.values(),key=lambda r:r['date']):
        if '1900'<=r['date']<'1901':
            m,h=region(r['text']);c=C.col(r['text']);print(r['date'],[(a,z) for a,z in m],c and (c[0],c[0]+len(c[1])))
