import sys, pickle
from pysat.solvers import Cadical195
from phasesat2 import support_from_cols, build
i=int(sys.argv[1]); mode=sys.argv[2] if len(sys.argv)>2 else 'plain'
codes=pickle.load(open('codes835.pkl','rb'))
lines=[]; seen=set()
for a in range(1,64):
    for b in range(a+1,64):
        L=tuple(sorted((a,b,a^b)))
        if L not in seen: seen.add(L); lines.append(L)
cols=[(lines[li][0],lines[li][1]) for li in codes[i]]
if mode=='core':
    import coresat; cl,C,B0,B1=coresat.mk(i,keep=False)
else:
    C=support_from_cols(cols,8); cl,B0,B1=build(C,8,real=False)
    fixed=set(-c[0] for c in cl if len(c)==1)
    x1=next(x for x in C if B0[x] not in fixed); cl.append([-B0[x1],-B1[x1]])
s=Cadical195(bootstrap_with=cl); r=s.solve()
print('SAT' if r else 'UNSAT', flush=True)
if r: pickle.dump((i,s.get_model()),open(f'z4SAT_{i}.pkl','wb'))
