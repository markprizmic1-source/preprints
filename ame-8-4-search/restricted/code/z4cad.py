import sys, time, pickle, itertools
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from phasesat2 import support_from_cols, blocks, build
codes=pickle.load(open('codes835.pkl','rb'))
lines=[]; seen=set()
for a in range(1,64):
    for b in range(a+1,64):
        L=tuple(sorted((a,b,a^b)))
        if L not in seen: seen.add(L); lines.append(L)
def xor_cl(vs, nxt):
    # encode XOR(vs)=0 with chain of aux vars, ternary xors
    cl=[]; acc=vs[0]
    for v in vs[1:-1]:
        a=nxt(); cl+= [[-a,acc,v],[-a,-acc,-v],[a,-acc,v],[a,acc,-v]]; acc=a
    v=vs[-1]; cl+= [[acc,-v],[-acc,v]]
    return cl
def mk(i, xor):
    cols=[(lines[li][0],lines[li][1]) for li in codes[i]]
    C=support_from_cols(cols,8); cl,B0,B1=build(C,8,False)
    if xor:
        top=[max(abs(l) for c in cl for l in c)]
        def nxt(): top[0]+=1; return top[0]
        bl,_=blocks(C,8)
        for B in bl:
            for r in range(1,4):
                cl+=xor_cl([B0[B[0][j]] for j in range(4)]+[B0[B[r][j]] for j in range(4)],nxt)
                cl+=xor_cl([B0[B[j][0]] for j in range(4)]+[B0[B[j][r]] for j in range(4)],nxt)
    return cl
if __name__=='__main__':
    xor=sys.argv[1]=='x'
    for i in map(int,sys.argv[2:]):
        t=time.time(); s=Cadical153(bootstrap_with=mk(i,xor)); r=s.solve()
        print('xor' if xor else 'plain',i,'SAT' if r else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
