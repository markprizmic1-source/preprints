# Compares two transcriptions that use different names for the signs.
# usage: compare.py transcription_v1.txt blind_final.txt
# 1. each line is aligned (Needleman-Wunsch); 2. each blind type is matched to the type of ours it meets most often,
# and the alignment is repeated until it settles; 3. a pair agrees when the blind type's match is our type.
import sys,collections
def load(p):
    o={}
    for l in open(p,encoding='utf8'):
        if l[0]=='#' or not l.strip(): continue
        k,v=l.rstrip('\n').split('\t');o[int(k)]=[t for t in v.split() if not t.startswith('<')]
    return [o[k] for k in sorted(o)]
b=lambda t:t.rstrip('!?')
A,B=load(sys.argv[1]),load(sys.argv[2])
def align(x,y,s):
    n,m=len(x),len(y);g=-1.0
    D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==j==0: continue
            c=[]
            if i and j:c.append(D[i-1][j-1]+s(b(x[i-1]),b(y[j-1])))
            if i:c.append(D[i-1][j]+g)
            if j:c.append(D[i][j-1]+g)
            D[i][j]=max(c)
    i,j,o=n,m,[]
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-s(b(x[i-1]),b(y[j-1])))<1e-9: i-=1;j-=1;o.append((x[i],y[j]))
        elif i and abs(D[i][j]-D[i-1][j]-g)<1e-9: i-=1;o.append((x[i],None))
        else: j-=1;o.append((None,y[j]))
    return o[::-1]
M={};s=lambda p,q:0.0
for it in range(30):
    P=[align(x,y,s) for x,y in zip(A,B)]
    C=collections.defaultdict(collections.Counter)
    for l in P:
        for p,q in l:
            if p and q:C[b(q)][b(p)]+=1
    N={q:c.most_common(1)[0][0] for q,c in C.items()}
    if N==M:break
    M=N;s=lambda p,q,M=M:1.0 if M.get(q)==p else -0.6
ag=dis=oa=ob=0;ones=0;cb=collections.Counter(b(t) for l in B for t in l)
for k,l in enumerate(P,1):
    for i,(p,q) in enumerate(l,1):
        if p is None: ob+=1;print(f'line {k} pos {i}: only in blind: {q}')
        elif q is None: oa+=1;print(f'line {k} pos {i}: only in ours: {p}')
        elif M[b(q)]==b(p):
            ag+=1; ones+=cb[b(q)]==1
            if p[-1] in '!?' or q[-1] in '!?': print(f'line {k} pos {i}: agree, marked: {p} / {q}')
        else: dis+=1;print(f'line {k} pos {i}: DIFFER: {p} / {q} (usually {M[b(q)]})')
print('lines',len(A),len(B),'signs ours',sum(map(len,A)),'blind',sum(map(len,B)))
print('aligned',ag+dis,'agree',ag,'differ',dis,'only ours',oa,'only blind',ob)
print('of the agreements, blind types seen once (agree by construction):',ones)
inv=collections.defaultdict(list)
for q,p in M.items():inv[p].append(q)
for p,q in inv.items():
    if len(q)>1:print('our type',p,'is split by the blind reader into',q)
print('match',M)
read=[(p,q) for l in P for p,q in l if p and p[-1]!='?']
print('signs read in ours',len(read),'agree',sum(1 for p,q in read if q and M[b(q)]==b(p)))
