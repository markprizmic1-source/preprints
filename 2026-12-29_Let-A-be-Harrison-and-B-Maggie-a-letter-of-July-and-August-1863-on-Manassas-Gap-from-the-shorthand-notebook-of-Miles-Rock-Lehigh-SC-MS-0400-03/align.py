import re,difflib,collections,sys
def load(f):
    o=[]
    for l in open(f,encoding='utf-8'):
        l=l.strip()
        if l.startswith('##') or not l:continue
        if re.fullmatch(r'\[[^\]]*\]',l):continue
        l=l.replace('[struck]',' ').replace('—',' ').replace('/',' ')
        for w in l.split():
            if re.search(r'\w|\?',w):
                o.append((w,'U' if not re.search(r'\w',w) else 'T' if '?' in w else 'F'))
    return o
N={'youve':'youhave'}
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
if __name__=='__main__':
    a=load('reading_1_blind.txt');b=load('reading_2_blind.txt');P=al(a,b)
    ok=lambda x,y:bool(x and y and x[1]!='U' and y[1]!='U' and n(x[0])==n(y[0]))
    c=collections.Counter()
    for x,y in P:
        c['agree']+=ok(x,y)
        if x:c['B'+x[1]]+=1;c['B'+x[1]+'ok']+=ok(x,y)
        if y:c['C'+y[1]]+=1;c['C'+y[1]+'ok']+=ok(x,y)
        if x and y and x[1]==y[1]=='F':c['FF']+=1;c['FFok']+=ok(x,y)
    print(len(a),len(b),dict(c))
    ctx=[];run=[]
    def fl():
        global run
        if run:print(' ['+' '.join(ctx[-3:])+'] '+' '.join(x[0] if x else '-' for x,_ in run)+'  ||  '+' '.join(y[0] if y else '-' for _,y in run))
        for x,y in run:
            if x:ctx.append(x[0])
        run=[]
    for x,y in P:
        if ok(x,y):fl();ctx.append(x[0])
        else:run.append((x,y))
    fl()
