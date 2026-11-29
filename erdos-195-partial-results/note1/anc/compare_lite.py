"""Memory-light check that the DIMACS file a proof was checked against is exactly the clause set
of the independent encoder sw_enc2 (clauses as sets of 'a listed before b' literals).

usage: compare_lite.py u,w,A data/sw_u_w_A      (reads .cnf and .map)
The map is only a witness: any bijection v <-> pair works, since CNF o map == enc2 (as clause sets)
means the CNF is enc2 with its variables renamed.
"""
import sys, os, subprocess, time, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sw_enc2 import encode_iter

spec, base = sys.argv[1], sys.argv[2]
u, w, A = map(int, spec.split(','))
n = w - u
t0 = time.time()

def code(a, b, s):
    return 2 * ((a - u) * n + (b - u)) + (1 if s > 0 else 0)

# map: must be a bijection from 1..nv onto the pairs a < b of W
mp = {}
pairs = set()
with open(base + '.map') as f:
    for line in f:
        v, a, b = map(int, line.split())
        assert u <= a < b < w, (v, a, b)
        assert v not in mp and (a, b) not in pairs
        mp[v] = (a, b); pairs.add((a, b))
assert sorted(mp) == list(range(1, len(mp) + 1))
assert len(pairs) == n * (n - 1) // 2, 'map does not cover all pairs of W'
del pairs

f1 = base + '.canon1'; f2 = base + '.canon2'
with open(base + '.cnf') as f, open(f1, 'w') as g:
    hdr = f.readline().split()
    assert hdr[:2] == ['p', 'cnf'] and int(hdr[2]) == len(mp)
    ncl = 0
    for line in f:
        lits = list(map(int, line.split()))
        assert lits[-1] == 0
        cs = sorted(code(*mp[abs(l)], 1 if l > 0 else -1) for l in lits[:-1])
        g.write(' '.join(map(str, cs)) + '\n'); ncl += 1
    assert ncl == int(hdr[3])
st = {}
with open(f2, 'w') as g:
    for cl in encode_iter(u, w, A, st):
        g.write(' '.join(map(str, sorted(code(*l) for l in cl))) + '\n')
env = dict(os.environ, LC_ALL='C')
res = {}
for fn in (f1, f2):
    subprocess.run(['sort', '-u', '-S', '400M', '-T', os.path.dirname(base) or '.', '-o', fn + '.s', fn], env=env, check=True)
    os.remove(fn)
    h = hashlib.sha256(); k = 0
    with open(fn + '.s', 'rb') as f:
        for line in f:
            h.update(line); k += 1
    res[fn] = (k, h.hexdigest()[:16])
same = subprocess.run(['cmp', '-s', f1 + '.s', f2 + '.s']).returncode == 0
print(f'SW({u},{w},{A}): CNF {ncl} clauses / {len(mp)} vars -> {res[f1][0]} distinct (sha {res[f1][1]}); '
      f'enc2 {res[f2][0]} distinct (sha {res[f2][1]}), {st.get("decided", 0)} decided APs; '
      f'identical: {same}  ({time.time() - t0:.0f}s)', flush=True)
for fn in (f1, f2):
    os.remove(fn + '.s')
