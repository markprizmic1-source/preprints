import json, sys, time, numpy as np, warnings; warnings.filterwarnings('ignore')
from pyscf import gto, dft
from pyscf.prop import nmr
from pyscf.data.elements import ELEMENTS
name, label, ci = sys.argv[1], sys.argv[2], int(sys.argv[3]); xc = 'b3lyp'; import os; basis = os.environ.get('BASIS', '6-31g*')
r = json.load(open(f'runs/{name}/{label}.json')); c = r['confs'][ci]
mol = gto.M(atom=[(ELEMENTS[z], tuple(p)) for z, p in zip(r['Z'], c['xyz'])], basis=basis, verbose=0)
t = time.time(); mf = dft.RKS(mol).density_fit(); mf.xc = xc; mf.conv_tol = 1e-9; e = mf.kernel(); t1 = time.time() - t
t = time.time(); s = nmr.RKS(mf).kernel(); t2 = time.time() - t
out = f'runs/{name}_hyb/{label}_c{ci}_{xc}_{basis}.json'
import os; os.makedirs(f'runs/{name}_hyb', exist_ok=True)
json.dump({'sigma': [float(np.trace(x) / 3) for x in s], 'e': float(e), 'tscf': t1, 'tnmr': t2}, open(out, 'w'))
print(label, ci, xc, basis, 'scf %.0fs nmr %.0fs' % (t1, t2), flush=True)
