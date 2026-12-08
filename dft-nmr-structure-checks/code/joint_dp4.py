"""Joint DP4 over all eight phaeocauline H candidates (two low-energy bicyclic A/B, two strained bicyclic, four
eudesmanes) at PBE and B3LYP/6-31G*, same conformer sets, GFN2-xTB weights. C-2/C-3 rank-matched for A/B (as in
job_bicLE.json); authors' order for the others (job_phaeoH.json) and, as a variant, swapped for them
(job_phaeoH_swap23.json). Also: the rank-matched (groups13C [2,3]) scores of every candidate.
Run from data/: PYTHONPATH=../code python3 ../code/joint_dp4.py -> ../code/joint_dp4.txt"""
import json, os, warnings; warnings.filterwarnings('ignore')
from pipe import predicted, dp4
out = []
def P(*a): s = ' '.join(str(x) for x in a); print(s); out.append(s)
def load(name, lab, level):
    r = json.load(open(f'runs/{name}/{lab}.json'))
    if level == 'pbe': return r
    cs = []
    for ci, c in enumerate(r['confs']):
        h = f'runs/{name}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'
        if os.path.exists(h): c = dict(c); c['sigma'] = json.load(open(h))['sigma']; cs.append(c)
    return dict(r, confs=cs) if cs else None
LE = json.load(open('../code/job_bicLE.json'))
for variant, jf, g in (('authors order', '../code/job_phaeoH.json', None), ('C-2/C-3 swapped', '../code/job_phaeoH_swap23.json', None),
                       ('C-2/C-3 rank-matched', '../code/job_phaeoH.json', [[12, 13], [2, 3]])):
    J = json.load(open(jf))
    for level in ('pbe', 'b3lyp'):
        res = {}
        for lab in LE['isomers']:
            res[lab] = predicted(load('phaeoH_bicLE', lab, level), LE['exp13C'], LE['exp1H'], LE['groups13C'], LE.get('groups1H', []))
        for lab in J['isomers']:
            r = load('phaeocaulineH', lab, level)
            if r is None: continue
            res[lab] = predicted(r, J['exp13C'], J['exp1H'], g or J.get('groups13C', []), J.get('groups1H', []))
        d = dp4(res)
        P(f'== {variant}, {level}')
        for lab in res:
            P(f"  {lab:22s} 13C MAE {res[lab]['C']['mae']:.2f} max {res[lab]['C']['maxerr']:.1f} | 1H MAE {res[lab]['H']['mae']:.3f} | "
              f"DP4 C {100*d['DP4_C'][lab]:5.1f} H {100*d['DP4_H'][lab]:5.1f} all {100*d['DP4_all'][lab]:5.1f}")
open('../code/joint_dp4.txt', 'w').write('\n'.join(out) + '\n')
