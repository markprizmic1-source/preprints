"""Lopez's window problem SW(u, w, A) (erdos-195-197.tex, 'The block layout cannot be completed'):
the list has placed exactly the integers in (-A, u) and now lists the whole block W = [u, w) before anything else.
A 4AP is DECIDED BY THE WINDOW if >= 2 terms are in W, <= 1 was listed before, <= 1 comes after.
SW asks for an order of W with no decided 4AP monotone.
Before-terms are listed first, after-terms last, W free.  Eager transitivity on W.
"""
import sys, time, itertools
from pysat.solvers import Cadical153
from pysat.formula import IDPool


def sw_clauses(u, w, A, ignore=()):
    Wset = range(u, w)
    def cls_of(x):
        if u <= x < w: return 'W'
        if -A < x < u: return 'B'
        return 'F'
    pool = IDPool()
    def o(a, b):
        return pool.id((a, b)) if a < b else -pool.id((b, a))
    clauses = []
    seen = set()
    lo, hi = -A - 3 * (w - u) - 5, w + 3 * (w - u) + 5
    # enumerate APs with >= 2 terms in W: pick two W terms (x_i, x_j) and their roles
    for a in range(u, w):
        for b in range(a + 1, w):
            g = b - a
            for (i, j) in itertools.combinations(range(4), 2):
                if g % (j - i): continue
                d = g // (j - i)
                x0 = a - i * d
                ap = tuple(x0 + k * d for k in range(4))
                if ap in seen: continue
                seen.add(ap)
                if ap in ignore: continue
                cs = [cls_of(x) for x in ap]
                if cs.count('W') < 2 or cs.count('B') > 1 or cs.count('F') > 1: continue
                for seq in (ap, ap[::-1]):
                    c = [cls_of(x) for x in seq]
                    # pattern must be B? W+ F?
                    pat = ''.join(c)
                    core = pat.strip('B') if pat.startswith('B') else pat
                    if pat.count('B') == 1 and not pat.startswith('B'): continue
                    if pat.count('F') == 1 and not pat.endswith('F'): continue
                    ws = [x for x in seq if cls_of(x) == 'W']
                    clauses.append([-o(ws[k], ws[k + 1]) for k in range(len(ws) - 1)])
    n = w - u
    els = list(range(u, w))
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = els[i], els[j], els[k]
                clauses.append([-o(a, b), -o(b, c), o(a, c)])
                clauses.append([o(a, b), o(b, c), -o(a, c)])
    return pool, clauses, len(seen)


def solve_sw(u, w, A, ignore=()):
    pool, cls, nap = sw_clauses(u, w, A, ignore)
    s = Cadical153(bootstrap_with=cls)
    ok = s.solve()
    order = None
    if ok:
        m = set(l for l in s.get_model() if l > 0)
        import functools
        def before(a, b):
            if a < b: return pool.id((a, b)) in m
            return pool.id((b, a)) not in m
        order = sorted(range(u, w), key=functools.cmp_to_key(lambda a, b: -1 if before(a, b) else 1))
    s.delete()
    return ok, order


def check_order(u, w, A, order, ignore=()):
    """independent brute-force check: no decided 4AP monotone"""
    pos = {x: i for i, x in enumerate(order)}
    def p(x):
        if u <= x < w: return pos[x]
        if -A < x < u: return -1
        return len(order)
    def cl(x):
        return 'W' if u <= x < w else ('B' if -A < x < u else 'F')
    bad = []
    for x0 in range(-A - 3 * w, w + 1):
        for d in range(1, 2 * w):
            ap = [x0 + k * d for k in range(4)]
            if ap[3] > 4 * w: break
            cs = [cl(x) for x in ap]
            if cs.count('W') < 2 or cs.count('B') > 1 or cs.count('F') > 1: continue
            if tuple(ap) in ignore: continue
            ps = [p(x) for x in ap]
            # ties only occur among B/F singletons (at most one each), so strict check is fine
            if all(ps[k] < ps[k + 1] for k in range(3)) or all(ps[k] > ps[k + 1] for k in range(3)):
                bad.append(tuple(ap))
    return bad


if __name__ == '__main__':
    for spec in sys.argv[1:]:
        u, w, A = map(int, spec.split(','))
        t0 = time.time()
        ok, order = solve_sw(u, w, A)
        extra = ''
        if ok:
            extra = f'  independent check: {len(check_order(u, w, A, order))} monotone decided 4APs'
        print(f'SW({u},{w},{A}): {"SOLVABLE" if ok else "NO SOLUTION"} ({time.time()-t0:.1f}s){extra}', flush=True)
