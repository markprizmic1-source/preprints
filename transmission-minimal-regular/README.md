# A cubic counterexample to the minimum-diameter conjecture for the Wiener index of regular graphs

Mark Vladimir Prizmic, preprint, December 2026 (11 pp., full write-up). [PDF](cubic36_counterexample.pdf) · [LaTeX source](cubic36_counterexample.tex)

**Summary.** The minimum Wiener index of cubic graphs on 36 vertices is **1928**. It is attained only at diameter ≥ 5, although cubic graphs on 36 vertices of diameter 4 exist. Every diameter-4 one has W ≥ 1929. This disproves Knor–Škrekovski–Tepeh, Conjecture 4.5 (2016) = Conjecture 9 of their 2024 survey. Along the way, cubic graphs of girth ≥ 7 and diameter 4 exist on exactly 24, 26, 28, 30, 32, 34 and 38 vertices; 36 is the only gap.
## Main result
Knor, Škrekovski and Tepeh conjectured that among all r-regular graphs on n vertices, the minimum Wiener index is attained by a graph of minimum possible diameter. This is Conjecture 4.5 in *Ars Math. Contemp.* 11 (2016) and Conjecture 9 in their 2023 survey. **It fails for r = 3, n = 36.**

- Every cubic graph on 36 vertices has diameter ≥ 4, and diameter-4 examples exist (`data/cubic36_diam4_W1932.g6`).
- `data/cubic36_W1928.g6` is a cubic graph on 36 vertices with girth 7, diameter 5 and Wiener index **1928**. Exactly 2 of its pairs are at distance 5.
- Every cubic graph on 36 vertices of diameter 4 has Wiener index **≥ 1929**. Two facts give this:
  - **Counting lemma:** a Moore-type bound gives W ≥ 1926, with equality iff girth ≥ 7 and diameter 4. Any cubic graph on 36 vertices with girth ≤ 6 has W ≥ 1929.
  - **Computer proof (SAT):** there is no cubic graph on 36 vertices with girth ≥ 7 and diameter 4. Girth-7, diameter-4 cubic graphs do exist on 24, 26, 28, 30, 32, 34 and 38 vertices; 36 is a gap.
- **No cubic graph on 36 vertices has W = 1927.** A second SAT computation (`sat/independent/`) shows this. So the minimum over cubic graphs on 36 vertices is **exactly 1928** (new term A395986(18) = 1928), and it is attained only at diameter ≥ 5.
- **Independent encoding (third check).** A separately written encoding (`sat/independent/`, CaDiCaL 1.9.5 via PySAT) reconfirms that no girth-≥7, diameter-4 cubic graph on 36 vertices exists. It uses direct short-cycle bans and meet-in-the-middle distance clauses, over the same 169 cases; all are UNSAT, and the same positive controls are SAT.

## SAT verification (`sat/`)
- Root the graph at a vertex v maximizing e33(v), the number of 7-cycles through v (equivalently, edges inside v's distance-3 layer).
- Fix v's breadth-first tree. Split into the 169 orbits (under the 3072 automorphisms of the rooted tree) of the edge set inside layer 3; see `cubes.txt`. Each orbit is one SAT instance:
  - degree 3 everywhere;
  - exact distance variables;
  - diameter ≤ 4;
  - |B₃(u)| = 22 for all u (girth ≥ 7);
  - e33(u) ≤ K for all u;
  - lexicographic ordering of the 14 distance-4 vertices.
- CaDiCaL 3.1.0: all 169 instances are UNSAT (`max*.log`), about 15 minutes in total.
- An independent second run gave the same result on all 169 (`rv_p*.log`, `encg_rev.py`). It used the reversed column order in the symmetry-breaking constraint.
- **Positive controls:** the same pipeline finds valid girth-7, diameter-4 graphs for n = 38 (K = 2) and n = 34 (K = 5). They were decoded and checked with NetworkX (`sanity*.out`, `decode.py`).

Reproduce:
```
python3 encmax.py 3 4 36 maxK$K.cnf $K   # for K = 0..5
python3 cubes.py                         # writes cubes.txt
python3 runmax2.py 0 & python3 runmax2.py 1
```

## Exact minimum Wiener index (extends OEIS A395986 / A395988)
By the Moore-type bound plus explicit graphs (`data/ideal_*.g6`; all checked by `code/verify_graphs.py`):

| class | n | minimum W |
|---|---|---|
| cubic | 28, 30, 32, 34, 38 | n(4n−37)/2 = 1050, 1245, 1456, 1683, 2185 |
| cubic | 36 | 1928 (attained only at diameter 5; see `sat/independent/`) |
| quartic | 16, 17 | 210, 247 (exhaustive: 8,037,418 and 86,221,634 graphs) |
| quartic | 19 ≤ n ≤ 38, 40 | n(3n−23)/2 (new girth-5 diameter-3 graphs at n = 38, 40) |
| quartic | 41 | 2050 (Allwright's graphs 3–6) |
| quartic | 39 | 1833 or 1834 (open; see below) |

## Chemical graphs (survey Conjecture 2)
**Every chemical graph (maximum degree ≤ 4) with minimum Wiener index on n vertices is 4-regular, for every n with 5 ≤ n ≤ 41.** (Corollary in the paper.)
- n ≤ 15: diameter-2 Moore bound.
- n = 16, 17, 18 (new): exhaustive quartic minima 210 and 247, a quartic graph with W = 283 at n = 18, and pair-counting bounds showing that non-regular chemical graphs have W ≥ 212, ≥ 248 and ≥ 286 respectively. The n = 17 case uses ex(17; {C3, C4}) = 31 (Garnick–Kwong–Lazebnik).
- 19 ≤ n ≤ 41: non-regular graphs have W ≥ W* + 3, and quartic graphs with W ≤ W* + 1 exist at every order (new witnesses at n = 38, 39, 40).

The analogous statement holds for maximum degree 3 and even n with 24 ≤ n ≤ 38.

## Open: quartic n = 39 (possible second counterexample)
Quartic graphs of girth 5 and diameter 3 exist on 38, 40 and 41 vertices (`data/ideal_r4_n38.g6`, `data/ideal_r4_n40.g6`, `data/allwright_r4_n41.g6`). On 39 vertices we found only a girth-5, diameter-4 graph with W = 1834 = W* + 1 (`data/quartic39_W1834.g6`). If no girth-5 diameter-3 quartic graph on 39 vertices exists, then (r, n) = (4, 39) is a second counterexample to Conjecture 4.5. Status: thousands of local-search runs and constructions found none. The max-root cube-and-conquer encoding has 1455 orbit cubes for quartic graphs, and the 200 cubes with K = 7 are all UNSAT. The rest (each cube takes minutes to hours) was not completed.

## Code
- `code/anneal.c`: simulated annealing for minimum Wiener index among r-regular graphs.
- `code/g7search.c`: search restricted to girth ≥ 7 for diameter-4 cubic graphs.
- `code/diam4.c`: search for diameter-4 cubic graphs.
- `code/verify_graphs.py`: independent check of every graph in `data/`.
