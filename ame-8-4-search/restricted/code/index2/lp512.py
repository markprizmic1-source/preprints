import numpy as np
from scipy.optimize import linprog
from math import comb
n,q=8,4
def K(k,x): return sum((-1)**j*(q-1)**(k-j)*comb(x,j)*comb(n-x,k-j) for j in range(k+1))
N=512
# vars A1..A8 ; A0=1 ; sum A = N ; dual B_k = (1/N) sum_x A_x K_k(x) >=0, B1..B4 = 0
Aeq=[[1]*8]; beq=[N-1]
for k in range(1,5): Aeq.append([K(k,x) for x in range(1,9)]); beq.append(-K(k,0))
Aub=[]; bub=[]
for k in range(5,9): Aub.append([-K(k,x) for x in range(1,9)]); bub.append(K(k,0))
for obj in ([1,1,1,0,0,0,0,0],[-1,-1,-1,0,0,0,0,0]):
    r=linprog(obj,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*8)
    print(r.status, np.round(r.x,4), r.fun)
