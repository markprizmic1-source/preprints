"""Lopez's Theorem H list H_{a,t} (docs/proof.md of Alex-lop/erdos-195-valuation-bands), exact.

a = p/q rational (> 1);  t : k -> t_k for k >= 1;  m_k = 2^(t_k);  L_0 = 0, L_{k+1} = L_k + 2 m_{k+1}.
rho_n(x) = bit-reversed residue of x mod 2^n (two's complement digits).
T_k(x) = L_k + m_{k+1} - rho_{t_{k+1}}(x)        (x < 0)
       = L_k + m_{k+1} + 1 + rho_{t_{k+1}}(x)    (x >= 0)
stage s(x) = least k with |x| < a^{T_k(x)}.
List: 0 first; then per stage k: negatives of B_k in increasing <2 order, positives of B_k in decreasing <2 order.
x <2 y  iff  digit_{nu(y-x)}(x) = 0.
"""
from fractions import Fraction
from functools import lru_cache


def nu(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def digit(x, i):
    return (x >> i) & 1


def rho(n, x):
    r = 0
    for i in range(n):
        r = (r << 1) | ((x >> i) & 1)
    return r


def rev64(x):
    """bit-reversed 64-bit two's complement digits: order key for <2 (digit 0 first) on |x| < 2^62."""
    return rho(64, x)


class ThmH:
    def __init__(self, p, q, tfun, kmax=12):
        self.p, self.q = p, q
        self.a = Fraction(p, q)
        self.t = [None] + [tfun(k) for k in range(1, kmax + 2)]
        self.m = [None] + [1 << self.t[k] for k in range(1, kmax + 2)]
        self.L = [0]
        for k in range(kmax + 1):
            self.L.append(self.L[-1] + 2 * self.m[k + 1])
        self.kmax = kmax

    def T(self, k, x):
        r = rho(self.t[k + 1], x)
        if x < 0:
            return self.L[k] + self.m[k + 1] - r
        return self.L[k] + self.m[k + 1] + 1 + r

    def below(self, x, E):
        """|x| < a^E exactly"""
        return abs(x) * self.q ** E < self.p ** E

    def stage(self, x):
        for k in range(self.kmax + 1):
            if self.below(x, self.T(k, x)):
                return k
        raise ValueError('kmax too small for %d' % x)

    def key(self, x):
        """sort key of the list position"""
        if x == 0:
            return (-1, 0, 0)
        s = self.stage(x)
        if x < 0:
            return (s, 0, rev64(x))
        return (s, 1, -rev64(x))

    def bottom_zone(self, x):
        """x in Z_bot: stage >= 1 and |x| < c * a^{T_{s-1}(x)}, c = 2 + 1/a"""
        if x == 0:
            return False
        s = self.stage(x)
        if s == 0:
            return False
        E = self.T(s - 1, x)
        c = 2 + 1 / self.a
        return Fraction(abs(x)) < c * self.a ** E

    def band(self, x):
        """0 for x = 0; 2s+1 negatives of stage s; 2s+2 positives of stage s"""
        if x == 0:
            return 0
        s = self.stage(x)
        return 2 * s + (1 if x < 0 else 2)


def tt_plus1(k):
    return k + 1


def tt_const(c):
    return lambda k: c
