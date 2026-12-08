"""(v7: adds Me-14/H-5; H-6 protons ordered by computed shift, observed 2.86/2.63; H-5 2.61.) NOE distances as in noe_r6.py, but H-9beta is identified by its computed shift (the more deshielded H-9, observed
3.60 ppm), not by distance; H-3beta likewise by computed shift (the more deshielded H-3, observed 2.45 ppm).
B3LYP shieldings for A/B; PBE for the strained isomers (no B3LYP proton data needed for ranking within a CH2)."""
import json, numpy as np
from pipe import boltz_sigma
tms = json.load(open('tms_ref.json'))
sets = [('phaeoH_bicLE', 'bicLE_A_4R_5R_10R', 'A', True, 'b3lyp'), ('phaeoH_bicLE', 'bicLE_B_4S_5R_10R', 'B', True, 'b3lyp'),
        ('phaeocaulineH', 'bic431_4R_5S_10R', 'strained (4S,5R,10S)', False, 'pbe'),
        ('phaeocaulineH', 'bic431_4S_5S_10R', 'published (4R,5R,10S)', False, 'pbe')]
for name, lab, tag, swap, lev in sets:
    r = json.load(open(f'../data/runs/{name}/{lab}.json')); _, w = boltz_sigma(r)
    if lev == 'b3lyp':
        S = np.array([json.load(open(f'../data/runs/{name}_hyb/{lab}_c{i}_b3lyp_6-31g*.json'))['sigma'] for i in range(len(r['confs']))])
    else:
        S = np.array([c['sigma'] for c in r['confs']])
    sig = (w[:, None] * S).sum(0); delta = tms[lev]['H'] - sig
    Z, hp = r['Z'], r['hparent']
    H = lambda c: [i for i in range(len(Z)) if Z[i] == 1 and hp[i] == c]
    for assign, (c2, c3) in (("authors' C-2/C-3", (3, 2) if swap else (2, 3)), ('swapped', (2, 3) if swap else (3, 2))):
        h3 = max(H(c3), key=lambda i: delta[i]); h9 = max(H(9), key=lambda i: delta[i])
        acc = {'Me14-H3b': 0, 'H3b-H9b': 0, 'Me14-H6(deshielded)': 0, 'Me14-H6(shielded)': 0, 'Me14-H5': 0}
        for c, wt in zip(r['confs'], w):
            X = np.array(c['xyz'])
            me = lambda h: np.mean([np.linalg.norm(X[m] - X[h]) ** -6 for m in H(14)])
            acc['Me14-H3b'] += wt * me(h3); acc['H3b-H9b'] += wt * np.linalg.norm(X[h3] - X[h9]) ** -6
            h6 = sorted(H(6), key=lambda i: -delta[i]); acc['Me14-H6(deshielded)'] += wt * me(h6[0]); acc['Me14-H6(shielded)'] += wt * me(h6[1])
            acc['Me14-H5'] += wt * me(H(5)[0])
        d = {k: round(v ** (-1 / 6), 2) for k, v in acc.items()}
        print(f"{tag:24s} {assign:17s} dH3b {delta[h3]:.2f} dH9b {delta[h9]:.2f} {d}")
