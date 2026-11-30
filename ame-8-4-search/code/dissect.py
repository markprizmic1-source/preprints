import numpy as np, pickle, itertools, glob, sys
n=6; r=2; Q=2**n
f=sorted(glob.glob(f'coup_{n}_{r}_*.pkl'))[0]; y=pickle.load(open(f,'rb'))
a=(y[:r*Q]+1j*y[r*Q:2*r*Q]).reshape(r,Q); b=(y[2*r*Q:3*r*Q]+1j*y[3*r*Q:]).reshape(r,Q)
M=a.T@b; M/=np.linalg.norm(M)
U,s,Vh=np.linalg.svd(M); print('A|B Schmidt coefficients^2:',np.round(s[:4]**2,6))
VA=U[:,:2]; VB=Vh[:2].conj().T     # code subspaces (a_0 = most significant qubit)
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); Pa=[I,X,Y,Z]
def op(s):
    O=np.array([[1]])
    for c in s: O=np.kron(O,Pa[c])
    return O
def code_distance_check(V,maxw):
    res={}
    for w in range(1,maxw+1):
        ok=True; worst=0
        for sup in itertools.combinations(range(n),w):
            for cs in itertools.product(range(1,4),repeat=w):
                s=[0]*n
                for q,c in zip(sup,cs): s[q]=c
                E=V.conj().T@op(s)@V          # 2x2
                dev=np.linalg.norm(E-np.trace(E)/2*np.eye(2)); worst=max(worst,dev)
        res[w]=worst
    return res
print('code A: max KL deviation by error weight',{k:round(v,4) for k,v in code_distance_check(VA,3).items()})
print('code B:',{k:round(v,4) for k,v in code_distance_check(VB,3).items()})
# single-code reduced states: are a-qubit marginals of psi maximally mixed on small sets?
