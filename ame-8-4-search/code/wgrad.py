import numpy as np
from ame import perms
def make_w(n,d,w):
    P=perms(n); shape=[d]*n; N=d**n
    def fg(x):
        psi=(x[:N]+1j*x[N:]).reshape(shape); nn=np.vdot(psi,psi).real
        f=0.0; g=np.zeros(shape,dtype=complex); ex=[]
        for i,(p,inv,h) in enumerate(P):
            D=d**h; M=psi.transpose(p).reshape(D,-1); R=M@M.conj().T
            v=D*np.vdot(R,R).real; ex.append(v/nn/nn-1)
            f+=w[i]*v; g+=(w[i]*D*2*(R@M)).reshape(shape).transpose(inv)
        f/=nn*nn; g=g/(nn*nn)-2*f*psi/nn; gg=2*g.ravel()
        fg.ex=np.array(ex)
        return f-np.sum(w), np.concatenate([gg.real,gg.imag])
    return fg,len(P),N
