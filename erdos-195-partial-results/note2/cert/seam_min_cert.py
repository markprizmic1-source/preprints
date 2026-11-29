"""Minimal seam lemma, certified: no order of [8,35] with no monotone 4AP inside and z' before z
for all (z,z') = (2p+q, 3p+2q), p in [1,7], q in [0,7], z,z' in [8,35]. Writes CNF + DRAT (CaDiCaL 1.5.3)."""
import itertools, shutil, hashlib
from pysat.solvers import Cadical153
from pysat import solvers as _sv
lo, hi = 8, 35
els = list(range(lo, hi + 1)); var = {}
def v(a, b):
    if a < b: return var.setdefault((a, b), len(var) + 1)
    return -var.setdefault((b, a), len(var) + 1)
cls = []
for a, b, c in itertools.combinations(els, 3):  # a<b<c: both transitivity directions
    cls.append([-v(a, b), -v(b, c), v(a, c)]); cls.append([v(a, b), v(b, c), -v(a, c)])
for x0 in els:
    for d in range(1, hi):
        ap = [x0 + k * d for k in range(4)]
        if ap[3] > hi: break
        cls.append([-v(ap[0], ap[1]), -v(ap[1], ap[2]), -v(ap[2], ap[3])])
        cls.append([v(ap[0], ap[1]), v(ap[1], ap[2]), v(ap[2], ap[3])])
dem = 0
for p in range(1, 8):
    for q in range(0, 8):
        z, z2 = 2*p+q, 3*p+2*q
        if lo <= z and z2 <= hi: cls.append([v(z2, z)]); dem += 1
nv = len(var)
open('seam_min.cnf','w').write(f'p cnf {nv} {len(cls)}\n' + ''.join(' '.join(map(str,c))+' 0\n' for c in cls))
s = Cadical153(bootstrap_with=cls, with_proof=True); ok = s.solve()
print('vars', nv, 'clauses', len(cls), 'demands', dem, 'SAT' if ok else 'UNSAT')
if not ok:
    _sv.pysolvers.flushpr(s.prfp); s.prfile.seek(0)
    with open('seam_min.drat','wb') as g: shutil.copyfileobj(s.prfile, g)
    print('sha256(16)', hashlib.sha256(open('seam_min.drat','rb').read()).hexdigest()[:16])
