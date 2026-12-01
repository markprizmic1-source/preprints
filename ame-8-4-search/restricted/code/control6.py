import random, time
import phasesat2 as P, coresat
from pysat.solvers import Cadical153
n=6; rng=random.Random(0)
for trial in range(2000):
    cols=[(rng.randrange(1,16),rng.randrange(1,16)) for _ in range(n)]
    if any(p==q for p,q in cols): continue
    if all(sum(1 for p,q in cols if (bin(m&p).count('1')&1) or (bin(m&q).count('1')&1))>=4 for m in range(1,16)): break
C=P.support_from_cols(cols,n)
cl,_,B0,B1=coresat.mk(None,keep=False,C=C,n=n)
s=Cadical153(bootstrap_with=cl); r=s.solve(); print('n=6 core-encoding SAT:',r)
if r: print('residual',P.verify(C,n,B0,B1,s.get_model()))
