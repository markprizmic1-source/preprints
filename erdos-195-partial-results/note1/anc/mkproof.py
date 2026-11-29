"""Write the SW(u,w,A) CNF in DIMACS and (if UNSAT) the solver's DRAT proof.
usage: python3 mkproof.py u,w,A outbase
"""
import sys, time, shutil, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sw import sw_clauses
from pysat.solvers import Cadical153
u, w, A = map(int, sys.argv[1].split(','))
out = sys.argv[2]
t0 = time.time()
pool, cls, nap = sw_clauses(u, w, A)
nv = pool.top
with open(out + '.map', 'w') as f:          # variable v means 'a listed before b' (a < b)
    for v in range(1, nv + 1):
        a, b = pool.obj(v)
        f.write(f'{v} {a} {b}\n')
with open(out + '.cnf', 'w') as f:
    f.write(f'p cnf {nv} {len(cls)}\n')
    for c in cls:
        f.write(' '.join(map(str, c)) + ' 0\n')
s = Cadical153(bootstrap_with=cls, with_proof=True)
del cls                                      # the solver has its own copy; frees ~half the memory
import gc; gc.collect()
ok = s.solve()
print(f'SW({u},{w},{A}): {"SAT" if ok else "UNSAT"} in {time.time()-t0:.0f}s', flush=True)
from pysat import solvers as _sv
if not ok:
    _sv.pysolvers.flushpr(s.prfp)          # flush the solver's C-level proof buffer
    s.prfile.seek(0)
    with open(out + '.drat', 'wb') as g:
        shutil.copyfileobj(s.prfile, g, 1 << 24)
else:
    m = set(l for l in s.get_model() if l > 0)
    import functools
    from sw import check_order
    def before(a, b):
        return pool.id((a, b)) in m if a < b else pool.id((b, a)) not in m
    order = sorted(range(u, w), key=functools.cmp_to_key(lambda a, b: -1 if before(a, b) else 1))
    with open(out + '.order', 'w') as g:
        g.write(' '.join(map(str, order)) + '\n')
    print(f'  order saved; independent check: {len(check_order(u, w, A, order))} monotone decided 4APs', flush=True)
s.delete()
