"""Enone check: B3LYP/6-31G* GIAO 13C shifts of (R)-pulegone (GFN2-xTB conformers, Boltzmann weights) against
experiment (CD3OD/CDCl3 1:1, Appl. Sci. 2024, 14, 10838). The beta-carbon of the isopropylidene enone is the analogue
of C-11 in phaeocauline H. Ambiguous aliphatic CH/CH2 and methyl signals are matched in sorted order within groups."""
import json, numpy as np, sys
sys.path.insert(0, '../code')
from pipe import boltz_sigma
tms = json.load(open('../code/tms_ref.json'))['b3lyp']['C']
r = json.load(open('runs/pulegone/R_pulegone.json'))
_, w = boltz_sigma(r)
S = np.array([json.load(open(f'runs/pulegone_hyb/R_pulegone_c{i}_b3lyp_6-31g*.json'))['sigma'] for i in range(len(r['confs']))])
sig = (w[:, None] * S).sum(0)
calc = {mp: tms - sig[i] for i, (z, mp) in enumerate(zip(r['Z'], r['maps'])) if z == 6}
exp = {1: 206.2, 8: 143.8, 2: 132.2, 6: 51.1}
groups = [([3, 4, 5], [33.12, 32.04, 29.01]), ([7, 9, 10], [23.26, 22.37, 21.86])]
for atoms, vals in groups:
    order = sorted(atoms, key=lambda a: -calc[a])
    for a, v in zip(order, sorted(vals, reverse=True)):
        exp[a] = v
ks = sorted(exp)
x = np.array([calc[k] for k in ks]); y = np.array([exp[k] for k in ks])
a, b = np.polyfit(x, y, 1)
sc = a * x + b
print('slope %.3f intercept %.2f' % (a, b))
print('C   exp    unscaled  scaled  err(scaled)')
for k, xi, yi, si in zip(ks, x, y, sc):
    print(f'{k:2d} {yi:7.1f} {xi:8.1f} {si:7.1f} {si - yi:+6.1f}')
print('MAE scaled %.2f; beta C-8 error %+.1f ppm; alpha C-2 error %+.1f; C=O %+.1f' % (
    np.mean(abs(sc - y)), sc[ks.index(8)] - exp[8], sc[ks.index(2)] - exp[2], sc[ks.index(1)] - exp[1]))
print('weights', np.round(w, 2))
