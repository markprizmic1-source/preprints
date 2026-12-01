import sys, time, pickle, os, itertools
from pysat.solvers import Cadical195
from phasesat2 import support_from_cols, build, verify
lines=[]; seen=set()
for a in range(1,64):
    for b in range(a+1,64):
        L=tuple(sorted((a,b,a^b)))
        if L not in seen: seen.add(L); lines.append(L)
codes=pickle.load(open('codes835.pkl','rb'))
par,budget=int(sys.argv[1]),float(sys.argv[2]); MODE=sys.argv[3]; prog=f'prog835_{MODE}_{par}.txt'
start=int(open(prog).read()) if os.path.exists(prog) else par
t0=time.time(); i=start; cnt=0
while i<len(codes) and time.time()-t0<budget:
    cols=[(lines[li][0],lines[li][1]) for li in codes[i]]
    if MODE=='z4c':
        import coresat; cl,C,B0,B1=coresat.mk(i,keep=False)
    else:
        C=support_from_cols(cols,8); cl,B0,B1=build(C,8,real=(MODE=='real'))
    if MODE=='z4':
        fixed=set(-c[0] for c in cl if len(c)==1)
        x1=next(x for x in C if B0[x] not in fixed)
        cl.append([-B0[x1],-B1[x1]])  # complex-conjugation symmetry breaking
    s=Cadical195(bootstrap_with=cl)
    TL=float(os.environ.get('TL','1e9'))
    import threading
    tm=threading.Timer(TL, lambda: s.interrupt()); tm.start()
    r=s.solve_limited(expect_interrupt=True); tm.cancel()
    if r is None:
        open(f'timeout835_{MODE}.txt','a').write(f'{i}\n'); print(f'code {i}: timeout {TL}s',flush=True)
    if r:
        res=verify(C,8,B0,B1,s.get_model()); print(f'!!! code {i}: SAT, AME residual {res}',flush=True)
        pickle.dump((codes[i],s.get_model()),open(f'sat_{MODE}_{i}.pkl','wb'))
        open('SAT_FOUND.txt','a').write(f'{MODE} {i} {res}\n')
    s.delete(); i+=2; cnt+=1
    open(prog,'w').write(str(i))
print(f'par {par}: processed {cnt} codes, next index {i}, {time.time()-t0:.0f}s',flush=True)
