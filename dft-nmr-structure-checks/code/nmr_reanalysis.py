"""Sensitivity of the A/B 13C assignment and of the pulegone check to how shifts are referenced.
For A and B (B3LYP/6-31G*, GFN2 weights): DP4 13C with (i) linear scaling on all carbons, (ii) scaling fitted
without the two carbonyls, (iii) sp3 carbons only, (iv) unscaled TMS-referenced shifts; and per-carbon errors at
C-1, C-8, C-11 scaled and unscaled. For pulegone: the same carbons scaled with and without carbonyls, and unscaled.
Also computed H-3 shifts of A and B (protons on the carbon assigned C-3). Run from data/."""
import json, numpy as np
from scipy.stats import t
from pipe import boltz_sigma
tms = json.load(open('../code/tms_ref.json'))['b3lyp']
exp = {int(k): v for k, v in json.load(open('../code/job_bicLE.json'))['exp13C'].items()}
def load(lab):
    r = json.load(open(f'runs/phaeoH_bicLE/{lab}.json')); _, w = boltz_sigma(r)
    S = np.array([json.load(open(f'runs/phaeoH_bicLE_hyb/{lab}_c{i}_b3lyp_6-31g*.json'))['sigma'] for i in range(len(r['confs']))])
    sig = (w[:, None] * S).sum(0)
    C = {mp: tms['C'] - sig[i] for i, (z, mp) in enumerate(zip(r['Z'], r['maps'])) if z == 6 and mp}
    H = {}
    for i, (z, hp) in enumerate(zip(r['Z'], r['hparent'])):
        if z == 1: H.setdefault(hp, []).append(round(tms['H'] - sig[i], 2))
    return C, H
def match(C):
    ex = dict(exp)
    for g in ([12, 13], [2, 3]):
        cs = sorted(g, key=lambda a: -C[a]); vs = sorted([exp[a] for a in g], reverse=True)
        for a, v in zip(cs, vs): ex[a] = v
    return ex
def errs(C, fitkeys, keys, scale=True):
    ex = match(C)
    if scale:
        a, b = np.polyfit([C[k] for k in fitkeys], [ex[k] for k in fitkeys], 1)
    else:
        a, b = 1.0, 0.0
    return {k: a * C[k] + b - ex[k] for k in keys}
def dp4(eA, eB):
    la = sum(np.log(t.sf(abs(v) / 2.306, 11.38)) for v in eA.values()); lb = sum(np.log(t.sf(abs(v) / 2.306, 11.38)) for v in eB.values())
    return 100 / (1 + np.exp(la - lb))
CA, HA = load('bicLE_A_4R_5R_10R'); CB, HB = load('bicLE_B_4S_5R_10R')
allk = sorted(exp); noco = [k for k in allk if k not in (1, 8)]; sp3 = [k for k in allk if k not in (1, 7, 8, 11)]
rows = [('all carbons, scaled', allk, allk, True), ('scaling without C=O, all carbons scored', noco, allk, True),
        ('scaled without C=O, C=O not scored', noco, noco, True), ('sp3 carbons only, scaled', sp3, sp3, True),
        ('unscaled (TMS), all carbons', allk, allk, False)]
for name, fk, sk, sc in rows:
    eA = errs(CA, fk, sk, sc); eB = errs(CB, fk, sk, sc)
    print(f'{name:45s} DP4 B {dp4(eA, eB):5.1f}%   MAE A {np.mean(np.abs(list(eA.values()))):.2f} B {np.mean(np.abs(list(eB.values()))):.2f}')
for name, fk, sc in (('scaled (all)', allk, True), ('scaled (no C=O)', noco, True), ('unscaled', allk, False)):
    eA = errs(CA, fk, allk, sc); eB = errs(CB, fk, allk, sc)
    print(f'{name:16s} errors A/B: C-1 {eA[1]:+.1f}/{eB[1]:+.1f}  C-8 {eA[8]:+.1f}/{eB[8]:+.1f}  C-11 {eA[11]:+.1f}/{eB[11]:+.1f}  C-7 {eA[7]:+.1f}/{eB[7]:+.1f}')
# carbon next to C-4 vs next to C-10 (unscaled) to test the authors' C-2/C-3 assignment
# in the bicLE files map 2 is bonded to C-4 (authors' C-3) and map 3 to C-10 (authors' C-2)
print('unscaled carbon next to C-4 (authors C-3) A/B %.1f/%.1f exp 31.2;  next to C-10 (authors C-2) A/B %.1f/%.1f exp 36.7' % (CA[2], CB[2], CA[3], CB[3]))
print('computed H-3 shifts (authors C-3 = map 2) A', HA.get(2), ' B', HB.get(2), ' observed H-3beta 2.45')
print('computed H-9 shifts A', HA.get(9), ' B', HB.get(9), ' observed 3.60/2.00')
print('computed H-6 shifts A', HA.get(6), ' B', HB.get(6))
# pulegone
r = json.load(open('runs/pulegone/R_pulegone.json')); _, w = boltz_sigma(r)
S = np.array([json.load(open(f'runs/pulegone_hyb/R_pulegone_c{i}_b3lyp_6-31g*.json'))['sigma'] for i in range(len(r['confs']))])
sig = (w[:, None] * S).sum(0); P = {mp: tms['C'] - sig[i] for i, (z, mp) in enumerate(zip(r['Z'], r['maps'])) if z == 6}
pe = {1: 206.2, 8: 143.8, 2: 132.2, 6: 51.1}
for atoms, vals in (([3, 4, 5], [33.12, 32.04, 29.01]), ([7, 9, 10], [23.26, 22.37, 21.86])):
    for a, v in zip(sorted(atoms, key=lambda a: -P[a]), sorted(vals, reverse=True)): pe[a] = v
ks = sorted(pe)
for name, fk, sc in (('scaled (all)', ks, True), ('scaled (no C=O)', [k for k in ks if k != 1], True), ('unscaled', ks, False)):
    a, b = np.polyfit([P[k] for k in fk], [pe[k] for k in fk], 1) if sc else (1, 0)
    e = {k: a * P[k] + b - pe[k] for k in ks}
    print(f'pulegone {name:16s} C=O {e[1]:+.1f}  beta C-8 {e[8]:+.1f}  alpha C-2 {e[2]:+.1f}  sp3 MAE {np.mean([abs(e[k]) for k in ks if k not in (1, 2, 8)]):.2f}  slope {a:.3f}')
