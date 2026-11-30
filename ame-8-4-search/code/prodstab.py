import numpy as np, pickle, sys, itertools
N=4**8
def load(f):
    e,x=pickle.load(open(f,'rb')); v=x[:N]+1j*x[N:]; return (v/np.linalg.norm(v)).reshape([4]*8)
def apply(T,u,p): return np.moveaxis(np.tensordot(u,T,axes=([1],[p])),0,p)
def find(T,support,rng,iters=60):
    us={}
    for p in support:
        Z=rng.standard_normal((4,4))+1j*rng.standard_normal((4,4)); V,_=np.linalg.qr(Z); us[p]=V@np.diag([1,1,-1,-1])@V.conj().T
    for it in range(iters):
        for p in support:
            phi=T
            for q in support:
                if q!=p: phi=apply(phi,us[q],q)
            A=np.moveaxis(T,p,0).reshape(4,-1); B=np.moveaxis(phi,p,0).reshape(4,-1)
            K=B@A.conj().T; H=(K+K.conj().T)/2
            w,V=np.linalg.eigh(H); us[p]=V@np.diag([-1,-1,1,1])@V.conj().T   # top-2 eigvecs -> +1
        val=0
    phi=T
    for q in support: phi=apply(phi,us[q],q)
    return np.vdot(T,phi).real, us
if __name__=='__main__':
    f=sys.argv[1]; T=load(f); rng=np.random.default_rng(int(sys.argv[2]))
    for w in (8,7,6,5):
        vals=[]
        for trial in range(int(sys.argv[3])):
            sup=sorted(rng.choice(8,w,replace=False).tolist())
            v,us=find(T,sup,rng); vals.append(v)
        vals=np.array(vals)
        print(f"weight {w}: max <g> {vals.max():.6f}; #trials with <g> > 0.999999: {np.sum(vals>0.999999)} / {len(vals)}",flush=True)
