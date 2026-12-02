# CEGAR search for OA(2*4^t, n, 4, t) (n=2t) with rectangle property on every t|t cut.
import itertools, sys, time, random
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def run(n, seed=0, maxsol=1, extra=None, verbose=True):
    t=n//2; N=4**n
    pool=IDPool(); V=lambda x: x+1
    for x in range(N): pool.id(('v',x))
    cl=[]; top=N
    def digits(x): return [(x>>(2*i))&3 for i in range(n)]
    D=[digits(x) for x in range(N)]
    for T in itertools.combinations(range(n),t):
        groups={}
        for x in range(N): groups.setdefault(tuple(D[x][i] for i in T),[]).append(V(x))
        for g in groups.values():
            enc=CardEnc.equals(lits=g,bound=2,top_id=top,encoding=EncType.seqcounter)
            top=max(top,enc.nv); cl+=enc.clauses
    # symmetry breaking: 0 in C (translation by relabel)
    cl.append([V(0)])
    if extra: cl+=extra(D,V)
    s=Cadical195(bootstrap_with=cl)
    cuts=[S for S in itertools.combinations(range(n),t) if 0 in S]
    masks={}
    for S in itertools.combinations(range(n),t):
        masks[S]=sum(3<<(2*i) for i in S)
    full=N-1
    sols=[]; it=0; t0=time.time(); nadd=0
    while True:
        r=s.solve(); it+=1
        if not r: break
        m=s.get_model(); C=[x for x in range(N) if m[x]>0]; Cs=set(C)
        viol=[]
        for S in cuts:
            mS=masks[S]; mSc=full^mS
            byS={}; bySc={}
            for x in C: byS.setdefault(x&mS,[]).append(x); bySc.setdefault(x&mSc,[]).append(x)
            for x in C:
                y=[u for u in byS[x&mS] if u!=x][0]; z=[u for u in bySc[x&mSc] if u!=x][0]
                w=(z&mS)|(y&mSc)
                if w not in Cs: viol.append([-V(x),-V(y),-V(z),V(w)])
        if not viol:
            sols.append(C)
            if verbose: print(f'solution {len(sols)} after {it} iters, {nadd} lazy clauses, {time.time()-t0:.1f}s',flush=True)
            if len(sols)>=maxsol: break
            s.add_clause([-V(x) for x in C])  # block
            continue
        for c in viol: s.add_clause(c)
        nadd+=len(viol)
        if verbose and it%20==0: print(f' it {it}: viol {len(viol)}, total lazy {nadd}, {time.time()-t0:.1f}s',flush=True)
    if verbose: print('done', len(sols), 'solutions;', 'exhausted' if not r else 'stopped', f'{time.time()-t0:.1f}s')
    return sols
if __name__=='__main__':
    n=int(sys.argv[1]); k=int(sys.argv[2])
    sols=run(n,maxsol=k)
    import pickle; pickle.dump(sols,open(f'rectoa{n}.pkl','wb'))
