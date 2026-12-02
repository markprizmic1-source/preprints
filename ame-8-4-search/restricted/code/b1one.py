import sys, time, pickle
from pysat.solvers import Glucose4
import coresat
i=int(sys.argv[1])
cl,C,B0,B1=coresat.mk(i,keep=False,conj=False)
cl=cl+[[-B0[x]] for x in C]
s=Glucose4(bootstrap_with=cl); r=s.solve()
print('SAT' if r else 'UNSAT', flush=True)
if r: pickle.dump((i,s.get_model()),open(f'b1SAT_{i}.pkl','wb'))
