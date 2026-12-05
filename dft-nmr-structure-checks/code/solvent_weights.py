"""Sensitivity of DP4 verdicts to conformer weights: GFN2-xTB (gas) vs B3LYP energy + GFN2-xTB/ALPB solvation
free energy in the NMR solvent. Shieldings (B3LYP/6-31G*) are unchanged. Run from a folder containing runs/ and job files."""
import json, os, numpy as np, warnings
warnings.filterwarnings('ignore')
from tblite.interface import Calculator
from pipe import predicted, dp4

BOHR = 0.52917721


def xtb_E(Z, xyz, solv=None):
    c = Calculator('GFN2-xTB', np.array(Z), np.array(xyz).reshape(-1, 3) / BOHR)
    c.set('verbosity', 0)
    if solv:
        c.add('alpb-solvation', solv)
    return c.singlepoint().get('energy')


SETS = [('phaeoH_bicLE', 'job_bicLE.json', 'acetone'),
        ('sanguisorbaolL_validation', 'job_sangL.json', 'methanol'),
        ('sanguisorbaolA_validation', 'job_sangA.json', 'methanol'),
        ('paralemnanoidB_validation', 'job_val3.json', 'chcl3')]

for name, job, solv in SETS:
    J = json.load(open(job))
    res = {'gfn2 gas': {}, 'b3lyp+alpb': {}}
    for lab in J['isomers']:
        r = json.load(open(f'runs/{name}/{lab}.json'))
        cs = []
        for ci, c in enumerate(r['confs']):
            h = f'runs/{name}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'
            if not os.path.exists(h):
                continue
            hh = json.load(open(h))
            c = dict(c)
            c['sigma'] = hh['sigma']
            c['e_gas'] = c['e_gfn2']
            c['e_sol'] = hh['e'] + xtb_E(r['Z'], c['xyz'], solv) - xtb_E(r['Z'], c['xyz'])
            cs.append(c)
        for key in res:
            cc = [dict(c, e_gfn2=(c['e_gas'] if key == 'gfn2 gas' else c['e_sol'])) for c in cs]
            res[key][lab] = predicted(dict(r, confs=cc), J['exp13C'], J['exp1H'],
                                      J.get('groups13C', []), J.get('groups1H', []))
    for key in res:
        d = dp4(res[key])
        print(f'{name} ({solv}) weights={key}')
        for k in ('DP4_C', 'DP4_H', 'DP4_all'):
            print('   ', k, {l: round(100 * v, 1) for l, v in d[k].items()})
