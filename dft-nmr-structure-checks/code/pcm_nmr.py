"""B3LYP/6-31G* GIAO shieldings with a PCM(acetone)-polarized reference: SCF with PCM, then the NMR response
evaluated with the gas-phase operator using the solvated orbitals (PySCF has no PCM response for NMR)."""
import json, sys, os, time, numpy as np, warnings; warnings.filterwarnings('ignore')
from pyscf import gto, dft
from pyscf.prop import nmr
from pyscf.data.elements import ELEMENTS
name, lab, ci = sys.argv[1], sys.argv[2], int(sys.argv[3]); eps = float(sys.argv[4]) if len(sys.argv) > 4 else 20.7
r = json.load(open(f'runs/{name}/{lab}.json')); c = r['confs'][ci]
mol = gto.M(atom=[(ELEMENTS[z], tuple(p)) for z, p in zip(r['Z'], c['xyz'])], basis='6-31g*', verbose=0)
t = time.time()
mfs = dft.RKS(mol).density_fit().PCM(); mfs.with_solvent.eps = eps; mfs.xc = 'b3lyp'; mfs.conv_tol = 1e-9; e = mfs.kernel()
mf = dft.RKS(mol).density_fit(); mf.xc = 'b3lyp'; mf.grids.build()
mf.mo_coeff, mf.mo_occ, mf.mo_energy, mf.e_tot, mf.converged = mfs.mo_coeff, mfs.mo_occ, mfs.mo_energy, mfs.e_tot, True
s = nmr.RKS(mf).kernel()
os.makedirs(f'runs/{name}_pcm', exist_ok=True)
json.dump({'sigma': [float(np.trace(x) / 3) for x in s], 'e': float(e), 'eps': eps, 't': time.time() - t},
          open(f'runs/{name}_pcm/{lab}_c{ci}_b3lyp_6-31g*.json', 'w'))
print(name, lab, ci, 'done %.0fs' % (time.time() - t), flush=True)
