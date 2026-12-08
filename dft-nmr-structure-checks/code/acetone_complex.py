"""Explicit-solvent check for the C-4 hydroxyl of phaeocauline H isomers A and B: one acetone molecule hydrogen-bonded
to OH-4 is added to each of the two main conformers (>=96% of each population), the complex is optimized with GFN2-xTB,
and B3LYP/6-31G* GIAO shieldings are computed for the complex (acetone atoms then ignored). Output:
runs/phaeoH_acetone/<label>_c<i>.json with the solute shieldings in the original atom order. Run from data/."""
import json, os, sys, numpy as np, warnings; warnings.filterwarnings('ignore')
from rdkit import Chem
from rdkit.Chem import AllChem
from pyscf import gto, dft
from pyscf.prop import nmr
from pyscf.data.elements import ELEMENTS
from pipe import gfn2_opt
label, ci = sys.argv[1], int(sys.argv[2])
r = json.load(open(f'runs/phaeoH_bicLE/{label}.json')); c = r['confs'][ci]
Z = list(r['Z']); X = np.array(c['xyz'])
# hydroxyl H: hydrogen whose nearest atom is oxygen
hs = [i for i, z in enumerate(Z) if z == 1]
def nearest(i): d = np.linalg.norm(X - X[i], axis=1); d[i] = 9; return int(np.argmin(d))
hO = [h for h in hs if Z[nearest(h)] == 8][0]; oO = nearest(hO)
u = (X[hO] - X[oO]); u /= np.linalg.norm(u)
ac = Chem.AddHs(Chem.MolFromSmiles('CC(C)=O')); AllChem.EmbedMolecule(ac, randomSeed=1); AllChem.MMFFOptimizeMolecule(ac)
A = ac.GetConformer().GetPositions(); za = [a.GetAtomicNum() for a in ac.GetAtoms()]
io = za.index(8); ic = [n.GetIdx() for n in ac.GetAtomWithIdx(io).GetNeighbors()][0]
v = A[io] - A[ic]; v /= np.linalg.norm(v)   # C->O direction; want O pointing back at the hydroxyl H: align -v with u... i.e. v with -u
def rot(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); k = np.cross(a, b); s = np.linalg.norm(k); cth = np.dot(a, b)
    if s < 1e-8: return np.eye(3) if cth > 0 else -np.eye(3)
    k /= s; K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + s * K + (1 - cth) * K @ K
Rm = rot(v, -u); A2 = (A - A[io]) @ Rm.T + X[hO] + 1.9 * u
Zc = Z + za; Xc = np.vstack([X, A2])
Xo, e = gfn2_opt(Zc, Xc)
dOH = np.linalg.norm(Xo[hO] - Xo[len(Z) + io])
mol = gto.M(atom=[(ELEMENTS[z], tuple(p)) for z, p in zip(Zc, Xo)], basis='6-31g*', verbose=0)
mf = dft.RKS(mol).density_fit(); mf.xc = 'b3lyp'; mf.conv_tol = 1e-9; mf.kernel()
s = nmr.RKS(mf).kernel()
os.makedirs('runs/phaeoH_acetone', exist_ok=True)
json.dump({'sigma': [float(np.trace(x) / 3) for x in s[:len(Z)]], 'xyz': Xo[:len(Z)].tolist(), 'H_O_acetone_dist': float(dOH)},
          open(f'runs/phaeoH_acetone/{label}_c{ci}.json', 'w'))
print(label, ci, 'H...O(acetone) %.2f A' % dOH, flush=True)
