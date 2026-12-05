"""NOE distances with r^-6 averaging: methyl protons averaged as (1/3 sum r^-6), then Boltzmann <r^-6>^(-1/6).
Reported for both H-3 protons and for both C-2/C-3 assignments (labels as in noe_full.py)."""
import json, numpy as np
from pipe import boltz_sigma
sets=[('phaeoH_bicLE','bicLE_A_4R_5R_10R','A',True),('phaeoH_bicLE','bicLE_B_4S_5R_10R','B',True),
      ('phaeocaulineH','bic431_4R_5S_10R','strained 4R',False),('phaeocaulineH','bic431_4S_5S_10R','strained 4S (= published)',False)]
def r6(X,A,B): return np.mean([sum(np.linalg.norm(X[a]-X[b])**-6 for a in A) for b in B]) if False else None
for name,lab,tag,swap in sets:
    r=json.load(open(f'../data/runs/{name}/{lab}.json')); _,w=boltz_sigma(r); Z,hp=r['Z'],r['hparent']
    H=lambda c:[i for i in range(len(Z)) if Z[i]==1 and hp[i]==c]
    out={}
    for assign,(c2,c3) in (('authors C-2/C-3',(3,2) if swap else (2,3)),('swapped C-2/C-3',(2,3) if swap else (3,2))):
        acc={}
        for c,wt in zip(r['confs'],w):
            X=np.array(c['xyz'])
            me=lambda h: np.mean([np.linalg.norm(X[m]-X[h])**-6 for m in H(14)])
            pr=lambda a,b: np.linalg.norm(X[a]-X[b])**-6
            for k,h3 in enumerate(sorted(H(c3))):
                acc.setdefault(f'Me14-H3_{k}',0); acc[f'Me14-H3_{k}']+=wt*me(h3)
                for j,h9 in enumerate(sorted(H(9))):
                    acc.setdefault(f'H3_{k}-H9_{j}',0); acc[f'H3_{k}-H9_{j}']+=wt*pr(h3,h9)
            for j,h6 in enumerate(sorted(H(6))):
                acc.setdefault(f'Me14-H6_{j}',0); acc[f'Me14-H6_{j}']+=wt*me(h6)
        out[assign]={k:round(v**(-1/6),2) for k,v in acc.items()}
    print('==',tag)
    for a,d in out.items(): print('  ',a,d)
