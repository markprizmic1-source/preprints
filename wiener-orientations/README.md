# Minimum Wiener index orientations of cubic graphs of girth at least five

Mark Vladimir Prizmic, preprint, November 2026 — [PDF](wiener_orientations.pdf) · [LaTeX source](wiener_orientations.tex)

## Result
Knor, Škrekovski and Tepeh conjectured that for every graph G, the minimum Wiener index W_min(G) over all orientations is attained by an acyclic orientation. This is Conjecture 16 in their 2023 survey. Distances to unreachable vertices count as 0.

**Theorem.** For every cubic graph G of girth at least 5 on n vertices,
W_min(G) = 3n/2 + 4·oct(G), where oct is the odd cycle transversal number. Every minimum orientation is acyclic. So the conjecture holds for all cubic graphs of girth ≥ 5.

Examples: the Petersen graph has W_min = 27; the dodecahedron has W_min = 54.

**Fullerenes.** Every fullerene graph F on n atoms satisfies W_min(F) = 3n/2 + 4φ(F), where φ is the bipartite edge frustration (a known stability indicator for fullerenes). So 3n/2 + 24 ≤ W_min(F) ≤ 3n/2 + O(√n), and W_min(F) ≥ 3n/2 + 48 for isolated-pentagon fullerenes.

Also in the paper:
- For girth ≥ 5, every orientation D satisfies W(D) ≥ |E| + 2c(D), where c(D) is the number of directed 2-paths.
- In every graph, every orientation minimizing c(D) is acyclic.
- The same conclusion as the theorem holds for subcubic girth-5 graphs whose degree-3 vertices are pairwise at distance ≥ 3, via a twin reduction.
- The girth-5 approach fails at maximum degree 4. There are 17 graphs on 15 vertices where no 3-colouring orientation minimizes c, and for 3 of them W_min > |E| + 2·min c. The conjecture still holds for all 17.
- An open problem: an independent minimum-weight odd cycle transversal in subcubic girth-5 graphs (verified up to 18 vertices).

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

## AI assistance
This work was carried out with substantial assistance from an AI system (Claude, Anthropic): literature search, programs, computations and drafting.
