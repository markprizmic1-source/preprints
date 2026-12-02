"""Independent exact verifier for the affine-dimension certificates (m = 4, 5).

For each additive code D' (binary dimension m, given as 8 coordinate subspaces of F_2^m), with
L = D'^perp (dim 16-m), we must show: no C subset of L with |C| = 512 has strength 4.

Facts used (see paper):
  * If such C exists, its indicator has Fourier support in {0} u Z, where Z = cosets v + D' all of
    whose elements have symbol weight >= 5 ("deep holes").  Parseval forces |Z| >= 2^(7-m) - 1.
  * A(x) = |C cap (C+x)| >= 0 for x in L, and A(0) = |C|;  |L| A(x) = |C|^2 + sum_{z in Z} a_z chi_z(x)
    with a_z = |hat 1_C(z)|^2 >= 0 and sum_z a_z = |L||C| - |C|^2.
  * Also A(x) <= |C| for every x.
  * Certificate: integers y_x >= 0, u_x >= 0 (x in L, x != 0) and mu with
        mu - sum_x y_x chi_z(x) + sum_x u_x chi_z(x) >= 0   for every deep-hole class z,
        |C|^2 sum_x y_x + (|L||C| - |C|^2)(sum_x u_x + mu) < 0.
    Summing y_x * |L|A(x) >= 0, u_x * |L|(|C| - A(x)) >= 0, and mu * (normalisation) gives 0 < 0.
Everything below is integer arithmetic.  No floating point, no LP solver.
"""
import sys, pickle, gzip, numpy as np

NC = 512


def code_words(elems, config, m):
    """All 2^m codewords of D' as 16-bit ints (coordinate i occupies bits 2i, 2i+1)."""
    cols = []
    for e in config:
        E = elems[e]
        cols += [E[0], E[1]] if len(E) == 3 else ([E[0], 0] if len(E) == 1 else [0, 0])
    words = []
    for msg in range(1 << m):
        v = 0
        for j, col in enumerate(cols):
            if bin(msg & col).count('1') & 1:
                v |= 1 << j
        words.append(v)
    return words, cols


def main(m, certfiles, codesfile):
    elems, codes = pickle.load(open(codesfile, 'rb'))
    certs = {}
    for f in certfiles:
        certs.update(pickle.load(gzip.open(f, 'rb')))
    V = np.arange(1 << 16, dtype=np.int64)
    wt = np.zeros(1 << 16, dtype=np.int64)
    for i in range(8):
        wt += ((V >> (2 * i)) & 3) != 0
    par = np.array([bin(i).count('1') & 1 for i in range(1 << 16)], dtype=np.int64)
    need = (1 << (7 - m)) - 1
    NL = 1 << (16 - m)
    ok_cert = ok_parseval = bad = 0
    for ci, config in enumerate(codes):
        words, cols = code_words(elems, config, m)
        # sanity: D' has dimension m and minimum weight >= 5
        assert len(set(words)) == (1 << m)
        assert min(wt[w] for w in words if w) >= 5
        # coset representative = min element of v + D'; coset min weight
        rep = V.copy()
        mw = wt.copy()
        for d in words:
            rep = np.minimum(rep, V ^ d)
            mw = np.minimum(mw, wt[V ^ d])
        deep_reps = np.unique(rep[mw >= 5])
        if len(deep_reps) < need:
            ok_parseval += 1
            continue
        c = certs.get(ci)
        if c is None:
            bad += 1
            print('missing certificate for code', ci)
            continue
        xs, ys, mu = c['x'], c['y'], c['mu']
        xu, yu = c.get('xu', []), c.get('yu', [])
        # every certificate point must be a nonzero element of L = D'^perp; weights nonnegative
        for x, y in list(zip(xs, ys)) + list(zip(xu, yu)):
            assert y >= 0 and x != 0
            assert all(par[x & d] == 0 for d in words)
        X = np.array(xs, dtype=np.int64); Y = [int(y) for y in ys]
        XU = np.array(xu, dtype=np.int64); YU = [int(y) for y in yu]
        okz = True
        def exact_dot(Xp, W):
            # sum_x W_x chi_z(x) for all deep z, exactly: split integers into 30-bit limbs, int64 matmul per limb
            if len(W) == 0:
                return [0] * len(deep_reps)
            chi = (1 - 2 * par[np.bitwise_and.outer(deep_reps, Xp)]).astype(np.int64)
            tot = [0] * len(deep_reps); shift = 0; Wl = [int(w) for w in W]
            while any(Wl):
                limb = np.array([w & ((1 << 30) - 1) for w in Wl], dtype=np.int64)
                part = chi @ limb
                tot = [t + (int(p) << shift) for t, p in zip(tot, part)]
                Wl = [w >> 30 for w in Wl]; shift += 30
            return tot
        sl = exact_dot(X, Y); su = exact_dot(XU, YU)
        for a, b in zip(sl, su):
            if mu - a + b < 0:
                okz = False
                break
        obj = NC * NC * sum(Y) + (NL * NC - NC * NC) * (sum(YU) + mu)
        if okz and obj < 0:
            ok_cert += 1
        else:
            bad += 1
            print('certificate FAILED for code', ci)
    print(f'm={m}: {len(codes)} codes; Parseval-excluded {ok_parseval}; certificate-verified {ok_cert}; failures {bad}')
    return bad == 0


if __name__ == '__main__':
    m = int(sys.argv[1])
    sys.exit(0 if main(m, sys.argv[3:], sys.argv[2]) else 1)
