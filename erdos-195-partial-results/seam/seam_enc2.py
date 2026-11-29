"""Independent encoder for the seam instances (prove-4 agent; written from the definition, not from mw.py).
Layout (time order): 0 ; W1 = {-1..-(NK-1)} ; W2 = {1..PK-1} ; W3 = {-NK..-(X-1)} ; W4 = {PK..Y-1}.
Every other integer has unknown position: an AP containing one is ignored.  Windows are in free order.
A 4AP is monotone in a direction iff its positions strictly increase along that direction.
Variables: pair (a,b), a<b, same window, true iff a listed before b.  Clauses: frozensets of (a,b,sign)."""
def build(NK, PK, X, Y):
    W = [set(range(-NK + 1, 0)), set(range(1, PK)), set(range(-X + 1, -NK + 1)), set(range(PK, Y))]
    rank = {0: 0}
    for i, Wi in enumerate(W):
        for x in Wi:
            assert x not in rank
            rank[x] = i + 1
    lo, hi = -X, Y
    def lit(x, y):  # x before y
        return (x, y, 1) if x < y else (y, x, -1)
    out = set()
    for d in range(1, hi - lo + 1):
        for x0 in range(lo, hi - 3 * d + 1):
            ap = [x0 + k * d for k in range(4)]
            if any(t not in rank for t in ap):
                continue
            for seq in (ap, ap[::-1]):
                r = [rank[t] for t in seq]
                if any(r[k] > r[k + 1] for k in range(3)):
                    continue
                if any(r[k] == r[k + 1] == 0 for k in range(3)):
                    continue  # cannot happen: only one rank-0 element
                cl = frozenset((lambda l: (l[0], l[1], -l[2]))(lit(seq[k], seq[k + 1]))
                               for k in range(3) if r[k] == r[k + 1])
                out.add(cl)
    for Wi in W:
        s = sorted(Wi)
        for i in range(len(s)):
            for j in range(i + 1, len(s)):
                for k in range(j + 1, len(s)):
                    a, b, c = s[i], s[j], s[k]
                    out.add(frozenset([(a, b, -1), (b, c, -1), (a, c, 1)]))
                    out.add(frozenset([(a, b, 1), (b, c, 1), (a, c, -1)]))
    return out
