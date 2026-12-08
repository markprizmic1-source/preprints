"""C-4 of phaeocauline H (A vs B): sensitivity of the 13C and all-proton (15 1H) scores to conformer weights and to
an explicit acetone hydrogen bonded to OH-4. Shieldings B3LYP/6-31G* (gas; or in the acetone complex, conformers c0
and c1 only), weights from GFN2-xTB, B3LYP, B3LYP + GFN2/ALPB(acetone) and B3LYP/IEF-PCM(acetone). Also: per-conformer
1H MAE, the c0/c1 population of B at which its 1H MAE would equal A's, NOE distances (Me-14 to H-5 and to each H-6),
and the Boltzmann fraction with an H-2 antiperiplanar to H-3beta (13.4 Hz vicinal coupling observed; geminal 14.8).
Run from data/: PYTHONPATH=../code python3 ../code/c4_population.py  -> ../code/c4_population.txt"""
import json, os, numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.stats import t
from tblite.interface import Calculator
def xtb_E(Z, xyz, solv=None):   # as in solvent_weights.py
    c = Calculator('GFN2-xTB', np.array(Z), np.array(xyz).reshape(-1, 3) / 0.52917721); c.set('verbosity', 0)
    if solv: c.add('alpb-solvation', solv)
    return c.singlepoint().get('energy')
H2K = 627.509; RT = 0.0019872 * 298.15
tms = json.load(open('../code/tms_ref.json'))['b3lyp']
EXPH = {'C2': [1.89, 1.67], 'C3': [2.45, 1.59], 'C5': [2.61], 'C6': [2.86, 2.63], 'C9': [3.60, 2.00],
        'M1213': [2.03, 1.86], 'M14': [1.30], 'M15': [0.95]}
EXPC = {1: 212.9, 2: 36.7, 3: 31.2, 4: 77.2, 5: 61.2, 6: 29.3, 7: 130.9, 8: 200.6, 9: 51.8, 10: 46.9, 11: 149.7,
        12: 23.6, 13: 23.5, 14: 27.7, 15: 24.9}
LAB = {'A': 'bicLE_A_4R_5R_10R', 'B': 'bicLE_B_4S_5R_10R'}
out = []
def P(*a): s = ' '.join(str(x) for x in a); print(s); out.append(s)

def load(k):
    r = json.load(open(f'runs/phaeoH_bicLE/{LAB[k]}.json')); n = len(r['confs'])
    S = np.array([json.load(open(f'runs/phaeoH_bicLE_hyb/{LAB[k]}_c{i}_b3lyp_6-31g*.json'))['sigma'] for i in range(n)])
    Eb = np.array([json.load(open(f'runs/phaeoH_bicLE_hyb/{LAB[k]}_c{i}_b3lyp_6-31g*.json'))['e'] for i in range(n)])
    Eg = np.array([c['e_gfn2'] for c in r['confs']])
    dsol = np.array([xtb_E(r['Z'], c['xyz'], 'acetone') - xtb_E(r['Z'], c['xyz']) for c in r['confs']])
    pf = [f'runs/phaeoH_bicLE_pcmE/{LAB[k]}_c{i}.json' for i in range(n)]
    Ep = np.array([json.load(open(f))['e_pcm'] for f in pf]) if all(os.path.exists(f) for f in pf) else None
    Sa = S.copy(); acet = True
    for i in range(n):
        f = f'runs/phaeoH_acetone/{LAB[k]}_c{i}.json'
        if os.path.exists(f): Sa[i] = json.load(open(f))['sigma']
        elif i < 2: acet = False
    return r, S, Sa if acet else None, {'GFN2-xTB': Eg, 'B3LYP': Eb, 'B3LYP+ALPB': Eb + dsol, 'B3LYP/PCM': Ep}

def wts(E):
    E = (E - E.min()) * H2K; w = np.exp(-E / RT); return w / w.sum()

def shifts(r, sig):
    d = tms['H'] - sig; dc = tms['C'] - sig; Z, hp, mp = r['Z'], r['hparent'], r['maps']
    H = lambda c: [i for i in range(len(Z)) if Z[i] == 1 and hp[i] == c]
    # in these files map 2 = authors' C-3, map 3 = authors' C-2
    h = {'C2': sorted([d[i] for i in H(3)], reverse=True), 'C3': sorted([d[i] for i in H(2)], reverse=True),
         'C5': [d[i] for i in H(5)], 'C6': sorted([d[i] for i in H(6)], reverse=True), 'C9': sorted([d[i] for i in H(9)], reverse=True),
         'M1213': sorted([np.mean([d[i] for i in H(12)]), np.mean([d[i] for i in H(13)])], reverse=True),
         'M14': [np.mean([d[i] for i in H(14)])], 'M15': [np.mean([d[i] for i in H(15)])]}
    c = {mp[i]: dc[i] for i in range(len(Z)) if Z[i] == 6 and mp[i] in EXPC}
    for g in ((12, 13), (2, 3)):   # rank-match within groups
        v = sorted([c[x] for x in g], reverse=True); e = sorted(g, key=lambda x: -EXPC[x])
        for x, y in zip(e, v): c[x] = y
    return h, c

def errs(h, c):
    x = np.concatenate([h[k] for k in EXPH]); y = np.concatenate([EXPH[k] for k in EXPH]); a, b = np.polyfit(x, y, 1)
    eh = a * x + b - y
    xc = np.array([c[k] for k in EXPC]); yc = np.array(list(EXPC.values())); a, b = np.polyfit(xc, yc, 1)
    return eh, a * xc + b - yc

def lp(e, s, nu): return np.sum(np.log(t.sf(np.abs(e) / s, nu)))
def pB(eA, eB, s, nu): return 100 / (1 + np.exp(lp(eA, s, nu) - lp(eB, s, nu)))

D = {k: load(k) for k in 'AB'}
P('# 13C: 15 carbons (C-2/C-3, C-12/C-13 rank-matched); 1H: 15 protons (H-2, H-3, H-6, H-9 pairs rank-matched; OH excluded)')
for sk in ('gas', 'acetone complex'):
    for wk in ('GFN2-xTB', 'B3LYP', 'B3LYP+ALPB', 'B3LYP/PCM'):
        R = {}
        for k in 'AB':
            r, S, Sa, E = D[k]
            if E[wk] is None or (sk != 'gas' and Sa is None): break
            w = wts(E[wk]); SS = S if sk == 'gas' else Sa
            R[k] = (errs(*shifts(r, (w[:, None] * SS).sum(0))), w)
        if len(R) < 2: continue
        (hA, cA), wA = R['A']; (hB, cB), wB = R['B']
        pc, ph = pB(cA, cB, 2.306, 11.38), pB(hA, hB, 0.185, 14.18)
        pall = 100 / (1 + np.exp(lp(cA, 2.306, 11.38) + lp(hA, 0.185, 14.18) - lp(cB, 2.306, 11.38) - lp(hB, 0.185, 14.18)))
        P(f'[{sk:15s}| weights {wk:10s}] wA {np.round(wA,2).tolist()} wB {np.round(wB,2).tolist()} | 13C MAE A {np.mean(abs(cA)):.2f} B {np.mean(abs(cB)):.2f} '
          f'| 1H MAE A {np.mean(abs(hA)):.3f} B {np.mean(abs(hB)):.3f} | P(B): 13C {pc:.1f} 1H {ph:.1f} all {pall:.1f}')
        if wk == 'GFN2-xTB':
            keys = [f'{k}{i}' for k in EXPH for i in range(len(EXPH[k]))]
            P('    1H errors A', dict(zip(keys, np.round(hA, 2).tolist())))
            P('    1H errors B', dict(zip(keys, np.round(hB, 2).tolist())))
P('\n# single conformers (gas shieldings; acetone complex in brackets): 1H MAE (15 H), 13C MAE, H-3 shifts (unscaled)')
for k in 'AB':
    r, S, Sa, E = D[k]
    for i in range(len(S)):
        (h, c) = shifts(r, S[i]); eh, ec = errs(h, c)
        s = f'  {k} c{i}: 1H {np.mean(abs(eh)):.3f} 13C {np.mean(abs(ec)):.2f} H-3 {np.round(h["C3"],2).tolist()} H-2 {np.round(h["C2"],2).tolist()}'
        if Sa is not None and i < 2:
            (h2, c2) = shifts(r, Sa[i]); eh2, ec2 = errs(h2, c2)
            s += f'  [acetone: 1H {np.mean(abs(eh2)):.3f} 13C {np.mean(abs(ec2)):.2f} H-3 {np.round(h2["C3"],2).tolist()}]'
        P(s)
# population scan for B (c0 vs c1; c2 at its GFN2 weight)
r, S, Sa, E = D['B']; w0 = wts(E['GFN2-xTB'])
(hA, cA), _ = (errs(*shifts(D['A'][0], (wts(D['A'][3]['GFN2-xTB'])[:, None] * D['A'][1]).sum(0))), 0)
P('\n# B: 1H MAE vs population of c1 (rest c0, c2 fixed at', round(w0[2], 3), '); A (GFN2 weights) 1H MAE', round(float(np.mean(abs(hA))), 3))
for f in (0.0, 0.1, 0.22, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    w = np.array([(1 - f) * (1 - w0[2]), f * (1 - w0[2]), w0[2]])
    eh, ec = errs(*shifts(r, (w[:, None] * S).sum(0)))
    P(f'  c1 fraction {f:.2f}: 1H MAE {np.mean(abs(eh)):.3f} P(B,1H) {pB(hA, eh, 0.185, 14.18):5.1f}  13C MAE {np.mean(abs(ec)):.2f} P(B,13C) {pB(cA, ec, 2.306, 11.38):5.1f}')
dG = lambda f: -RT * np.log(f / (1 - f))
P('  (c1 fraction 0.5 needs G(c1)-G(c0) = 0; GFN2 gives %.2f kcal/mol; B3LYP %.2f; B3LYP+ALPB %.2f%s)' % (
    (E['GFN2-xTB'][1] - E['GFN2-xTB'][0]) * H2K, (E['B3LYP'][1] - E['B3LYP'][0]) * H2K, (E['B3LYP+ALPB'][1] - E['B3LYP+ALPB'][0]) * H2K,
    '' if E['B3LYP/PCM'] is None else '; B3LYP/PCM %.2f' % ((E['B3LYP/PCM'][1] - E['B3LYP/PCM'][0]) * H2K)))

# main conformers only (c0 of A and of B): gas phase vs. the acetone complex (c1 complexes not computed)
P('\n# main conformers only (A c0, B c0): gas vs acetone complex (one acetone H-bonded to OH-4, GFN2-xTB-optimized complex)')
for tag in ('gas', 'acetone'):
    R = {}
    for k in 'AB':
        r, S, Sa, E = D[k]; f = f'runs/phaeoH_acetone/{LAB[k]}_c0.json'
        if tag == 'acetone' and not os.path.exists(f): break
        sig = S[0] if tag == 'gas' else np.array(json.load(open(f))['sigma'])
        h, c = shifts(r, sig); R[k] = (errs(h, c), h)
    if len(R) < 2: continue
    (hA, cA), shA = R['A']; (hB, cB), shB = R['B']
    P(f'  [{tag:7s}] 1H MAE A {np.mean(abs(hA)):.3f} B {np.mean(abs(hB)):.3f} P(B,1H) {pB(hA, hB, 0.185, 14.18):.1f} | 13C MAE A {np.mean(abs(cA)):.2f} B {np.mean(abs(cB)):.2f} P(B,13C) {pB(cA, cB, 2.306, 11.38):.1f}'
      f' | H-2 A {np.round(shA["C2"],2).tolist()} B {np.round(shB["C2"],2).tolist()} | H-3 A {np.round(shA["C3"],2).tolist()} B {np.round(shB["C3"],2).tolist()}')
for k in 'AB':
    f = f'runs/phaeoH_acetone/{LAB[k]}_c0.json'
    if os.path.exists(f): P(f'  {k}: H(O)...O=C(acetone) {json.load(open(f))["H_O_acetone_dist"]:.2f} A')
# NOE distances and antiperiplanar fraction
def dih(p0, p1, p2, p3):
    b0, b1, b2 = p0 - p1, p2 - p1, p3 - p2
    b1 = b1 / np.linalg.norm(b1); v = b0 - np.dot(b0, b1) * b1; w = b2 - np.dot(b2, b1) * b1
    return abs(np.degrees(np.arctan2(np.dot(np.cross(b1, v), w), np.dot(v, w))))
P('\n# NOE effective distances <r^-6>^(-1/6) (A), GFN2-xTB weights; H-3beta/H-6a = more deshielded computed H-3/H-6 in each conformer')
for k in 'AB':
    r, S, Sa, E = D[k]; Z, hp, mp = r['Z'], r['hparent'], r['maps']; w = wts(E['GFN2-xTB'])
    H = lambda c: [i for i in range(len(Z)) if Z[i] == 1 and hp[i] == c]; at = lambda m: [j for j in range(len(Z)) if mp[j] == m][0]
    acc = {}; ap = 0
    for i, cf in enumerate(r['confs']):
        X = np.array(cf['xyz']); d = tms['H'] - S[i]
        h3b = max(H(2), key=lambda j: d[j]); h6 = sorted(H(6), key=lambda j: -d[j]); h9b = max(H(9), key=lambda j: d[j])
        def r6(a, b): return np.mean([np.linalg.norm(X[x] - X[y]) ** -6 for x in a for y in b])
        for nm, a, b in (('Me14/H-5', H(14), H(5)), ('Me14/H-6 (2.86)', H(14), h6[:1]), ('Me14/H-6 (2.63)', H(14), h6[1:]),
                         ('Me14/H-3b', H(14), [h3b]), ('H-3b/H-9b', [h3b], [h9b]), ('H-5/H-6 (2.63)', H(5), h6[1:])):
            acc[nm] = acc.get(nm, 0) + w[i] * r6(a, b)
        ap += w[i] * any(dih(X[h2], X[at(3)], X[at(2)], X[h3b]) > 150 for h2 in H(3))
    P(f'  {k}: ' + ', '.join(f'{nm} {v ** (-1 / 6):.2f}' for nm, v in acc.items()) + f'; H-2 antiperiplanar to H-3b: {100 * ap:.0f}% of population')
open('../code/c4_population.txt', 'w').write('\n'.join(out) + '\n')
