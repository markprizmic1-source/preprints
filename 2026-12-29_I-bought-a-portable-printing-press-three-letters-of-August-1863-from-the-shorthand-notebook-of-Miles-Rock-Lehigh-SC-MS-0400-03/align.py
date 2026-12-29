import re,difflib,collections
def load(f):
    o=collections.OrderedDict();k=None
    for l in open(f,encoding='utf-8'):
        l=l.strip();m=re.match(r'##\s*(\w+)',l)
        if m:k=m[1];o.setdefault(k,[]);continue
        if not l or not k or re.fullmatch(r'\[[^\]]*\]',l):continue
        l=re.sub(r'\[struck\]|\(Q\)',' ',l).replace('—',' ').replace('–',' ').replace('/',' ')
        for w in l.split():
            if re.search(r'\w|\?',w):o[k].append((w,'U' if not re.search(r'\w',w) else 'T' if '?' in w else 'F'))
    return o
def n(w):return re.sub(r"[^\w½]",'',w.lower())
def al(a,b):
    A,B=len(a),len(b);D=[[0]*(B+1) for _ in range(A+1)];C={}
    def s(x,y):
        p,q=n(x[0]),n(y[0])
        if p and p==q:return 0
        if (p,q) not in C:C[p,q]=.6+.5*(1-difflib.SequenceMatcher(None,p,q).ratio()) if p and q else .8
        return C[p,q]
    for i in range(A+1):
        for j in range(B+1):
            if i or j:
                c=[]
                if i:c.append(D[i-1][j]+.7)
                if j:c.append(D[i][j-1]+.7)
                if i and j:c.append(D[i-1][j-1]+s(a[i-1],b[j-1]))
                D[i][j]=min(c)
    i,j,o=A,B,[]
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-s(a[i-1],b[j-1]))<1e-9:o.append((a[i-1],b[j-1]));i-=1;j-=1
        elif i and abs(D[i][j]-D[i-1][j]-.7)<1e-9:o.append((a[i-1],None));i-=1
        else:o.append((None,b[j-1]));j-=1
    return o[::-1]
ok=lambda x,y:bool(x and y and x[1]!='U' and y[1]!='U' and n(x[0])==n(y[0]))
