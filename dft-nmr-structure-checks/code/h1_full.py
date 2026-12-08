"""All-proton 1H analysis of phaeocauline H (A vs B and the strained isomers) using the full 1H table of ref. [1]
(acetone-d6): H-2 1.89/1.67, H-3 2.45 (beta)/1.59 (alpha), H-5 2.61, H-6 2.86/2.63, H-9 3.60 (beta)/2.00 (alpha),
Me-12/13 1.86/2.03, Me-14 1.30, Me-15 0.95 (OH excluded). Diastereotopic CH2 protons and the Me-12/13 pair are matched
by rank. Shifts: B3LYP/6-31G* (A/B) and PBE/6-31G* (all four, for a like-for-like comparison), GFN2 Boltzmann weights,
methyl protons averaged; linear scaling; DP4 1H (Smith-Goodman t parameters). Also: H-2/H-3beta dihedral angles and
a Haasnoot-Altona-free check: which H-2 is antiperiplanar (>150 deg) to H-3beta, since H-3beta shows a 13.4 Hz vicinal
coupling (geminal 14.8 Hz). In the bicLE files map 2 is the authors' C-3 and map 3 the authors' C-2."""
import json, numpy as np
from scipy.stats import t
from pipe import boltz_sigma
tms = json.load(open('../code/tms_ref.json'))
EXP = {'C2': [1.89, 1.67], 'C3': [2.45, 1.59], 'C5': [2.61], 'C6': [2.86, 2.63], 'C9': [3.60, 2.00],
       'M1213': [2.03, 1.86], 'M14': [1.30], 'M15': [0.95]}
sets = {'A': ('phaeoH_bicLE', 'bicLE_A_4R_5R_10R', True), 'B': ('phaeoH_bicLE', 'bicLE_B_4S_5R_10R', True),
        'strained (4S,5R,10S)': ('phaeocaulineH', 'bic431_4R_5S_10R', False), 'published (4R,5R,10S)': ('phaeocaulineH', 'bic431_4S_5S_10R', False)}
def dih(p0, p1, p2, p3):
    b0, b1, b2 = p0 - p1, p2 - p1, p3 - p2
    b1 /= np.linalg.norm(b1); v = b0 - np.dot(b0, b1) * b1; w = b2 - np.dot(b2, b1) * b1
    return abs(np.degrees(np.arctan2(np.dot(np.cross(b1, v), w), np.dot(v, w))))
def calc(name, lab, swap, lev):
    r = json.load(open(f'runs/{name}/{lab}.json')); _, wts = boltz_sigma(r)
    if lev == 'b3lyp':
        S = np.array([json.load(open(f'runs/{name}_hyb/{lab}_c{i}_b3lyp_6-31g*.json'))['sigma'] for i in range(len(r['confs']))])
    else:
        S = np.array([c['sigma'] for c in r['confs']])
    d = tms[lev]['H'] - (wts[:, None] * S).sum(0)
    Z, hp = r['Z'], r['hparent']; H = lambda c: [i for i in range(len(Z)) if Z[i] == 1 and hp[i] == c]
    c2, c3 = (3, 2) if swap else (2, 3)
    out = {'C2': sorted([d[i] for i in H(c2)], reverse=True), 'C3': sorted([d[i] for i in H(c3)], reverse=True),
           'C5': [d[i] for i in H(5)], 'C6': sorted([d[i] for i in H(6)], reverse=True), 'C9': sorted([d[i] for i in H(9)], reverse=True),
           'M1213': sorted([np.mean([d[i] for i in H(12)]), np.mean([d[i] for i in H(13)])], reverse=True),
           'M14': [np.mean([d[i] for i in H(14)])], 'M15': [np.mean([d[i] for i in H(15)])]}
    # dihedrals H-2/H-3beta (H-3beta = more deshielded H-3), Boltzmann-weighted fraction antiperiplanar
    h3b = max(H(c3), key=lambda i: d[i]); dh = []
    for cf in r['confs']:
        X = np.array(cf['xyz']); dh.append([dih(X[h2], X[c2i], X[c3i], X[h3b]) for h2 in H(c2) for c2i in [[j for j in range(len(Z)) if r['maps'][j] == c2][0]] for c3i in [[j for j in range(len(Z)) if r['maps'][j] == c3][0]]])
    return out, wts, dh
def scale(calc_, exp_):
    x = np.concatenate([calc_[k] for k in EXP]); y = np.concatenate([EXP[k] for k in EXP])
    a, b = np.polyfit(x, y, 1); return a * x + b - y
def dp4(eA, eB):
    la = np.sum(np.log(t.sf(np.abs(eA) / 0.185, 14.18))); lb = np.sum(np.log(t.sf(np.abs(eB) / 0.185, 14.18)))
    return 100 / (1 + np.exp(la - lb))
res = {}
for lev in ('b3lyp', 'pbe'):
    for k, (n, l, sw) in sets.items():
        if lev == 'b3lyp' and n == 'phaeocaulineH':
            continue
        res[(k, lev)] = calc(n, l, sw, lev)
for lev in ('b3lyp', 'pbe'):
    eA = scale(res[('A', lev)][0], EXP); eB = scale(res[('B', lev)][0], EXP)
    print(f'{lev}: 1H MAE (15 protons) A {np.mean(np.abs(eA)):.3f} B {np.mean(np.abs(eB)):.3f}; DP4 1H B {dp4(eA, eB):.1f}%')
    keys = [f'{k}{i}' for k in EXP for i in range(len(EXP[k]))]
    print('   per-proton err A:', dict(zip(keys, np.round(eA, 2))))
    print('   per-proton err B:', dict(zip(keys, np.round(eB, 2))))
for k in sets:
    e = scale(res[(k, 'pbe')][0], EXP); print(f'PBE 1H MAE {k}: {np.mean(np.abs(e)):.3f}  max {np.max(np.abs(e)):.2f}')
for k in ('A', 'B'):
    out, w, dh = res[(k, 'b3lyp')]
    print(k, 'H-2/H-3beta dihedrals per conformer (deg):', [np.round(x, 0).tolist() for x in dh], 'weights', np.round(w, 2).tolist())
