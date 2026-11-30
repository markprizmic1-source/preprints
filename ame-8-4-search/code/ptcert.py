import numpy as np, pickle, itertools, sys
N=4**8
def load(f):
    e,x=pickle.load(open(f,'rb')); v=x[:N]+1j*x[N:]; return (v/np.linalg.norm(v)).reshape([4]*8)
def reduced(T,keep):
    rest=[p for p in range(8) if p not in keep]; M=T.transpose(list(keep)+rest).reshape(4**len(keep),-1); return M@M.conj().T
def pt_mags(R,k,B):   # R on k parties, partial transpose on index subset B (positions within keep)
    R=R.reshape([4]*(2*k)); perm=list(range(2*k))
    for b in B: perm[b],perm[k+b]=perm[k+b],perm[b]
    ev=np.linalg.eigvalsh(R.transpose(perm).reshape(4**k,4**k))
    a=np.abs(ev)*4**k; mags=np.unique(np.round(a[a>1e-3*a.max()],4))
    return mags
f=sys.argv[1]; T=load(f); rng=np.random.default_rng(0); found=0
tests=0
for k in (4,5,6):
    for keep in itertools.combinations(range(8),k):
        for bsz in range(1,k//2+1):
            for B in itertools.combinations(range(k),bsz):
                if rng.random()>(0.004 if k==6 else 0.03 if k==5 else 0.3): continue
                tests+=1; m=pt_mags(reduced(T,keep),k,B)
                if len(m)>1:
                    found+=1
                    if found<=3: print(f"NON-UNIFORM PT magnitudes: parties {keep}, transpose {[keep[b] for b in B]}: |eig|*D = {m}",flush=True)
print(f,'tests',tests,'non-uniform cases',found)
