"""Write the seam CNF from encoder 1 (mw.py via seamvar.inst), its variable map, and CaDiCaL's DRAT proof;
then compare the CNF (through the map) with encoder 2 as clause sets."""
import sys, os, time, shutil, hashlib
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from seamvar import inst
from mw import mw_clauses
from pysat.solvers import Cadical153
from pysat import solvers as _sv
from seam_enc2 import build
NK, PK, X, Y = map(int, sys.argv[1].split(','))
base = f'seam_{NK}_{PK}_{X}_{Y}'
cls, wins = inst(NK, PK, X, Y, 'NP')
pool, cl, forced = mw_clauses(cls, wins)
assert not forced
nv = pool.top
with open(base + '.map', 'w') as f:
    for v in range(1, nv + 1):
        a, b = pool.obj(v); f.write(f'{v} {a} {b}\n')
with open(base + '.cnf', 'w') as f:
    f.write(f'p cnf {nv} {len(cl)}\n')
    for c in cl: f.write(' '.join(map(str, c)) + ' 0\n')
t0 = time.time()
s = Cadical153(bootstrap_with=cl, with_proof=True)
ok = s.solve()
print(f'{base}: {"SAT" if ok else "UNSAT"} ({time.time()-t0:.1f}s), {nv} vars, {len(cl)} clauses')
if not ok:
    _sv.pysolvers.flushpr(s.prfp); s.prfile.seek(0)
    with open(base + '.drat', 'wb') as g: shutil.copyfileobj(s.prfile, g, 1 << 24)
s.delete()
# encoder agreement
mp = {}
for line in open(base + '.map'):
    v, a, b = map(int, line.split()); mp[v] = (a, b)
c1 = set()
for c in cl:
    c1.add(frozenset((mp[abs(l)][0], mp[abs(l)][1], 1 if l > 0 else -1) for l in c))
c2 = build(NK, PK, X, Y)
print(f'  encoder agreement: enc1 {len(c1)} distinct clauses, enc2 {len(c2)}; identical: {c1 == c2}')
if ok is False:
    h = hashlib.sha256(open(base + '.drat', 'rb').read()).hexdigest()[:16]
    print(f'  proof bytes {os.path.getsize(base + ".drat")}, sha256(16) {h}')
