import sys, time, pickle, gzip, numpy as np
sys.argv_saved=list(sys.argv)
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
sys.argv=['x','3']
exec(open('deepholes.py').read().split('res=[]')[0])
Nc=512; N2=Nc*Nc
src=open('cutlp.py').read(); exec(src[src.index("def fwht"):src.index("def run")])
openids=[int(l.split()[0]) for l in open('/home/claude/preprints/ame-8-4-search/restricted/code/index2/results/m3_certs.txt') if 'OPEN' in l]
def farkas(S,ub_rows_S,R,U):
    # primal: a>=0; -S a <= 1 (lower, scaled by N2) ; S_u a <= U (upper) ; sum a = R
    nl=S.shape[0]; nu=ub_rows_S.shape[0]; nz=S.shape[1]
    M=np.hstack([S.T, -ub_rows_S.T, -np.ones((nz,1)), np.ones((nz,1))]).astype(float)  # y_l S - y_u S_u - mu + s <= 0
    Aeq=np.concatenate([np.ones(nl), np.full(nu,U), [R], [0]])[None,:]
    c=np.zeros(nl+nu+2); c[-1]=-1
    r=linprog(c,A_ub=M,b_ub=np.zeros(nz),A_eq=Aeq,b_eq=[-1.0],bounds=[(0,None)]*(nl+nu)+[(None,None),(None,1)],method='highs-ipm')
    if r.status!=0: return None
    v=r.x[:-1]
    Ri=Fraction(R).limit_denominator(1<<20); Ui=Fraction(U).limit_denominator(1<<20)
    for dd in (1<<16,1<<24,1<<32,1<<40):
        fr=[Fraction(x).limit_denominator(dd) for x in v]; D=1
        for f in fr: D=lcm(D,f.denominator)
        iv=[int(f*D) for f in fr]
        yl=np.array(iv[:nl],dtype=object); yu=np.array(iv[nl:nl+nu],dtype=object); mu=iv[-1]
        if (yl<0).any() or (yu<0).any(): continue
        lhs=-(S.T.astype(object)).dot(yl)+(ub_rows_S.T.astype(object)).dot(yu)+mu
        obj=sum(yl)+Ui*sum(yu)+mu*Ri
        if min(lhs)>=0 and obj<0: return (yl,yu,mu)
    return None
PART=int(sys.argv_saved[1]); NP=int(sys.argv_saved[2]); CERTS={}
out=open(f'm3full_{PART}.txt','a')
openids=openids[PART::NP]; done=set()
for ci in openids:
    if ci in done: continue
    t0=time.time(); k,Z,w=setup(ci); NL=1<<k
    R=NL*Nc/N2-1; U=NL*Nc/N2-1
    rows=np.where((w>=1)&(w<=4))[0]; urows=np.array([],dtype=int); status='maxit'
    for it in range(25):
        S=rowsS(rows,Z,k); Su=rowsS(urows,Z,k) if len(urows) else np.zeros((0,len(Z)),dtype=np.int64)
        A_ub=np.vstack([-S,Su]); b_ub=np.concatenate([np.ones(len(rows)),np.full(len(urows),U)])
        r=linprog(np.zeros(len(Z)),A_ub=A_ub,b_ub=b_ub,A_eq=np.ones((1,len(Z))),b_eq=[R],bounds=[(0,None)]*len(Z),method='highs-ipm')
        if r.status==2:
            cert=farkas(S,Su,R,U); status='CERT' if cert is not None else 'infeas-nocert'
            if cert is not None:
                T=np.arange(NL); X_=np.zeros(NL,dtype=np.int64)
                for j,l in enumerate(nullspace(gen_rows(codes[ci]))): X_^=((T>>j)&1)*l
                yl,yu,mu=cert
                CERTS[ci]={'x':[int(X_[rows[i]]) for i in range(len(rows)) if yl[i]!=0],'y':[int(yl[i]) for i in range(len(rows)) if yl[i]!=0],
                           'xu':[int(X_[urows[i]]) for i in range(len(urows)) if yu[i]!=0],'yu':[int(yu[i]) for i in range(len(urows)) if yu[i]!=0],'mu':int(mu)}
                pickle.dump(CERTS,gzip.open(f'certs_m3full_{PART}.pkl.gz','wb'))
            break
        if r.status!=0: status=f'err{r.status}'; break
        a=np.zeros(NL); a[Z]=r.x; A=1+fwht(a)
        lo=np.setdiff1d(np.where(A< -1e-7)[0],np.concatenate([rows,[0]]))
        hi=np.setdiff1d(np.where(A> U+1+1e-7)[0],np.concatenate([urows,[0]]))
        if len(lo)==0 and len(hi)==0: status='LP-FEASIBLE'; break
        rows=np.concatenate([rows,lo[np.argsort(A[lo])][:800]]); urows=np.concatenate([urows,hi[np.argsort(-A[hi])][:400]]).astype(int)
    out.write(f'{ci} {status} it={it} rows={len(rows)}+{len(urows)} {time.time()-t0:.0f}s\n'); out.flush()
