# Independent SAT encoding (replication and W = 1927)

This is a second, independently written CNF encoding, run with CaDiCaL 1.9.5 through PySAT (`pip install python-sat`). It uses the same root tree, vertex labels and 169-case split (`../cubes.txt`) as the main computation. It differs from the main encoding in two ways:

- **Girth ≥ 7.** Cycles of length 3, 4, 5 and 6 are forbidden directly, using exact "path of length 2" variables, instead of the |B₃(u)| ≥ 22 count.
  - 3-cycles and 4-cycles: no edge between two vertices with a common neighbour, and at most one common neighbour per pair.
  - 5-cycles: no edge bc with P2(u,b) ∧ P2(u,c).
  - 6-cycles: for each non-adjacent pair (u,c), at most one neighbour b of c with P2(u,b).
- **Diameter ≤ 4.** For every pair (u,v), either d(u,v) ≤ 2 or some w has d(u,w) ≤ 2 and d(w,v) ≤ 2 ("meet in the middle").

## 1. Replication: no cubic graph on 36 vertices with girth ≥ 7 and diameter 4
- `enc_max.py 36 m36_K$K.cnf $K` adds e33(u) ≤ K for all u, using one-sided exact-distance-3 indicators.
- Each case of size K is run with the K-formula (`plan0.sh`, `plan1.sh`).
- Result: all **169 cases UNSAT**; the slowest took 15 s (`diam4_K_cubes.log`).
- Positive controls (`controls.log`): n = 34 with K = 5 and n = 38 with K = 2 are SAT. The decoded graphs were checked with NetworkX (girth 7, diameter 4, max e33 = 5 and 2 respectively; W = 1683 and 2185).

## 2. New: no cubic graph on 36 vertices has W = 1927, so the minimum is exactly 1928
- **Reduction to one far pair.** If W = 1927, the counting lemmas force girth ≥ 7 and exactly one pair (u,v) at distance 5. Every other pair is at distance ≤ 4.
- **Layered structure.** Root at u. The layers have 1, 3, 6, 12, 13 vertices, and v sits at depth 5. All three neighbours of v are at depth 4; they get the labels 22, 23, 24.
- **Case split.** Each of the 13 depth-4 vertices needs a depth-3 neighbour, so 24 − 2e33(u) ≥ 13 and e33(u) ≤ 5. The same 169 cases therefore cover everything; no maximality assumption is needed.
- **Encoding.** `enc_far.py 36 far0.cnf 0` builds this case (girth ≥ 7, diameter ≤ 4 except for the pair (u,v)). Lexicographic symmetry breaking is applied separately within {22,23,24} and within the other ten depth-4 vertices.
- **Result.** All **169 cases UNSAT**; the slowest took 146 s (`W1927_cubes.log`).
- **Positive control.** `enc_far.py 36 far1.cnf 1` also allows one more pair at distance ≥ 5. On case 10 (the case containing H₃₆ rooted at an endpoint of a far pair) it is SAT in 5.8 s. The decoded graph has girth 7, diameter 5 and W = 1928, and is isomorphic to H₃₆ (`cubic36_W1928_b.g6`).

Since H₃₆ has W = 1928, the minimum Wiener index of cubic graphs on 36 vertices is exactly **1928**, so A395986(18) = 1928.

Reproduce: `python3 enc_far.py 36 far0.cnf 0; python3 runcubes.py far0.cnf 0 1` (run from a directory containing `cubes.txt`).
