import sys,math,subprocess,itertools,functools
import networkx as nx
import numpy as np
plp=list(map(float,open('pairlp.txt').read().split()))
lm=np.fromfile('lm4.bin',dtype=np.float32)
A4="абвгдежзиклмнопрстуфхцчшщыьэюя"; idx={c:i for i,c in enumerate(A4)}
L1=lm[:30]; L2=lm[30:930].reshape(30,30)
ctf=sys.argv[1]; W=int(sys.argv[2]); pats=[l.split()[1] for l in open(sys.argv[3])][:int(sys.argv[4]) if len(sys.argv)>4 else 50]
lines=open(ctf).read().split('\n'); ct=lines[0]; ptab=lines[1].split()
pt=[[int(x) for x in t.split(',')] if t!='-1' else [] for t in ptab]
N=len(ct);Q,R=divmod(N,W)
def S(a,b):
    v=0
    for x,y in zip(a,b):
        if x=='?' or y=='?': continue
        v+=plp[int(x+y)]
    return v
def given(order):
    out=subprocess.run(['./sa4',ctf,'0','0','0','0','0',','.join(map(str,order))],capture_output=True,text=True).stdout
    return float(out.split()[-1])
res=[]
for pat in pats:
    segs=[];m=0
    for j,ch in enumerate(pat):
        l=int(ch); st=j*Q+m; segs.append(ct[st:st+Q+l]); m+=l
    longs=[j for j in range(W) if pat[j]=='1']; shorts=[j for j in range(W) if pat[j]=='0']
    units=[]
    for grp in (longs,shorts):
        G=nx.Graph()
        for a,b in itertools.combinations(grp,2):
            s1,s2=S(segs[a],segs[b]),S(segs[b],segs[a])
            G.add_edge(a,b,weight=max(s1,s2)+1000,dir=(a,b) if s1>=s2 else (b,a))
        M=nx.max_weight_matching(G,maxcardinality=True)
        units.append([G[a][b]['dir'] for a,b in M])
    LU,SU=units
    # unit letter strings per row: pair (seg[a][r],seg[b][r]) -> letters
    def ulet(u):
        a,b=u; out=[]
        for x,y in zip(segs[a],segs[b]):
            out.append(pt[int(x+y)] if '?' not in x+y else [])
        return out
    UL=[ulet(u) for u in LU+SU]; nU=len(UL); nL=len(LU)
    def trans(i,j):
        v=0
        for r in range(min(len(UL[i]),len(UL[j]))):
            a,b=UL[i][r],UL[j][r]
            if a and b: v+=L2[a[-1],b[0]]-L1[b[0]]
        return v
    T=[[trans(i,j) if i!=j else -1e9 for j in range(nU)] for i in range(nU)]
    # DP Hamiltonian path; long units must fill first nL positions
    @functools.lru_cache(None)
    def dp(mask,last):
        cnt=bin(mask).count('1')
        if cnt==nU: return 0.0,()
        best=(-1e18,())
        cand=range(nL) if cnt<nL else range(nL,nU)
        for j in cand:
            if mask>>j&1: continue
            v,path=dp(mask|1<<j,j); v+=T[last][j]
            if v>best[0]: best=(v,(j,)+path)
        return best
    bestp=(-1e18,None)
    for s0 in range(nL if nL else nU):
        v,p=dp(1<<s0,s0)
        if v>bestp[0]: bestp=(v,(s0,)+p)
    dp.cache_clear()
    seq=[ (LU+SU)[k] for k in bestp[1]]
    col={}
    for k,(a,b) in enumerate(seq): col[a]=2*k; col[b]=2*k+1
    order=[col[j] for j in range(W)]
    if sorted(order)!=list(range(W)): continue
    from polish import polish,to_order
    sc,useq=polish(ctf,seq,W,nL)
    res.append((sc,pat,to_order(useq,W)))
res.sort(reverse=True)
for r in res[:5]: print('%.4f'%r[0],r[1],','.join(map(str,r[2])))
