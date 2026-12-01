"""Checks for the extension (Theorem 4): the two remaining families for large n.

  (E2) r odd, 1 <= s <= r+1:  eps_min = min{ s(r+2-s) g(r,r+1),  S8(r) },
       S8(r) = 2g(r-1,r) + g(r,r+1) + g(r+1,r+2)   (chain C(r-1) =2= A(r) -1- B(r+1) -1- D(r+2))
  (E1) r even, n-r <= s <= n-1 (a = n-s):  eps_min = min{ a(r+1-a) g(r,r+1), T2(r) } = T2(r) for r >= 4,
       T2(r) = 2g(r,r+1) + g(r+1,r+2) + g(r+2,r+3)   (chain A(r) =2= B(r+1) -1- D(r+2) -1- E(r+3))

The lower bounds hold for every n; they are attained once the chains fit:
  S8-chain exists iff n >= 6r+18-s (r >= 5), n >= 32-s (r = 3);  T2-chain exists iff s >= 6r+24.
Run:  python3 extended.py            (all checks)
"""
import math, random, sys
import networkx as nx

SQ2 = math.sqrt(2)
def g(a, b):
    """numerically stable g(a,b) = sqrt(a^2+b^2)/(a+b) - 1/sqrt2 = phi(delta^2)/sqrt2"""
    t = ((a - b) / (a + b)) ** 2
    return (t / (math.sqrt(1 + t) + 1)) / SQ2
def S8(r): return 2 * g(r - 1, r) + g(r, r + 1) + g(r + 1, r + 2)
def T2(r): return 2 * g(r, r + 1) + g(r + 1, r + 2) + g(r + 2, r + 3)
def alpha(r, s): return s * (r + 2 - s) * g(r, r + 1)
def alphap(r, a): return a * (r + 1 - a) * g(r, r + 1)

def lower_bound(n, m):
    """new lower bound in the two families (valid for all n), else None"""
    r, s = divmod(2 * m, n)
    if r < 3 or s == 0: return None
    if r % 2 == 1 and 1 <= s <= r + 1: return min(alpha(r, s), S8(r)), 'E2'
    if r % 2 == 0 and n - r <= s <= n - 1: return min(alphap(r, n - s), T2(r)), "E1"
    return None
def s8_fits(n, r, s): return n >= (32 - s if r == 3 else 6 * r + 18 - s)
def predict(n, m):
    """exact minimum when Theorem 4 determines it"""
    r, s = divmod(2 * m, n)
    lb = lower_bound(n, m)
    if lb is None: return None
    val, fam = lb
    if fam == 'E2':
        if r == 3 and s in (1, 4): return alpha(3, s), 'E2:hub'          # n >= 5 / 8 automatically in range
        if s8_fits(n, r, s): return S8(r), 'E2:S8-chain'
        return None
    if s >= 6 * r + 24: return T2(r), 'E1:T2-chain'
    return None

# ---------- 1. inequalities ----------
def check_inequalities(R=20000):
    bad = 0
    # local superadditivity on the windows used in the proofs
    def chain_ok(lo, hi):
        for x in range(lo, hi):
            for y in range(x + 1, hi + 1):
                if g(x, y) < sum(g(t - 1, t) for t in range(x + 1, y + 1)) - 1e-18: return False
        return True
    for r in range(3, R + 1):
        if r % 2 == 1:
            if not chain_ok(max(1, r - 2), r + 2): bad += 1; print('superadd fail E2', r)
            if not 3 * g(r, r + 2) > S8(r): bad += 1; print('3g(r,r+2) <= S8', r)
            if not 2 * g(r, r + 1) > g(r, r + 1) + g(r + 1, r + 2): bad += 1
            if r >= 5 and not S8(r) < (r + 1) * g(r, r + 1): bad += 1; print('S8 vs alpha', r)
        else:
            if r >= 4 and not chain_ok(r - 1, r + 3): bad += 1; print('superadd fail E1', r)
            if r >= 4 and not g(r - 1, r + 1) > T2(r): bad += 1; print('g(r-1,r+1) <= T2', r)
            if r >= 4 and not T2(r) < r * g(r, r + 1): bad += 1; print('T2 vs alpha', r)
            if not 2 * g(r + 1, r + 2) > g(r + 1, r + 2) + g(r + 2, r + 3): bad += 1
    # convexity threshold of h(u) = sqrt(1+tanh^2 u) - 1 : h'' >= 0 iff 2T^4+3T^2 <= 1
    T2c = (-3 + math.sqrt(17)) / 4
    qmax = (1 + math.sqrt(T2c)) / (1 - math.sqrt(T2c))
    print('inequalities r<=%d: failures %d;  superadditivity guaranteed for ratios <= %.4f' % (R, bad, qmax))
    print('  r=3: alpha(3,s) =', [round(alpha(3, s), 6) for s in range(1, 5)], ' S8(3) = %.6f' % S8(3))
    print('  r=4: alpha\'(4,a) =', [round(alphap(4, a), 6) for a in range(2, 5)], ' T2(4) = %.6f' % T2(4))
    return bad

# ---------- 2. constructions ----------
def realize(seq, rng):
    """connected simple graph with the given degree sequence (list), or None"""
    if sum(seq) % 2: return None
    k = len(seq)
    if k == 1: return nx.empty_graph(1) if seq[0] == 0 else None
    for _ in range(200):
        try:
            G = nx.random_degree_sequence_graph(seq, seed=rng.randint(0, 10**9), tries=20)
        except Exception:
            try: G = nx.havel_hakimi_graph(seq)
            except Exception: return None
        if nx.is_connected(G): return G
    G = nx.havel_hakimi_graph(seq)
    while not nx.is_connected(G):
        comps = list(nx.connected_components(G)); A, B = comps[0], comps[1]
        a1, a2 = next((u, v) for u, v in G.edges() if u in A); b1, b2 = next((u, v) for u, v in G.edges() if u in B)
        G.remove_edge(a1, a2); G.remove_edge(b1, b2); G.add_edge(a1, b1); G.add_edge(a2, b2)
    return G

def build_chain(blocks, links, rng):
    """blocks: list of (size, degree, nports); ports are distinct vertices except for size-1 blocks.
    links: list of ((i,pi),(j,pj)) joining port pi of block i to port pj of block j."""
    H = nx.Graph(); off = 0; ports = []
    for size, deg, npt in blocks:
        if size == 1:
            Gb = nx.empty_graph(1); pl = [0] * npt
            assert deg == npt
        else:
            seq = [deg] * (size - npt) + [deg - 1] * npt
            Gb = realize(seq, rng)
            if Gb is None: return None
            low = [v for v in Gb if Gb.degree(v) == deg - 1]
            pl = low[:npt]
        mp = {v: off + i for i, v in enumerate(Gb.nodes())}
        H.add_nodes_from(mp.values()); H.add_edges_from((mp[u], mp[v]) for u, v in Gb.edges())
        ports.append([mp[v] for v in pl]); off += size
    for (i, pi), (j, pj) in links:
        u, v = ports[i][pi], ports[j][pj]
        assert not H.has_edge(u, v)
        H.add_edge(u, v)
    return H

def s8_chain(n, r, s, rng):
    d = r + 4; b = r + 2
    a = 1 if r == 3 else r + 2
    c = b + 2 * d - s
    a += n - (a + b + c + d)              # put the slack into A (keeps parity: n = s mod 2)
    if a < (1 if r == 3 else r + 2) or (a % 2 == 0): return None
    if r == 3 and a == 1:
        blocks = [(c, r - 1, 2), (1, r, 3), (b, r + 1, 2), (d, r + 2, 1)]
    else:
        blocks = [(c, r - 1, 2), (a, r, 3), (b, r + 1, 2), (d, r + 2, 1)]
    links = [((0, 0), (1, 0)), ((0, 1), (1, 1)), ((1, 2), (2, 0)), ((2, 1), (3, 0))]
    return build_chain(blocks, links, rng)

def t2_chain(n, r, s, rng):
    a = n - s
    D = r + 3; E = r + 5 if (r + 5) % 2 == 1 else r + 4
    A = a + D + 2 * E
    B = n - A - D - E
    if B < r + 3 or B % 2 == 0: return None
    blocks = [(A, r, 2), (B, r + 1, 3), (D, r + 2, 2), (E, r + 3, 1)]
    links = [((0, 0), (1, 0)), ((0, 1), (1, 1)), ((1, 2), (2, 0)), ((2, 1), (3, 0))]
    return build_chain(blocks, links, rng)

def hub(n, r, s, rng):
    """r = 3, s in {1,4}: B = K_s, every B-vertex has r+2-s neighbours of degree r"""
    k = s * (r + 2 - s); q = n - s
    # x_v = number of B-neighbours of rest-vertex v (spread as evenly as possible)
    x = [k // q + (1 if i < k % q else 0) for i in range(q)]
    if max(x) > min(s, r): return None
    rest = realize([r - xi for xi in x], rng) if q > 1 else None
    if rest is None: return None
    H = nx.complete_graph(s)
    order = list(rest.nodes())
    mp = {v: s + i for i, v in enumerate(order)}
    H.add_edges_from((mp[u], mp[v]) for u, v in rest.edges())
    need = {b: r + 2 - s for b in range(s)}
    for v in order:
        want = r - rest.degree(v)
        for b in sorted(need, key=lambda b: -need[b])[:want]:
            H.add_edge(b, mp[v]); need[b] -= 1
    if any(need.values()) or not nx.is_connected(H): return None
    return H

def eps(G): return sum(g(G.degree(u), G.degree(v)) for u, v in G.edges())

def check_constructions(NMAX=150, seed=7):
    rng = random.Random(seed); ok = bad = 0; kinds = {}
    for n in range(8, NMAX + 1):
        for m in range(max(n + 3, (3 * n + 1) // 2), n * (n - 1) // 2):
            p = predict(n, m)
            if p is None: continue
            val, kind = p; r, s = divmod(2 * m, n)
            G = {'E2:S8-chain': s8_chain, 'E1:T2-chain': t2_chain, 'E2:hub': hub}[kind](n, r, s, rng)
            if G is None: bad += 1; print('no construction', n, m, kind); continue
            assert G.number_of_nodes() == n and G.number_of_edges() == m and nx.is_connected(G), (n, m, kind)
            e = eps(G)
            if abs(e - val) < 1e-12 * max(1, val) + 1e-15: ok += 1; kinds[kind] = kinds.get(kind, 0) + 1
            else: bad += 1; print('BAD', n, m, kind, e, val)
    print('constructions n<=%d: verified %d, bad %d, %s' % (NMAX, ok, bad, kinds))
    return bad

# ---------- 3. exhaustive data n <= 11 ----------
def check_data(files):
    bad = 0; cnt = 0; eq = 0
    for fn in files:
        for line in open(fn):
            m, best, exc, num, g6 = line.split(); m = int(m); exc = float(exc); n = ord(g6[0]) - 63
            if 2 * m < 3 * n or m < n + 3: continue
            lb = lower_bound(n, m)
            if lb is None: continue
            cnt += 1
            if exc < lb[0] - 1e-9: bad += 1; print('DATA VIOLATES LB', n, m, exc, lb)
            p = predict(n, m)
            if p is not None:
                if abs(p[0] - exc) > 1e-9: bad += 1; print('DATA != prediction', n, m, exc, p)
                else: eq += 1
    print('exhaustive data: %d (n,m) pairs in E1/E2, lower bound respected in all, %d exact predictions matched, failures %d' % (cnt, eq, bad))
    return bad

# ---------- 4. local search for counterexamples ----------
def search(trials=300, iters=3000, seed=3):
    rng = random.Random(seed); viol = 0; done = 0
    while done < trials:
        r = rng.choice([3, 4, 5, 6, 7])
        n = rng.randint(r + 4, 34)
        if r % 2:
            s = rng.randint(1, r + 1)
            if (s - n) % 2: continue
        else:
            a = rng.randint(1, r)
            s = n - a
            if s % 2 or s < 1: continue
        m = (r * n + s) // 2
        if m < n + 3 or m > n * (n - 1) // 2 - 1: continue
        G = nx.gnm_random_graph(n, m, seed=rng.randint(0, 10**9))
        if not nx.is_connected(G): continue
        done += 1
        lb = lower_bound(n, m)[0]
        cur = eps(G); T = 0.02
        edges = list(G.edges())
        for it in range(iters):
            u, v = rng.choice(edges); x, y = rng.sample(range(n), 2)
            if G.has_edge(x, y): continue
            G.remove_edge(u, v); G.add_edge(x, y)
            if not nx.is_connected(G): G.remove_edge(x, y); G.add_edge(u, v); continue
            c = eps(G)
            if c <= cur or rng.random() < math.exp((cur - c) / T): cur = c; edges = list(G.edges())
            else: G.remove_edge(x, y); G.add_edge(u, v)
            T *= 0.998
        if cur < lb - 1e-12: viol += 1; print('VIOLATION', n, m, r, s, cur, lb)
    print('local search: %d instances (E1/E2, n<=34), violations %d' % (done, viol))
    return viol

if __name__ == '__main__':
    import glob, os
    here = os.path.dirname(os.path.abspath(__file__))
    tot = check_inequalities(int(sys.argv[1]) if len(sys.argv) > 1 else 20000)
    tot += check_data(sorted(glob.glob(os.path.join(here, '..', 'data', 'n*.txt'))))
    tot += check_constructions(int(sys.argv[2]) if len(sys.argv) > 2 else 150)
    tot += search()
    print('TOTAL FAILURES', tot)
