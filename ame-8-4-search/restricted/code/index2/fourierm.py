import pickle, sys, time, numpy as np
from ortools.sat.python import cp_model
MM=int(sys.argv[1]); sys.argv=[sys.argv[0],sys.argv[1]]+sys.argv[2:]
exec(open('deepholes.py').read().split('res=[]')[0])   # reuse defs: codes, elems, low, pc, gen_rows, nullspace
deep=pickle.load(open('deep_m'+str(MM)+'.pkl','rb'))
def span_basis(vs):
    basis=[]; 
    for v in vs:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    return basis
def coords(v,basis):
    # express v in basis (reduced echelon via greedy min trick requires consistent basis) -> brute small
    # build echelon with tracking
    return None
def solve_code(ci, tl=60):
    c=codes[ci]; Lb=nullspace(gen_rows(c)); k=len(Lb)
    syn=np.zeros(len(low),dtype=np.int64)
    for j,l in enumerate(Lb): syn|=pc[low & l]<<j
    hit=set(np.unique(syn).tolist()); Z=[s for s in range(1<<k) if s not in hit]
    w=len(span_basis(Z))
    # coordinates of each z in terms of independent basis: solve via Gaussian elimination on the basis set chosen from Z itself
    basis=[]
    for s in Z:
        if len(basis)==w: break
        if len(span_basis(basis+[s]))>len(basis): basis.append(s)
    # map: y in F2^w <-> functional; e(z): coefficients with z = sum e_k basis_k
    lut={}
    for e in range(1<<w):
        v=0
        for kk in range(w):
            if (e>>kk)&1: v^=basis[kk]
        lut[v]=e
    E=[lut[z] for z in Z]
    M=cp_model.CpModel(); N=1<<w; Q=N>>(7-MM)
    b=[M.NewBoolVar('') for _ in range(N)]
    a=[M.NewIntVar(-Q,Q,'') for _ in Z]
    par=[bin(i).count('1')&1 for i in range(1<<w)]
    for y in range(N):
        M.Add(Q+sum((ai if not par[e&y] else -ai) for ai,e in zip(a,E))==N*b[y])
    M.Add(sum(b)==Q)
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=1
    st=sv.Solve(M)
    return len(Z),w,sv.StatusName(st)
if __name__=='__main__':
    idx=[i for i,d in enumerate(deep) if d>=(1<<(7-MM))-1]
    lo,hi=int(sys.argv[2]),int(sys.argv[3])
    out=open('f%d_%d_%d.txt'%(MM,lo,hi),'w')
    t0=time.time()
    for i in idx[lo:hi]:
        r=solve_code(i,tl=120); out.write(f'{i} {r}\n'); out.flush()
        if r[2] not in ('INFEASIBLE',): print('!!',i,r,flush=True)
    print('done',lo,hi,f'{time.time()-t0:.0f}s')
