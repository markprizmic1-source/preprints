# Beyond subcubic graphs: girth six, 4-chromatic graphs, the Brinkmann graph

Follow-up note to the main preprint in this folder. PDF: `beyond_subcubic.pdf`.

**Results** (girth ≥ 5; ℓ = min number of directed 2-paths; s = same minimum over "short" orientations; κ = same minimum over 3-colouring orientations):
- m + 2ℓ ≤ W_min ≤ m + 2s ≤ m + 2κ. W_min = m + 2ℓ holds iff s = ℓ, and then every minimum orientation is acyclic.
- If κ ≤ ℓ + 1, then KST Conjecture 16 holds for the graph.
- At girth ≥ 6, s = κ. So every 4-chromatic graph of girth ≥ 6 has W_min > m + 2ℓ, and the formula fails at arbitrarily large girth (via Erdős). For max degree 4 and girth ≥ 6, the formula would imply 3-colourability (compare Grünbaum's open problem).
- The Brinkmann graph (4-regular, 4-chromatic, girth 5) still has W_min = m + 2ℓ = 90.
- Computations: ℓ = κ for all girth-≥6 graphs with n ≤ 17 (3,128,519 graphs), and with max degree ≤ 4 and n ≤ 18 (12,231,332 graphs).

`code/`: `minc.c` (exact min c), `col3t.c` (min over 3-colouring orientations, early exit), `gap.sh` (pipeline with nauty geng), `shortcp.py` (CP-SAT min c over short orientations), `brink_verify.py`.
`data/`: gap tables, the 17 girth-5 n=15 graphs with ℓ < κ (with W_min and s), and the Brinkmann graph with an explicit optimal orientation.
