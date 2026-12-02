"""Computational NMR pipeline: conformers (RDKit ETKDG/MMFF -> GFN2-xTB) -> PBE/6-31G* GIAO (density-fitted SCF)
-> Boltzmann average (GFN2 energies) -> linear scaling vs experiment -> DP4 (Goodman 2010 scaled-shift parameters).

Usage:  python3 pipe.py job.json      (job: name, isomers{label: mapped SMILES}, exp13C{map: ppm}, exp1H{...}, groups)
Results cached per isomer in runs/<name>/<label>.json
"""
import json, os, sys, time, warnings, itertools
import numpy as np
warnings.filterwarnings('ignore')
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
from scipy.optimize import minimize
from scipy.stats import t as tdist

HART2KCAL = 627.5095
BOHR = 0.529177210903


def gfn2_opt(Z, xyz):
    from tblite.interface import Calculator
    c = Calculator("GFN2-xTB", np.array(Z), xyz / BOHR)
    c.set("verbosity", 0)
    res = {}

    def f(x):
        c.update(x.reshape(-1, 3))
        r = c.singlepoint()
        return r.get('energy'), r.get('gradient').ravel()
    o = minimize(f, xyz.ravel() / BOHR, jac=True, method='L-BFGS-B', options={'maxiter': 2000, 'gtol': 3e-5})
    return o.x.reshape(-1, 3) * BOHR, o.fun


def conformers(smi, nconf=60, keep=5, ewin=2.5):
    m = Chem.AddHs(Chem.MolFromSmiles(smi))
    ps = AllChem.ETKDGv3(); ps.randomSeed = 7; ps.pruneRmsThresh = 0.25
    ids = list(AllChem.EmbedMultipleConfs(m, nconf, ps))
    res = AllChem.MMFFOptimizeMoleculeConfs(m, maxIters=5000)
    E = np.array([e for _, e in res])
    order = np.argsort(E)
    heavy = [a.GetIdx() for a in m.GetAtoms() if a.GetAtomicNum() > 1]
    sel = []
    for i in order:
        if E[i] - E[order[0]] > 8: break
        ok = True
        for j in sel:
            if AllChem.GetConformerRMS(m, int(ids[i]), int(ids[j]), atomIds=heavy) < 0.3: ok = False; break
        if ok: sel.append(i)
        if len(sel) >= 12: break
    Z = [a.GetAtomicNum() for a in m.GetAtoms()]
    out = []
    for i in sel:
        xyz = m.GetConformer(int(ids[i])).GetPositions()
        x2, e = gfn2_opt(Z, xyz)
        out.append((e, x2))
    out.sort(key=lambda t: t[0])
    uniq = []
    for e, x in out:
        if any(abs(e - u[0]) * HART2KCAL < 0.05 for u in uniq): continue
        uniq.append((e, x))
    uniq = [u for u in uniq if (u[0] - uniq[0][0]) * HART2KCAL < ewin][:keep]
    return m, Z, uniq


def shieldings(Z, xyz):
    from pyscf import gto, dft
    from pyscf.prop import nmr
    from pyscf.data.elements import ELEMENTS
    atom = [(ELEMENTS[z], tuple(p)) for z, p in zip(Z, xyz)]
    mol = gto.M(atom=atom, basis='6-31g*', verbose=0)
    mf = dft.RKS(mol).density_fit(); mf.xc = 'pbe'; mf.conv_tol = 1e-9
    e = mf.kernel()
    s = nmr.RKS(mf).kernel()
    return [float(np.trace(x) / 3) for x in s], float(e)


def run_isomer(name, label, smi, keep=5):
    d = f'runs/{name}'; os.makedirs(d, exist_ok=True)
    f = f'{d}/{label}.json'
    if os.path.exists(f): return json.load(open(f))
    t0 = time.time()
    m, Z, confs = conformers(smi, keep=keep)
    maps = [a.GetAtomMapNum() for a in m.GetAtoms()]
    # hydrogens: map H to parent heavy atom map number
    hparent = [m.GetAtomWithIdx(i).GetNeighbors()[0].GetAtomMapNum() if Z[i] == 1 else 0 for i in range(len(Z))]
    rec = {'smiles': smi, 'Z': Z, 'maps': maps, 'hparent': hparent, 'confs': []}
    for e, x in confs:
        sh, epbe = shieldings(Z, x)
        rec['confs'].append({'e_gfn2': e, 'e_pbe': epbe, 'xyz': x.tolist(), 'sigma': sh})
        print(f'  {label}: conf done ({len(rec["confs"])}/{len(confs)}) dE={(e-confs[0][0])*HART2KCAL:.2f} t={time.time()-t0:.0f}s', flush=True)
    json.dump(rec, open(f, 'w'))
    return rec


def boltz_sigma(rec, T=298.15, key='e_gfn2'):
    E = np.array([c[key] for c in rec['confs']]) * HART2KCAL
    w = np.exp(-(E - E.min()) / (0.0019872 * T)); w /= w.sum()
    S = np.array([c['sigma'] for c in rec['confs']])
    return (w[:, None] * S).sum(0), w


def predicted(rec, exp13, exp1h, groups13=(), groups1h=()):
    sig, w = boltz_sigma(rec)
    Z, maps, hp = rec['Z'], rec['maps'], rec['hparent']
    # 13C: per map number
    c_sig = {maps[i]: sig[i] for i in range(len(Z)) if Z[i] == 6}
    # 1H: average over H on same parent (methyls, unresolved CH2)
    hs = {}
    for i in range(len(Z)):
        if Z[i] == 1 and hp[i]: hs.setdefault(hp[i], []).append(sig[i])
    out = {}
    for nuc, sdict, exp, groups in (('C', c_sig, exp13, groups13), ('H', None, exp1h, groups1h)):
        keys, s_calc, d_exp = [], [], []
        for k, v in exp.items():
            k = str(k)
            if nuc == 'C':
                keys.append(k); s_calc.append(sdict[int(k)]); d_exp.append(v)
            else:
                # k like "5" (avg of all H on C5) or "9a"/"9b" (diastereotopic: sorted pair)
                base = int(k.rstrip('ab'))
                vals = sorted(hs[base])
                if k.endswith('a') or k.endswith('b'):
                    pass
                keys.append(k); d_exp.append(v)
                s_calc.append(np.mean(vals) if not (k.endswith('a') or k.endswith('b')) else None)
        # diastereotopic pairs: match sorted calc shifts to sorted exp shifts within pair
        if nuc == 'H':
            for base in set(int(k.rstrip('ab')) for k in keys if k[-1] in 'ab'):
                ia, ib = keys.index(f'{base}a'), keys.index(f'{base}b')
                vals = sorted(hs[base], reverse=True)  # larger sigma = upfield
                ea, eb = d_exp[ia], d_exp[ib]
                lo, hi = (ia, ib) if ea < eb else (ib, ia)
                s_calc[lo], s_calc[hi] = vals[0], vals[1]
        s_calc = np.array(s_calc, float); d_exp = np.array(d_exp, float)
        # interchangeable groups: sort within group
        for g in groups:
            idx = [keys.index(str(x)) for x in g if str(x) in keys]
            sc = sorted(s_calc[idx], reverse=True); de = sorted(d_exp[idx])
            for j, i in enumerate(idx): s_calc[i] = sc[j]; d_exp[i] = de[j]
        # unscaled shifts via fixed reference not available -> scaled: fit d_exp = a + b*sigma
        b, a = np.polyfit(s_calc, d_exp, 1)
        d_scaled = a + b * s_calc
        err = d_scaled - d_exp
        out[nuc] = {'keys': keys, 'exp': d_exp.tolist(), 'scaled': d_scaled.tolist(), 'err': err.tolist(),
                    'mae': float(np.abs(err).mean()), 'maxerr': float(np.abs(err).max()), 'slope': float(b),
                    'r2': float(np.corrcoef(s_calc, d_exp)[0, 1] ** 2)}
    out['weights'] = w.tolist()
    return out


def dp4(results, nucs=('C', 'H')):
    # Goodman & Smith 2010 scaled-shift t-distribution parameters
    par = {'C': (2.306, 11.38), 'H': (0.185, 14.18)}
    labels = list(results)
    logp = {nuc: np.array([np.sum(np.log(1 - tdist.cdf(np.abs(results[l][nuc]['err']) / par[nuc][0], par[nuc][1])))
                           for l in labels]) for nuc in nucs if all(nuc in results[l] for l in labels)}
    def norm(lp):
        p = np.exp(lp - lp.max()); return p / p.sum()
    out = {f'DP4_{n}': dict(zip(labels, norm(lp).round(4).tolist())) for n, lp in logp.items()}
    tot = sum(logp.values())
    out['DP4_all'] = dict(zip(labels, norm(tot).round(4).tolist()))
    return out


def main(job):
    J = json.load(open(job))
    res = {}
    for label, smi in J['isomers'].items():
        print('isomer', label, flush=True)
        rec = run_isomer(J['name'], label, smi, keep=J.get('keep', 5))
        res[label] = predicted(rec, J['exp13C'], J.get('exp1H', {}), J.get('groups13C', []), J.get('groups1H', []))
    print('\n== summary', J['name'])
    for l, r in res.items():
        line = f"{l:28s} C: MAE {r['C']['mae']:.2f} max {r['C']['maxerr']:.2f} R2 {r['C']['r2']:.4f}"
        if J.get('exp1H'): line += f" | H: MAE {r['H']['mae']:.3f} max {r['H']['maxerr']:.3f}"
        print(line)
    d = dp4(res, nucs=('C', 'H') if J.get('exp1H') else ('C',))
    for k, v in d.items(): print(k, v)
    json.dump({'res': res, 'dp4': d}, open(f"runs/{J['name']}/summary.json", 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
