"""Verify the 34-of-35 state: prints per-cut defects (256*Tr rho_S^2 - 1)."""
import numpy as np, itertools
T=np.load('ame84_best_34of35.npz')['psi']
for S in itertools.combinations(range(8),4):
    if 0 not in S: continue
    rest=tuple(i for i in range(8) if i not in S)
    M=T.transpose(S+rest).reshape(256,256); R=M@M.conj().T
    d=256*np.vdot(R,R).real-1
    if d>1e-8: print('cut',S,'defect',round(d,8))
print('total defect',sum(256*np.vdot(R:=(T.transpose(S+tuple(i for i in range(8) if i not in S)).reshape(256,256)@T.transpose(S+tuple(i for i in range(8) if i not in S)).reshape(256,256).conj().T),R).real-1 for S in itertools.combinations(range(8),4) if 0 in S))
