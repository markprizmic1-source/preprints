"""Multi-window relaxation.  Elements are classified as
  'B'  : placed before all windows, internal order unknown (APs with >= 2 B-terms are ignored),
  'W1'..'Wk' : windows listed in this time order, each in a free order,
  'F'  : listed after all windows (APs with >= 2 F-terms ignored),
  'D'  : position unknown -> every AP containing a D-term is ignored (relaxation).
A 4AP with no D-term, <= 1 B-term, <= 1 F-term is forbidden to be monotone.
UNSAT  =>  no list realising this layout exists (the instance is a relaxation)."""
import sys, time, itertools, functools
from pysat.solvers import Cadical153
from pysat.formula import IDPool


def mw_clauses(cls, windows):
    """cls(x) -> 'B' | 'F' | 'D' | window index 1..k ; windows: list of sets in time order"""
    k = len(windows)
    pool = IDPool()
    def o(a, b):
        return pool.id((a, b)) if a < b else -pool.id((b, a))
    def rank(c):
        if c == 'B': return 0
        if c == 'F': return k + 1
        return c
    clauses, seen, forced = [], set(), []
    allw = sorted(set().union(*windows))
    for a, b in itertools.combinations(allw, 2):
        g = b - a
        for (i, j) in itertools.combinations(range(4), 2):
            if g % (j - i): continue
            d = g // (j - i)
            x0 = a - i * d
            ap = tuple(x0 + kk * d for kk in range(4))
            if ap in seen: continue
            seen.add(ap)
            cs = [cls(x) for x in ap]
            if 'D' in cs or cs.count('B') > 1 or cs.count('F') > 1: continue
            for seq in (ap, ap[::-1]):
                c = [cls(x) for x in seq]
                r = [rank(z) for z in c]
                if any(r[q] > r[q + 1] for q in range(3)): continue
                lits = [-o(seq[q], seq[q + 1]) for q in range(3) if c[q] == c[q + 1] and c[q] not in ('B', 'F')]
                if not lits:
                    forced.append(seq); clauses.append([])
                else:
                    clauses.append(lits)
    for Wn in windows:
        Wn = sorted(Wn); n = len(Wn)
        for i in range(n):
            for j in range(i + 1, n):
                for l in range(j + 1, n):
                    x, y, z = Wn[i], Wn[j], Wn[l]
                    clauses.append([-o(x, y), -o(y, z), o(x, z)])
                    clauses.append([o(x, y), o(y, z), -o(x, z)])
    return pool, clauses, forced


def solve(cls, windows):
    pool, cl, forced = mw_clauses(cls, windows)
    if forced:
        return False, None, forced
    s = Cadical153(bootstrap_with=cl)
    ok = s.solve()
    orders = None
    if ok:
        m = set(l for l in s.get_model() if l > 0)
        def before(a, b):
            return pool.id((a, b)) in m if a < b else pool.id((b, a)) not in m
        orders = [sorted(Wn, key=functools.cmp_to_key(lambda a, b: -1 if before(a, b) else 1)) for Wn in windows]
    s.delete()
    return ok, orders, forced


def brute_check(cls, windows, orders, lo, hi):
    k = len(windows)
    pos = {}
    for wi, od in enumerate(orders):
        for i, x in enumerate(od): pos[x] = (wi + 1, i)
    def p(x):
        c = cls(x)
        if c == 'B': return (0, 0)
        if c == 'F': return (k + 1, 0)
        return pos[x]
    bad = []
    for x0 in range(lo, hi + 1):
        for d in range(1, hi - lo + 1):
            ap = [x0 + q * d for q in range(4)]
            if ap[3] > hi: break
            cs = [cls(x) for x in ap]
            if 'D' in cs or cs.count('B') > 1 or cs.count('F') > 1: continue
            ps = [p(x) for x in ap]
            if all(ps[q] < ps[q + 1] for q in range(3)) or all(ps[q] > ps[q + 1] for q in range(3)):
                bad.append(tuple(ap))
    return bad


def seam_instance(W0, X, Y, t=1):
    """class-0 restriction of the shifted Theorem H layout across one seam (rescaled):
       B=(-t,t); W1 = -[t,W0) (N_k); W2 = [t,W0) (P_k); W3 = -[W0,X) (N_{k+1}, truncated);
       W4 = [W0,Y) (bottom of P_{k+1}); everything else unknown (D)."""
    W1 = set(range(-W0 + 1, -t + 1)); W2 = set(range(t, W0))
    W3 = set(range(-X + 1, -W0 + 1)); W4 = set(range(W0, Y))
    wins = [W1, W2, W3, W4]
    idx = {}
    for i, Wn in enumerate(wins):
        for x in Wn: idx[x] = i + 1
    def cls(x):
        if x in idx: return idx[x]
        if -t < x < t: return 'B'
        return 'D'
    return cls, wins


if __name__ == '__main__':
    for spec in sys.argv[1:]:
        W0, X, Y = map(int, spec.split(','))
        cls, wins = seam_instance(W0, X, Y)
        t0 = time.time()
        ok, orders, forced = solve(cls, wins)
        extra = ''
        if ok:
            bad = brute_check(cls, wins, orders, -4 * max(X, Y), 4 * max(X, Y))
            extra = f' independent check: {len(bad)} bad'
        elif forced:
            extra = f' forced: {forced[:3]}'
        print(f'SEAM(W0={W0}, N_k+1 to -{X}, P_k+1 to {Y}): {"SOLVABLE" if ok else "NO SOLUTION"} ({time.time()-t0:.1f}s){extra}', flush=True)
        if ok:
            open(f'seam_{W0}_{X}_{Y}.sol', 'w').write(repr(orders) + '\n')
