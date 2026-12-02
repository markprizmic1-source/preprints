"""Sensitivity of the DP4 verdicts to the conformer-energy source (GFN2-xTB vs DFT single points), and per-conformer 1H errors
for paralemnanoid B. Run from a folder containing runs/ and the job files (like dp4_custom.py)."""
import json, os, numpy as np, warnings; warnings.filterwarnings('ignore')
from pipe import predicted, dp4
def load(name, lab, level, ekey):
    r = json.load(open(f'runs/{name}/{lab}.json')); cs = []
    for ci, c in enumerate(r['confs']):
        c = dict(c)
        if level == 'b3lyp':
            h = f'runs/{name}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'
            if not os.path.exists(h): continue
            hh = json.load(open(h)); c['sigma'] = hh['sigma']; c['e_b3lyp'] = hh['e']
        if ekey != 'e_gfn2': c['e_gfn2'] = c[ekey]
        cs.append(c)
    r = dict(r); r['confs'] = cs; return r
def table(title, name, job, labs, combos):
    J = json.load(open(job)); print('==', title)
    for level, ekey in combos:
        res = {lab: predicted(load(name, lab, level, ekey), J['exp13C'], J['exp1H'], J['groups13C'], J['groups1H']) for lab in labs}
        d = dp4(res)
        print(f'  {level:5s} weights from {ekey:7s}: ' + ' | '.join(f"{lab}: H MAE {res[lab]['H']['mae']:.3f}, DP4 C/H/all {100*d['DP4_C'][lab]:.1f}/{100*d['DP4_H'][lab]:.1f}/{100*d['DP4_all'][lab]:.1f}" for lab in labs[:2]))
table('paralemnanoid B (X-ray vs 4-epi; 4 isomers scored)', 'paralemnanoidB_validation', 'job_val3.json', ['XRAY', 'epi4', 'epi6', 'epi7'],
      [('pbe', 'e_gfn2'), ('pbe', 'e_pbe'), ('b3lyp', 'e_gfn2'), ('b3lyp', 'e_b3lyp')])
table('phaeocauline H (A vs B)', 'phaeoH_bicLE', 'job_bicLE.json', ['bicLE_A_4R_5R_10R', 'bicLE_B_4S_5R_10R'], [('b3lyp', 'e_gfn2'), ('b3lyp', 'e_b3lyp')])
print('== paralemnanoid B, single conformers (B3LYP where available, else PBE)')
J = json.load(open('job_val3.json'))
for lab in ['XRAY', 'epi4']:
    r = json.load(open(f'runs/paralemnanoidB_validation/{lab}.json'))
    for ci in range(len(r['confs'])):
        c = dict(r['confs'][ci]); h = f'runs/paralemnanoidB_validation_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'; lvl = 'PBE'
        if os.path.exists(h): c['sigma'] = json.load(open(h))['sigma']; lvl = 'B3LYP'
        rr = dict(r); rr['confs'] = [c]; p = predicted(rr, J['exp13C'], J['exp1H'], J['groups13C'], J['groups1H']); e = dict(zip(p['H']['keys'], p['H']['err']))
        print(f"  {lab} c{ci} [{lvl}]: H MAE {p['H']['mae']:.3f}, H-8 errors {e['8a']:+.2f}/{e['8b']:+.2f}, H-4 {e['4']:+.2f}")
