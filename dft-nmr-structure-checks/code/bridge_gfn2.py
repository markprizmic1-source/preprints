"""GFN2-xTB check of MMFF94 bridgehead-inversion energies for flagged records.

For each record: lowest of 6 MMFF94 conformers for the recorded stereoisomer and for the inversion named in
inverted_atom, each re-optimised with GFN2-xTB (tblite, gas phase); the stereo of each optimised structure is
checked against its SMILES. Usage: python3 bridge_gfn2.py FLAGS.tsv OUT.tsv"""
import sys
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem

RDLogger.DisableLog('rdApp.*')
HART2KCAL = 627.5095
BOHR = 0.529177210903
SPEC = (Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW)


def gfn2_opt(Z, xyz):
    from tblite.interface import Calculator
    c = Calculator("GFN2-xTB", np.array(Z), xyz / BOHR)
    c.set("verbosity", 0)

    def f(x):
        c.update(x.reshape(-1, 3))
        r = c.singlepoint()
        return r.get('energy'), r.get('gradient').ravel()
    o = minimize(f, xyz.ravel() / BOHR, jac=True, method='L-BFGS-B', options={'maxiter': 3000, 'gtol': 3e-5})
    return o.x.reshape(-1, 3) * BOHR, o.fun


def best_geom(m, nconf=6, seed=7):
    mh = Chem.AddHs(m)
    p = AllChem.ETKDGv3()
    p.randomSeed = seed
    p.maxIterations = 150
    p.timeout = 15
    cids = list(AllChem.EmbedMultipleConfs(mh, nconf, p))
    if not cids:
        p.useRandomCoords = True
        cids = list(AllChem.EmbedMultipleConfs(mh, nconf, p))
    props = AllChem.MMFFGetMoleculeProperties(mh)
    best = None
    for cid in cids:
        try:
            ff = AllChem.MMFFGetMoleculeForceField(mh, props, confId=int(cid))
            ff.Minimize(maxIts=5000)
            e = ff.CalcEnergy()
            if best is None or e < best[0]:
                best = (e, int(cid))
        except Exception:
            pass
    return mh, best


def same_stereo(mh, xyz, smi):
    m2 = Chem.Mol(mh)
    conf = m2.GetConformer()
    for i, p in enumerate(xyz):
        conf.SetAtomPosition(i, p.tolist())
    Chem.AssignStereochemistryFrom3D(m2)
    return Chem.CanonSmiles(Chem.MolToSmiles(Chem.RemoveHs(m2))) == Chem.CanonSmiles(smi)


def energy(m):
    mh, best = best_geom(m)
    if best is None:
        return None, False
    Z = [a.GetAtomicNum() for a in mh.GetAtoms()]
    xyz = mh.GetConformer(best[1]).GetPositions()
    x, e = gfn2_opt(Z, xyz)
    return e * HART2KCAL, same_stereo(mh, x, Chem.MolToSmiles(m))


if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], sep='\t')
    out = []
    for _, r in d.iterrows():
        m = Chem.MolFromSmiles(r.smiles)
        v = Chem.RWMol(m)
        at = v.GetAtomWithIdx(int(r.inverted_atom))
        at.SetChiralTag(SPEC[1] if at.GetChiralTag() == SPEC[0] else SPEC[0])
        try:
            e0, k0 = energy(m)
            e1, k1 = energy(v.GetMol())
            dE = None if e0 is None or e1 is None else e0 - e1
        except Exception as ex:
            e0 = e1 = dE = None
            k0 = k1 = False
        out.append((r.qid, r.dE, dE, k0, k1))
        print(r.qid, r.dE, None if dE is None else round(dE, 1), k0, k1, flush=True)
    pd.DataFrame(out, columns=['qid', 'dE_mmff', 'dE_gfn2', 'recorded_stereo_kept', 'inverted_stereo_kept']).to_csv(
        sys.argv[2], sep='\t', index=False)
