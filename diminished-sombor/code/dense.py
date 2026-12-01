"""Checks for the dense-regime results (Lemma 17, Theorem 18, Conjecture 19).

1. Lemma 17: g(n-1-h, n-1) > h^2 g(n-2, n-1) for n >= 4, 2 <= h <= n-2
   (exact rational check of the polynomial inequality 8(h-1)(2n-2-h) >= h^2
   used in the proof, plus a floating-point check of the lemma itself).
2. Theorem 18 (r = n-2): eps_min = 2k(n-2k) g(n-2,n-1) for 1 <= k < n/2,
   compared with the exhaustive minima in data/n*.txt.
3. Conjecture 19: eps_min = M2(n,r,s) g(r,r+1), compared with all exhaustive
   minima with M2 > 0; prints the exceptions.
"""
from math import sqrt
from fractions import Fraction
import os, sys

def phi(t):            # cancellation-free sqrt(1+t)-1
    return t / (sqrt(1 + t) + 1)

def g(a, b):
    d = (b - a) / (a + b)
    return phi(d * d) / sqrt(2)

# 1. lemma
bad = 0
for n in range(4, 3001):
    for h in range(2, n - 1):
        if 8 * (h - 1) * (2 * n - 2 - h) < h * h:
            bad += 1
        if n <= 600 and not g(n - 1 - h, n - 1) > h * h * g(n - 2, n - 1):
            bad += 1
print("lemma violations:", bad)

# 2 + 3. compare with exhaustive data
here = os.path.dirname(os.path.abspath(__file__))
data = os.path.join(here, "..", "data")
t7 = t7ok = 0
c8 = c8ok = 0
exc = []
for n in range(5, 12):
    fn = os.path.join(data, f"n{n}.txt")
    if not os.path.exists(fn):
        continue
    for line in open(fn):
        p = line.split()
        if len(p) < 5:
            continue
        m, eps = int(p[0]), float(p[2])
        if m < max(n + 3, -(-3 * n // 2)):
            continue
        r, s = divmod(2 * m, n)
        if s == 0:
            continue
        k = n * (n - 1) // 2 - m
        if r == n - 2:
            t7 += 1
            t7ok += abs(eps - 2 * k * (n - 2 * k) * g(n - 2, n - 1)) < 1e-9 and int(p[3]) == 1
        M2 = max(s * (r + 2 - s), (n - s) * (r + 1 - n + s))
        if M2 > 0:
            c8 += 1
            if abs(eps - M2 * g(r, r + 1)) < 1e-9:
                c8ok += 1
            else:
                exc.append((n, m, r, s, round(eps, 6), round(M2 * g(r, r + 1), 6)))
print(f"Theorem 18 (r=n-2): {t7ok}/{t7} exhaustive cases agree (value and unique minimizer)")
print(f"Conjecture 19: {c8ok}/{c8} cases with M2>0 agree; exceptions (n,m,r,s,eps,pred):")
for e in exc:
    print("  ", e)
