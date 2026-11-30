"""Partial-stabilizer search for AME(n,4) with ququart = qubit pair.
Paulis on 2n qubits encoded as (x,z) bitmasks. Pair weight = #pairs touched.
Given S (abelian, -I not in S, min pair weight >= h+1 where h=n/2), the code space has k=2n-r logical qubits.
psi in code space is AME iff <L>=0 for every logical class L hit by a Pauli of pair weight 1..h in N(S)."""
import numpy as np, itertools, sys, time
def pw(x,z,n):
    m=x|z; m=(m|(m>>1))&int('01'*n,2); 
    return np.array([bin(int(v)).count('1') for v in np.atleast_1d(m)]) if False else popcount((m))
def popcount(a):
    return np.bitwise_count(np.asarray(a,dtype=np.uint64)).astype(np.int64)
def pairmask(n): return np.uint64(int('01'*n,2))
def pweight(x,z,n):
    m=(x|z); m=(m|(m>>np.uint64(1)))&pairmask(n); return popcount(m)
def sym(x1,z1,x2,z2): return popcount((x1&z2)^(z1&x2))&1
def low_paulis(n,h):
    """all Paulis on 2n qubits with pair weight 1..h: arrays X,Z (uint64)"""
    Xs=[];Zs=[]
    loc=[(a,b) for a in range(4) for b in range(4) if (a,b)!=(0,0)]  # x bits (2), z bits (2) per pair
    for w in range(1,h+1):
        for pairs in itertools.combinations(range(n),w):
            for choice in itertools.product(range(15),repeat=w):
                x=0;z=0
                for p,c in zip(pairs,choice):
                    a,b=loc[c]; x|=a<<(2*p); z|=b<<(2*p)
                Xs.append(x);Zs.append(z)
    return np.array(Xs,dtype=np.uint64),np.array(Zs,dtype=np.uint64)

# ---------- F2 linear algebra on 4n-bit symplectic vectors (packed as python ints: x | z<<(2n)) ----------
def pack(x,z,nq): return int(x)|(int(z)<<nq)
def unpack(v,nq): m=(1<<nq)-1; return v&m, v>>nq
def sp(u,v,nq):
    ux,uz=unpack(u,nq); vx,vz=unpack(v,nq); return bin((ux&vz)^(uz&vx)).count('1')&1
def rref_insert(basis,v):
    """basis: dict pivot->vector (reduced). returns reduced v (0 if dependent)"""
    for p,b in basis.items():
        if v>>p &1: v^=b
    return v
def add_basis(basis,v):
    v=rref_insert(basis,v)
    if v==0: return False
    p=v.bit_length()-1
    for q in list(basis):
        if basis[q]>>p &1: basis[q]^=v
    basis[p]=v; return True
def span_elements(gens):
    els=[0]
    for g in gens: els=els+[e^g for e in els]
    return els
def centralizer_basis(gens,nq):
    """basis of {v : sp(v,g)=0 for all g} in F2^(2nq)"""
    dim=2*nq
    # constraint rows: for g=(gx,gz), sp(v,g)= v_x.g_z + v_z.g_x  -> row = (g_z | g_x<<nq)
    rows=[]
    for g in gens:
        gx,gz=unpack(g,nq); rows.append(gz|(gx<<nq))
    # nullspace of rows over F2
    piv={}
    R=[]
    for r in rows:
        for (pc,rv) in R:
            if r>>pc &1: r^=rv
        if r:
            pc=r.bit_length()-1
            R=[(p2, rv2^r if rv2>>pc &1 else rv2) for p2,rv2 in R]
            R.append((pc,r))
    pivots={pc for pc,_ in R}
    free=[c for c in range(dim) if c not in pivots]
    basis=[]
    for f in free:
        v=1<<f
        for pc,rv in R:
            # rv has pivot pc and possibly free bits; v_pc = sum over free bits of rv
            if (rv & v)>>f &1 and pc!=f: v|=1<<pc
        basis.append(v)
    for b in basis:
        for g in gens: assert sp(b,g,nq)==0
    return basis
def logical_symplectic_basis(gens,nq):
    """returns list of (Xbar,Zbar) pairs spanning N(S)/S symplectically"""
    N=centralizer_basis(gens,nq)
    Sb={}
    for g in gens: add_basis(Sb,g)
    L=[]
    cur=dict(Sb)
    for v in N:
        if add_basis(cur,v): L.append(v)
    # symplectic Gram-Schmidt on L (modulo S, S is isotropic and orthogonal to N so pairing is well-defined)
    pairs=[]
    L=list(L)
    while L:
        a=L.pop(0)
        j=next((i for i,b in enumerate(L) if sp(a,b,nq)),None)
        assert j is not None, "degenerate quotient"
        b=L.pop(j)
        newL=[]
        for c in L:
            # make c orthogonal to a and b
            if sp(c,b,nq): c^=a
            if sp(c,a,nq): c^=b
            newL.append(c)
        L=newL; pairs.append((a,b))
    return pairs
