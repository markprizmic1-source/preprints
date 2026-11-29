"""Coordinator's independent encoder for SEAMV(NK, PK, X, Y), written from the definition:
time order: {0}, then W1 = -[1,NK), then W2 = [1,PK), then W3 = -[NK,X), then W4 = [PK,Y);
free order inside each block; all other integers unknown (APs touching them are ignored).
Forbid every monotone 4AP whose four terms all lie in S = {0} u W1 u W2 u W3 u W4.
usage: seamv_indep.py NK,PK,X,Y [solver]
"""
import sys, time, itertools
from pysat.solvers import Solver
NK, PK, X, Y = map(int, sys.argv[1].split(','))
name = sys.argv[2] if len(sys.argv) > 2 else 'g4'
blocks = [[0], list(range(-1, -NK, -1)), list(range(1, PK)), list(range(-NK, -X, -1)), list(range(PK, Y))]
blk = {}
for i, B in enumerate(blocks):
    for x in B: blk[x] = i
var = {}
def before(a, b):
    """literal for 'a listed before b' (None-free: returns True/False constants for cross-block)"""
    if blk[a] != blk[b]:
        return blk[a] < blk[b]
    if a < b: return var.setdefault((a, b), len(var) + 1)
    return -var.setdefault((b, a), len(var) + 1)
cls = []
def forbid(chain):
    """forbid chain[0] < chain[1] < chain[2] < chain[3] in time"""
    lits = []
    for a, b in zip(chain, chain[1:]):
        l = before(a, b)
        if l is True: continue
        if l is False: return          # this direction is impossible anyway
        lits.append(-l)
    if not lits: raise SystemExit('forced monotone AP %s: trivially UNSAT' % (chain,))
    cls.append(lits)
S = sorted(blk)
Sset = set(S)
lo, hi = S[0], S[-1]
nap = 0
for x0 in S:
    for d in range(1, hi - x0 + 1):
        ap = [x0 + k * d for k in range(4)]
        if ap[3] > hi: break
        if not all(x in Sset for x in ap): continue
        nap += 1
        forbid(ap); forbid(ap[::-1])
for B in blocks:
    for a, b, c in itertools.combinations(sorted(B), 3):
        A, Bv, C = var.setdefault((a, b), len(var) + 1), var.setdefault((b, c), len(var) + 1), var.setdefault((a, c), len(var) + 1)
        cls.append([-A, -Bv, C]); cls.append([A, Bv, -C])
t0 = time.time()
with Solver(name=name, bootstrap_with=cls) as s:
    r = s.solve()
print(f'SEAMV({NK},{PK},{X},{Y}) [{name}]: vars {len(var)} clauses {len(cls)} APs {nap} -> {"SAT" if r else "UNSAT"} ({time.time()-t0:.0f}s)', flush=True)
