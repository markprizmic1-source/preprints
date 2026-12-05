import os
"""TD-DFT ECD (B3LYP/6-31G*, density-fitted) for stored conformers or a SMILES.
Usage: ecd.py run <name> <label> <ci> [nstates]   -> runs/<name>_ecd/<label>_c<ci>.json
       ecd.py smiles <tag> <SMILES> [nstates]      -> runs/ecd_test/<tag>.json (GFN2 geometry, 1 conformer)
Rotatory strengths: R = sum_k <0|mu_k|n> <n|m_k|0>, length gauge, PySCF conventions (sign calibrated on (1R)-camphor)."""
import sys, os, json, time, numpy as np, warnings; warnings.filterwarnings('ignore')
from pyscf import gto, dft, tdscf
from pyscf.data.elements import ELEMENTS

def run(Z, X, nstates):
    mol = gto.M(atom=[(ELEMENTS[z], tuple(p)) for z, p in zip(Z, X)], basis=os.environ.get('BASIS','6-31g*'), verbose=0)
    mf = dft.RKS(mol).density_fit(); mf.xc = 'b3lyp'; mf.conv_tol = 1e-9; mf.kernel()
    td = tdscf.TDA(mf); td.nstates = nstates; td.kernel()
    e = np.array(td.e) * 27.211386                       # eV
    mu = np.array(td.transition_dipole())                 # (n,3) a.u.
    m = np.array(td.transition_magnetic_dipole())         # (n,3) a.u. (PySCF convention)
    R = np.einsum('ij,ij->i', mu, m)                      # a.u.; sign calibrated externally
    f = 2 / 3 * (e / 27.211386) * np.einsum('ij,ij->i', mu, mu)
    return {'eV': e.tolist(), 'nm': (1239.84193 / e).tolist(), 'R': R.tolist(), 'f': f.tolist()}

if __name__ == '__main__':
    mode = sys.argv[1]; t = time.time()
    if mode == 'run':
        name, lab, ci = sys.argv[2], sys.argv[3], int(sys.argv[4]); ns = int(sys.argv[5]) if len(sys.argv) > 5 else 20
        r = json.load(open(f'runs/{name}/{lab}.json')); c = r['confs'][ci]
        out = run(r['Z'], np.array(c['xyz']), ns); os.makedirs(f'runs/{name}_ecd', exist_ok=True)
        json.dump(out, open(f'runs/{name}_ecd/{lab}_c{ci}' + ('_' + os.environ['BASIS'] if 'BASIS' in os.environ else '') + '.json', 'w'))
    else:
        from rdkit import Chem
        from rdkit.Chem import AllChem
        from pipe import gfn2_opt
        tag, smi = sys.argv[2], sys.argv[3]; ns = int(sys.argv[4]) if len(sys.argv) > 4 else 10
        m = Chem.AddHs(Chem.MolFromSmiles(smi)); AllChem.EmbedMolecule(m, randomSeed=1); AllChem.MMFFOptimizeMolecule(m)
        Z = [a.GetAtomicNum() for a in m.GetAtoms()]; X, _ = gfn2_opt(Z, m.GetConformer().GetPositions())
        out = run(Z, X, ns); os.makedirs('runs/ecd_test', exist_ok=True); json.dump(out, open(f'runs/ecd_test/{tag}' + ('_' + os.environ['BASIS'] if 'BASIS' in os.environ else '') + '.json', 'w'))
    for nm, R, f in zip(out['nm'], out['R'], out['f']): print(f'  {nm:6.1f} nm  f={f:.4f}  R={R:+.5f}')
    print('done %.0fs' % (time.time() - t), flush=True)
