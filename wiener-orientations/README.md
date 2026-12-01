# Minimum Wiener index orientations of subcubic graphs of girth at least five

Mark Vladimir Prizmic, preprint, November 2026 — [PDF](wiener_orientations.pdf) · [LaTeX source](wiener_orientations.tex)

## Result
Knor, Škrekovski and Tepeh conjectured that for every graph G, the minimum Wiener index W_min(G) over all orientations is attained by an acyclic orientation. This is Conjecture 16 in their 2023 survey. Distances to unreachable vertices count as 0.

**Main theorem.** For every graph G of maximum degree ≤ 3 and girth ≥ 5,
W_min(G) = |E(G)| + 2·τ_w(G), where τ_w is the minimum weight of an odd cycle transversal with vertex weights deg(v) − 1. Every minimum orientation is acyclic. So the conjecture holds for all subcubic graphs of girth ≥ 5.

- **Cubic graphs of girth ≥ 5:** W_min = 3n/2 + 4·oct(G). The Petersen graph has W_min = 27; the dodecahedron has W_min = 54.
- **Fullerenes:** every fullerene F on n atoms has W_min(F) = 3n/2 + 4φ(F), where φ is the bipartite edge frustration (a known fullerene stability indicator). Combined with Faria–Klein–Stehlík (SIAM J. Discrete Math. 2012), this gives the sharp bound W_min(F) ≤ 3n/2 + 4√(12n/5), with equality iff n = 60k² and Aut(F) = I_h; e.g. W_min(C60) = 138.

**Key new ingredient.** Every triangle-free graph of maximum degree ≤ 3 has an *independent* odd cycle transversal of minimum weight, with weights deg(v) − 1. This is a weighted extension of a theorem of Akbari, Beikmohammadi, Klavžar and Movarraei (Eur. J. Comb. 2022).

Also in the paper:
- For girth ≥ 5, W(D) ≥ |E| + 2c(D), where c(D) is the number of directed 2-paths.
- In every graph, every orientation minimizing c(D) is acyclic.
- The girth-5 method fails at maximum degree 4. There are 17 graphs on 15 vertices with no 3-colouring orientation minimizing c; for 3 of them W_min > |E| + 2·min c. The conjecture still holds for all 17.

## Computational verification of the conjecture (no counterexamples)
- All connected graphs on ≤ 10 vertices (11,716,571 graphs on 10 vertices).
- All connected graphs of girth ≥ 5 on ≤ 15 vertices.
- All connected subcubic graphs on ≤ 14 vertices.
- All connected triangle-free graphs on ≤ 11 vertices.

## Code (`code/`, C, reads graph6 on stdin; generate graphs with `geng` from nauty)
| file | purpose |
|---|---|
| `orient.c` | Brute force over all 2^(m-1) orientations: reports graphs where no acyclic orientation attains W_min. |
| `orient2.c` | Branch-and-bound version of the same check (used for the large runs). |
| `minc.c` | Computes ℓ(G) = min over orientations of Σ d⁻d⁺ (branch-and-bound). |
| `brutec.c` | Brute-force ℓ(G), used for independent confirmation. |
| `col3.c` | Minimum of c over 3-colouring-induced orientations. |
| `oct2.c` | Minimum-weight odd cycle transversal (weight deg−1), and whether an independent one exists. |
| `proofcheck.py` | Replays every step of the proof of the weighted independent-OCT theorem on all non-independent minimum-weight transversals of a graph (networkx). |

Example:
```
gcc -O3 -o orient2 code/orient2.c
geng -cq 10 | ./orient2          # all connected 10-vertex graphs
geng -cq -tf 15 | ./orient2      # girth >= 5, 15 vertices
geng -cq -D3 -tf 18 | ./oct2 -s  # independent min-weight OCT check
```
Set `DBG=1` to print the per-graph minimum over acyclic orientations, which equals W_min when no counterexample is reported.

## Data
`data/conjB_counterexamples_n15.txt`: the 17 girth-5 graphs on 15 vertices (graph6). Columns: W_min, m, ℓ(G), min over 3-colourings.

## Follow-up note: beyond subcubic graphs (29 Nov 2026)
See [`beyond-subcubic/`](beyond-subcubic/): W_min = m + 2ℓ iff s = ℓ (girth ≥ 5); at girth ≥ 6 the formula forces 3-colourability, so it fails for every 4-chromatic graph of girth ≥ 6; the Brinkmann graph satisfies it with W_min = 90.

## Follow-up: reachability note (Dec 2026)
[reachability/](reachability/): KST Conjecture 16 holds, in the strong form that every minimum orientation is acyclic, for all graphs on at most 10 vertices, all subcubic graphs on at most 15 and all chemical graphs on 11. Method: W ≥ 2R − m, and R-minimal orientations are acyclic.
