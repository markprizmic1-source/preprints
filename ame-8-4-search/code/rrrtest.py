import sys,time,numpy as np
from rrr import rrr
n,d,iters=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); betas=[float(b) for b in sys.argv[4].split(',')]; trials=int(sys.argv[5])
for beta in betas:
    t=time.time(); res=[]
    for s in range(trials):
        e,_=rrr(n,d,s,iters,beta,report=200); res.append(e)
    print(f"AME({n},{d}) beta={beta}: {sum(r<1e-8 for r in res)}/{trials} solved; floors {np.round(sorted(res),3)}; {time.time()-t:.0f}s",flush=True)
