"""Level-specific DP4 check: estimate scaled-error spread at B3LYP/6-31G* (this workflow) from the
X-ray-correct validation structures, then rescore all comparisons with those sigmas (Goodman nu kept)."""
import json, os, warnings; warnings.filterwarnings('ignore')
import numpy as np
from scipy.stats import t as tdist
from pipe import predicted

def loadh(name, lab):
    r = json.load(open(f'runs/{name}/{lab}.json')); cs = []
    for ci, c in enumerate(r['confs']):
        h = f'runs/{name}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'
        if os.path.exists(h): c = dict(c); c['sigma'] = json.load(open(h))['sigma']; cs.append(c)
    r = dict(r); r['confs'] = cs; return r

SETS = {
 'sanguisorbaol L': ('sanguisorbaolL_validation', 'job_sangL.json', ['XRAY_1R4R6S7S9S', 'epi4', 'epi7', 'epi9'], None),
 'sanguisorbaol A': ('sanguisorbaolA_validation', 'job_sangA.json', ['XRAY', 'epi4', 'epi9', 'epi4_9'], None),
 'paralemnanoid B': ('paralemnanoidB_validation', 'job_val3.json', ['XRAY', 'epi4', 'epi6', 'epi7'], None),
 'phaeocauline H': (None, 'job_phaeoH.json', None, [[12, 13], [2, 3]]),
}
PH = [('phaeocaulineH', l) for l in ['bic431_4R_5S_10R', 'bic431_4S_5S_10R', 'eud_4S_5R_10S', 'eud_4R_5R_10S', 'eud_4S_5S_10S', 'eud_4R_5S_10S']] + \
     [('phaeoH_bicLE', l) for l in ['bicLE_A_4R_5R_10R', 'bicLE_B_4S_5R_10R']]

res = {}
for tag, (name, job, labs, g13) in SETS.items():
    J = json.load(open(job)); g13 = g13 or J.get('groups13C', [])
    items = [(name, l) for l in labs] if name else PH
    res[tag] = {}
    for n, l in items:
        if not os.path.exists(f'runs/{n}/{l}.json'): continue
        r = loadh(n, l)
        if not r['confs']: continue
        res[tag][l] = predicted(r, J['exp13C'], J.get('exp1H', {}), g13, J.get('groups1H', []))

# spread of errors for the X-ray structures
eC, eH = [], []
for tag, x in (('sanguisorbaol L', 'XRAY_1R4R6S7S9S'), ('sanguisorbaol A', 'XRAY'), ('paralemnanoid B', 'XRAY')):
    if x in res.get(tag, {}): eC += res[tag][x]['C']['err']; eH += res[tag][x]['H']['err']
eC, eH = np.array(eC), np.array(eH)
sC, sH = float(np.sqrt(np.mean(eC ** 2))), float(np.sqrt(np.mean(eH ** 2)))
print(f'X-ray structures: n13C={len(eC)} RMS={sC:.3f} ppm (Goodman sigma 2.306); n1H={len(eH)} RMS={sH:.3f} ppm (Goodman 0.185)')

def score(rs, sig):
    labs = list(rs); out = {}
    for nuc, (s, nu) in sig.items():
        out[nuc] = np.array([np.sum(np.log(2 * (1 - tdist.cdf(np.abs(rs[l][nuc]['err']) / s, nu)))) for l in labs])
    tot = sum(out.values()); p = np.exp(tot - tot.max()); p /= p.sum()
    pc = {n: (lambda q: q / q.sum())(np.exp(v - v.max())) for n, v in out.items()}
    return {l: (round(float(100 * p[i]), 1), round(float(100 * pc['C'][i]), 1), round(float(100 * pc['H'][i]), 1)) for i, l in enumerate(labs)}

for label, sig in (('Goodman 2010', {'C': (2.306, 11.38), 'H': (0.185, 14.18)}), ('level-specific', {'C': (sC, 11.38), 'H': (sH, 14.18)})):
    print(f'\n== DP4 with {label} parameters: (all, 13C, 1H) %')
    for tag, rs in res.items():
        if len(rs) < 2: continue
        print(' ', tag, {k: v for k, v in score(rs, sig).items() if v[0] >= 0.05 or 'XRAY' in k})

# leave-one-out: fit sigmas on the other X-ray compounds, score the held-out validation set
xr = {'sanguisorbaol L': 'XRAY_1R4R6S7S9S', 'sanguisorbaol A': 'XRAY', 'paralemnanoid B': 'XRAY'}
avail = [t for t, x in xr.items() if x in res.get(t, {})]
print('\n== leave-one-out (sigma fitted on the other X-ray compounds): (all, 13C, 1H) %')
for test in avail:
    tr = [t for t in avail if t != test]
    eCc = np.concatenate([res[t][xr[t]]['C']['err'] for t in tr]); eHh = np.concatenate([res[t][xr[t]]['H']['err'] for t in tr])
    sg = {'C': (float(np.sqrt(np.mean(eCc ** 2))), 11.38), 'H': (float(np.sqrt(np.mean(eHh ** 2))), 14.18)}
    print(f"  {test} (sC={sg['C'][0]:.2f}, sH={sg['H'][0]:.3f}):", {k: v for k, v in score(res[test], sg).items()})
