#!/usr/bin/env python3
"""SAT encoding: does a cubic graph on n vertices with girth >= 7 and diameter <= 4 exist?

Root 0, BFS tree to depth 3 fixed (girth >= 7 forces it to be a tree):
  L1 = 1..3, L2 = 4..9, L3 = 10..21, L4 = 22..n-1  (n-22 vertices).
Free edges only inside L3 u L4. Short cycles (3,4,5,6) banned directly;
diameter <= 4 via meet-in-the-middle on dist<=2 variables.
Symmetry breaking: L4 rows (adjacency to L3) lex non-increasing.
Usage: enc.py n out.cnf
"""
import sys, itertools
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType

n = int(sys.argv[1]); out = sys.argv[2]; KMAX = int(sys.argv[3])
L1 = [1, 2, 3]; L2 = list(range(4, 10)); L3 = list(range(10, 22)); L4 = list(range(22, n))
parent = {}
for i, a in enumerate(L1): parent[a] = 0
for i, b in enumerate(L2): parent[b] = L1[i // 2]
for i, c in enumerate(L3): parent[c] = L2[i // 2]
branch = {}
for v in L1 + L2 + L3:
    x = v
    while parent[x] != 0: x = parent[x]
    branch[v] = x

pool = IDPool(); cnf = CNF()
TRUE, FALSE = 'T', 'F'
E = {}
for u in range(n):
    for v in range(u + 1, n):
        if parent.get(v) == u or parent.get(u) == v:
            E[(u, v)] = TRUE
        elif u in L3 + L4 and v in L3 + L4:
            if u in L3 and v in L3 and branch[u] == branch[v]:
                E[(u, v)] = FALSE
            else:
                E[(u, v)] = pool.id(('e', u, v))
        else:
            E[(u, v)] = FALSE
def e(u, v):
    return E[(u, v) if u < v else (v, u)]

def add(cl):
    """add clause with constants; skip if satisfied"""
    out_cl = []
    for lit in cl:
        if lit == TRUE: return
        if lit == FALSE: continue
        if isinstance(lit, tuple):  # ('not', x)
            x = lit[1]
            if x == TRUE: continue
            if x == FALSE: return
            out_cl.append(-x)
        else:
            out_cl.append(lit)
    if not out_cl:
        raise SystemExit('empty clause: trivially UNSAT')
    cnf.append(out_cl)
def NOT(x): return ('not', x)

# degrees
for v in L3 + L4:
    lits = [e(v, u) for u in L3 + L4 if u != v]
    lits = [l for l in lits if l not in (TRUE, FALSE)]
    k = 2 if v in L3 else 3
    enc = CardEnc.equals(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter)
    cnf.extend(enc.clauses)
for w in L4:
    add([e(w, x) for x in L3])  # at least one L3 neighbour

# P2(x,y) <-> OR_a e(x,a) & e(a,y)
P2 = {}
def p2(x, y):
    return P2[(x, y) if x < y else (y, x)]
for x in range(n):
    for y in range(x + 1, n):
        terms = []
        for a in range(n):
            if a in (x, y): continue
            ea, eb = e(x, a), e(a, y)
            if ea == FALSE or eb == FALSE: continue
            if ea == TRUE and eb == TRUE:
                terms = TRUE; break
            t = pool.id(('t', x, a, y))
            # t <-> ea & eb
            add([NOT(t), ea]); add([NOT(t), eb]); add([t, NOT(ea), NOT(eb)])
            terms.append(t)
        if terms == TRUE:
            P2[(x, y)] = TRUE
        elif not terms:
            P2[(x, y)] = FALSE
        else:
            p = pool.id(('p2', x, y))
            add([NOT(p)] + terms)
            for t in terms: add([p, NOT(t)])
            P2[(x, y)] = p

V = range(n)
# no triangles: e(x,y) & P2(x,y) impossible (P2 via a common neighbour)
for x in V:
    for y in range(x + 1, n):
        add([NOT(e(x, y)), NOT(p2(x, y))])
# no 4-cycles: at most one common neighbour (pairwise on t vars)
for x in V:
    for y in range(x + 1, n):
        ts = []
        for a in V:
            if a in (x, y): continue
            ea, eb = e(x, a), e(a, y)
            if ea == FALSE or eb == FALSE: continue
            ts.append(TRUE if (ea == TRUE and eb == TRUE) else pool.id(('t', x, a, y)))
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                add([NOT(ts[i]), NOT(ts[j])])
# no 5-cycles: not (P2(u,b) & P2(u,c) & e(b,c))
for u in V:
    for b in V:
        if b == u: continue
        for c in range(b + 1, n):
            if c == u: continue
            add([NOT(p2(u, b)), NOT(p2(u, c)), NOT(e(b, c))])
# no 6-cycles: for each non-adjacent (u,c): at most one neighbour b of c with P2(u,b)
# (if u~c, two such paths would give a 4-cycle, already banned; and P2(u,b) could route via c)
for u in V:
    for c in V:
        if c == u: continue
        euc = e(u, c)
        if euc == TRUE: continue
        ys = []
        for b in V:
            if b in (u, c): continue
            pb, ebc = p2(u, b), e(b, c)
            if pb == FALSE or ebc == FALSE: continue
            if pb == TRUE and ebc == TRUE: ys.append(TRUE); continue
            y = pool.id(('y', u, b, c))
            add([NOT(y), pb]); add([NOT(y), ebc]); add([y, NOT(pb), NOT(ebc)])
            ys.append(y)
        for i in range(len(ys)):
            for j in range(i + 1, len(ys)):
                add([euc, NOT(ys[i]), NOT(ys[j])])
# D2(x,y) = e or P2  (dist <= 2)
def d2(x, y):
    a, b = e(x, y), p2(x, y)
    if a == TRUE or b == TRUE: return TRUE
    if a == FALSE: return b
    if b == FALSE: return a
    k = ('d2', min(x, y), max(x, y))
    if k not in pool.obj2id:
        d = pool.id(k)
        add([NOT(d), a, b]); add([d, NOT(a)]); add([d, NOT(b)])
    return pool.id(k)
# diameter <= 4: D2(u,v) or exists b: D2(u,b) & D2(b,v)
for u in V:
    for v in range(u + 1, n):
        cl = [d2(u, v)]
        if cl[0] == TRUE: continue
        sat = False
        for b in V:
            if b in (u, v): continue
            p, q = d2(u, b), d2(b, v)
            if p == FALSE or q == FALSE: continue
            if p == TRUE and q == TRUE: sat = True; break
            z = pool.id(('z', u, b, v))
            add([NOT(z), p]); add([NOT(z), q])
            cl.append(z)
        if not sat: add(cl)

# ---- root maximises e33: every vertex u has at most KMAX edges inside its distance-3 layer ----
from pysat.card import CardEnc, EncType
T3 = {}
for u in V:
    for x in V:
        if x == u: continue
        # x at distance exactly 3 from u (girth>=7): exists b with P2(u,b) & e(b,x), and not e(u,x), not P2(u,x)
        ex, px = e(u, x), p2(u, x)
        if ex == TRUE or px == TRUE: T3[(u, x)] = FALSE; continue
        terms = []
        for b in V:
            if b in (u, x): continue
            pb, ebx = p2(u, b), e(b, x)
            if pb == FALSE or ebx == FALSE: continue
            terms.append((pb, ebx))
        if not terms: T3[(u, x)] = FALSE; continue
        t = pool.id(('T3', u, x))
        # completeness: P2(u,b) & e(b,x) & !e(u,x) & !P2(u,x) -> t   (soundness not needed for an upper bound)
        for pb, ebx in terms:
            add([NOT(pb), NOT(ebx), ex, px, t])
        T3[(u, x)] = t
for u in V:
    ind = []
    for x in V:
        for y in range(x + 1, n):
            if u in (x, y): continue
            a, b, c = T3[(u, x)], T3[(u, y)], e(x, y)
            if FALSE in (a, b, c): continue
            z = pool.id(('I33', u, x, y))
            add([NOT(a), NOT(b), NOT(c), z])
            ind.append(z)
    if ind:
        cnf.extend(CardEnc.atmost(lits=ind, bound=KMAX, vpool=pool, encoding=EncType.seqcounter).clauses)

# symmetry breaking: rows of L4 over L3 columns lex non-increasing
def lex_geq(A, B):
    # A >=lex B, A,B lists of literals/constants (same length)
    eq_prev = TRUE
    for i, (a, b) in enumerate(zip(A, B)):
        # if eq_prev then a >= b  i.e. not(eq_prev & !a & b)
        add([NOT(eq_prev), a, NOT(b)])
        if i == len(A) - 1: break
        q = pool.id(('lexeq', id(A), i))
        # q -> eq_prev & (a == b) ; we only need: eq_prev & a==b -> q (q is "still equal")
        # sound direction for constraint: q must be true whenever prefix equal
        add([NOT(eq_prev), NOT(a), NOT(b), q]); add([NOT(eq_prev), a, b, q])
        eq_prev = q
rows = [[e(w, x) for x in L3] for w in L4]
for i in range(len(L4) - 1):
    lex_geq(rows[i], rows[i + 1])

cnf.to_file(out)
print(n, 'vars', pool.top, 'clauses', len(cnf.clauses))
import json
json.dump({'var': {str(x): [u, v] for (u, v), x in E.items() if x not in (TRUE, FALSE)},
           'true': [[u, v] for (u, v), x in E.items() if x == TRUE]}, open(out + '.map.json', 'w'))
