import numpy as np
from pstab import unpack
from ame import perms, residual
def apply_pauli(v,x,z,nq):
    N=2**nq; idx=np.arange(N,dtype=np.int64)
    c=bin(x&z).count('1')
    src=idx^x
    sgn=1-2*(np.vectorize(lambda t: bin(t).count('1')&1)(src & z) if N<=4096 else popc_parity(src&z))
    return (1j**c)*sgn*v[src]
def popc_parity(a):
    a=a.copy(); p=np.zeros_like(a)
    while a.any(): p^=a&1; a>>=1
    return p
def project(v,P,nq):
    x,z=unpack(P,nq); return 0.5*(v+apply_pauli(v,x,z,nq))
def full_state(gens,pairs,phi,n,rng=None):
    nq=2*n; N=2**nq
    if rng is None: rng=np.random.default_rng(0)
    v=rng.standard_normal(N)+1j*rng.standard_normal(N)
    for g in gens: v=project(v,g,nq)
    for (Xb,Zb) in pairs: v=project(v,Zb,nq)
    v/=np.linalg.norm(v)
    k=len(pairs); psi=np.zeros(N,dtype=complex)
    for i in range(2**k):
        w=v
        for j in range(k):
            if i>>j &1:
                x,z=unpack(pairs[j][0],nq); w=apply_pauli(w,x,z,nq)
        psi+=phi[i]*w
    psi/=np.linalg.norm(psi)
    # to ququart tensor: qubit q is bit q; ququart p value = b_{2p} + 2 b_{2p+1}
    T=psi.reshape([2]*nq)          # axis t corresponds to qubit nq-1-t
    T=T.transpose(list(range(nq))[::-1])   # now axis q = qubit q
    order=[]
    for p in range(n): order+= [2*p+1,2*p]   # most significant first within ququart
    T=T.transpose(order).reshape([4]*n)
    return T
def ame_residual(T,n): return residual(T,4,n,perms(n))
