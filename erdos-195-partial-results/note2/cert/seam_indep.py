# Red-team independent encoding of Theorem A part 1 (minimal seam form).
import itertools, sys
from pysat.solvers import Solver
L, H = 8, 35
E = list(range(L, H + 1))
vid = {}
def v(a, b):  # literal "a listed before b"
    if a < b:
        return vid.setdefault((a, b), len(vid) + 1)
    return -vid.setdefault((b, a), len(vid) + 1)
cl = []
for a, b, c in itertools.permutations(E, 3):
    cl.append([-v(a, b), -v(b, c), v(a, c)])
for x in E:
    for d in range(1, (H - x) // 3 + 1):
        t = [x, x + d, x + 2 * d, x + 3 * d]
        cl.append([-v(t[0], t[1]), -v(t[1], t[2]), -v(t[2], t[3])])
        cl.append([v(t[0], t[1]), v(t[1], t[2]), v(t[2], t[3])])
pairs = sorted({(2*p+q, 3*p+2*q) for p in range(1, 8) for q in range(0, 8)
                if 2*p+q >= 8 and 3*p+2*q <= 35})
print("pairs", len(pairs))
units = [[v(zp, z)] for z, zp in pairs]
for name, extra in [("with units", units), ("without units", [])]:
    with Solver(name="g4", bootstrap_with=cl + extra) as s:
        print(name, "SAT" if s.solve() else "UNSAT")
# necessity of each unit
nec = 0
for i in range(len(units)):
    with Solver(name="g4", bootstrap_with=cl + units[:i] + units[i+1:]) as s:
        nec += s.solve()
print("individually necessary units:", nec)
