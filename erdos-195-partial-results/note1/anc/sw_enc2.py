"""Second, independent encoder for Lopez's window problem SW(u, w, A).

Written from the definition, without reusing sw.py:
  listing = [everything in (-A, u)] , then W = [u, w) in a free order, then everything else.
  A 4AP is decided by W if >= 2 terms lie in W, <= 1 term in B = (-A, u), <= 1 term in F = Z \\ (B u W).
  Monotone (in either direction) iff, reading the AP in that direction, positions strictly increase,
  where B-terms sit at -infinity and F-terms at +infinity.
Variables: one per unordered pair {a, b} of W, a < b, true iff a is listed before b.
Clauses are returned as frozensets of (a, b, sign) with a < b, sign = +1 for 'a before b'.
"""


def lit(x, y):
    """literal 'x listed before y'"""
    return (x, y, 1) if x < y else (y, x, -1)


def neg(l):
    return (l[0], l[1], -l[2])


def encode_iter(u, w, A, stats=None):
    """yield the clauses one at a time (duplicates possible); stats['decided'] counts decided APs"""
    def cls(x):
        if u <= x < w:
            return 'W'
        if -A < x < u:
            return 'B'
        return 'F'
    # every AP with two terms in W has |d| <= w - u - 1 and first term >= u - 3(w - u)
    span = w - u
    for d in range(1, span):
        for x0 in range(u - 3 * d, w):
            ap = [x0 + k * d for k in range(4)]
            if ap[0] >= w:
                break
            c = [cls(x) for x in ap]
            if c.count('W') < 2 or c.count('B') > 1 or c.count('F') > 1:
                continue
            if stats is not None:
                stats['decided'] = stats.get('decided', 0) + 1
            for seq in (ap, ap[::-1]):
                cs = [cls(x) for x in seq]
                # positions strictly increasing is possible only with B (if any) first and F (if any) last
                ok = True
                for i, ci in enumerate(cs):
                    if ci == 'B' and i != 0:
                        ok = False
                    if ci == 'F' and i != 3:
                        ok = False
                if not ok:
                    continue
                ws = [x for x in seq if cls(x) == 'W']
                # monotone iff ws[0] before ws[1] before ... ; forbid it
                yield frozenset(neg(lit(ws[i], ws[i + 1])) for i in range(len(ws) - 1))
    # transitivity of the order on W
    els = list(range(u, w))
    n = len(els)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = els[i], els[j], els[k]
                yield frozenset([neg(lit(a, b)), neg(lit(b, c)), lit(a, c)])
                yield frozenset([lit(a, b), lit(b, c), neg(lit(a, c))])


def encode(u, w, A):
    st = {}
    out = set(encode_iter(u, w, A, st))
    return out, st.get('decided', 0)
