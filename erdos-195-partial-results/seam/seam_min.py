"""Coordinator's independent check of the minimal seam lemma (written from the statement only).
Claim: no order of Z3 = [8,35] has (a) no monotone 4AP inside Z3 and (b) z' before z for every
(z, z') = (2p+q, 3p+2q), p in [1,7], q in [0,7], with z, z' in Z3.
(b) comes from the AP (-q, p, z, z'): -q before p before z is forced by the block order.
"""
import itertools, sys
from pysat.solvers import Solver
lo, hi = 8, 35
els = list(range(lo, hi + 1))
var = {}
def v(a, b):           # literal "a before b"
    if a < b:
        return var.setdefault((a, b), len(var) + 1)
    return -var.setdefault((b, a), len(var) + 1)
cls = []
for a, b, c in itertools.permutations(els, 3):      # transitivity (redundant copies harmless)
    if a < b < c or True:
        cls.append([-v(a, b), -v(b, c), v(a, c)])
for x0 in els:
    for d in range(1, hi):
        ap = [x0 + k * d for k in range(4)]
        if ap[3] > hi: break
        cls.append([-v(ap[0], ap[1]), -v(ap[1], ap[2]), -v(ap[2], ap[3])])   # not increasing
        cls.append([-v(ap[3], ap[2]), -v(ap[2], ap[1]), -v(ap[1], ap[0])])   # not decreasing
dem = 0
for p in range(1, 8):
    for q in range(0, 8):
        z, z2 = 2 * p + q, 3 * p + 2 * q
        if lo <= z and z2 <= hi:
            cls.append([v(z2, z)]); dem += 1
print('vars', len(var), 'clauses', len(cls), 'demand pairs', dem)
for name in ['g4', 'cd15', 'mc', 'm22']:
    with Solver(name=name, bootstrap_with=cls) as s:
        print(name, 'SAT' if s.solve() else 'UNSAT')
# sanity: drop the demands -> must be SAT (2-adic order of [8,35] has no monotone 3AP)
cls2 = [c for c in cls if len(c) != 1]
with Solver(name='g4', bootstrap_with=cls2) as s:
    print('without demands:', 'SAT' if s.solve() else 'UNSAT')
# which demands matter: drop each demand individually
needed = []
units = [c for c in cls if len(c) == 1]
for i, u in enumerate(units):
    rest = cls2 + units[:i] + units[i + 1:]
    with Solver(name='cd15', bootstrap_with=rest) as s:
        if s.solve(): needed.append(u[0])
print('demands whose removal makes it SAT:', len(needed), 'of', len(units))
