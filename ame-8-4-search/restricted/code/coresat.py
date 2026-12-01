import sys, time, pickle, itertools, os, threading
import numpy as np
from pysat.solvers import Cadical195
import phasesat2 as P
codes=pickle.load(open('codes835.pkl','rb'))
lines=[]; seen=set()
for a in range(1,64):
    for b in range(a+1,64):
        L=tuple(sorted((a,b,a^b)))
        if L not in seen: seen.add(L); lines.append(L)
CORES=[]
for t in itertools.product(range(4),repeat=9):
    K=np.zeros((4,4),int); K[1:,1:]=np.array(t).reshape(3,3)
    if np.allclose((1j**K)@(1j**K).conj().T,4*np.eye(4)): CORES.append(t)
def hb(a,b,c,d):  # bit1 of (a-b-c+d) mod 4
    return (((a-b-c+d)%4)>>1)&1
def mk(i, keep=True, conj=True, C=None, n=8):
    if C is None:
        cols=[(lines[li][0],lines[li][1]) for li in codes[i]]
        C=P.support_from_cols(cols,8)
    cl,B0,B1=P.build(C,n,False)
    if not keep:
        cl=[c for c in cl if len(c)!=8]
    top=[max(abs(l) for c in cl for l in c)]
    def nv(): top[0]+=1; return top[0]
    def xorv(vs):  # returns var equal to xor of vs
        acc=vs[0]
        for v in vs[1:]:
            a=nv(); cl.extend([[-a,acc,v],[-a,-acc,-v],[a,-acc,v],[a,acc,-v]]); acc=a
        return acc
    bl,_=P.blocks(C,n)
    for B in bl:
        Dlo={}; Dhi={}
        for r in range(1,4):
            for c in range(1,4):
                pts=[B[r][c],B[r][0],B[0][c],B[0][0]]
                b0=[B0[x] for x in pts]; b1=[B1[x] for x in pts]
                lo=xorv(b0)
                h=nv()
                for s in itertools.product([0,1],repeat=4):
                    v=hb(*s); cl.append([(-b0[j] if s[j] else b0[j]) for j in range(4)]+[(h if v else -h)])
                hi=xorv(b1+[h])
                Dlo[r,c]=lo; Dhi[r,c]=hi
        sels=[nv() for _ in CORES]
        cl.append(sels)
        for sv,t in zip(sels,CORES):
            for idx,(r,c) in enumerate(itertools.product(range(1,4),repeat=2)):
                val=t[idx]
                cl.append([-sv,(Dlo[r,c] if val&1 else -Dlo[r,c])])
                cl.append([-sv,(Dhi[r,c] if val>>1 else -Dhi[r,c])])
    if conj:
        fixed=set(-c[0] for c in cl if len(c)==1)
        x1=next(x for x in C if B0[x] not in fixed); cl.append([-B0[x1],-B1[x1]])
    return cl,C,B0,B1
if __name__=='__main__':
    keep=sys.argv[1]=='k'; TL=float(sys.argv[2])
    for i in map(int,sys.argv[3:]):
        cl,C,B0,B1=mk(i,keep); t=time.time(); s=Cadical195(bootstrap_with=cl)
        tm=threading.Timer(TL,lambda: s.interrupt()); tm.start(); r=s.solve_limited(expect_interrupt=True); tm.cancel()
        print('keep' if keep else 'core',i,{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r],f'{time.time()-t:.1f}s',len(cl),flush=True)
