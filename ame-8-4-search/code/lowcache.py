import numpy as np, time, sys
from pstab import low_paulis
n=int(sys.argv[1]); t=time.time(); X,Z=low_paulis(n,n//2); np.save(f'low{n}_X.npy',X); np.save(f'low{n}_Z.npy',Z); print(len(X),time.time()-t)
