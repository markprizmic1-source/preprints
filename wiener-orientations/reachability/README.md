# Minimum Wiener index orientations and reachability (note, Dec 2026)

[PDF](reachability_note.pdf) · [LaTeX](reachability_note.tex)

Let R(D) be the number of ordered pairs (u,v) with v reachable from u in the orientation D.

- **Lemma.** Every orientation that minimizes R is acyclic. To see this, reorient each strong component acyclically: reachability can only shrink.
- **Lemma.** W(D) ≥ 2R(D) − |E|, with equality iff every reachable pair is at distance ≤ 2.
- **Theorem.** W_min = 2R_min − |E| holds iff some R-minimal orientation is short. When it holds, *every* minimum Wiener index orientation is acyclic. This is the strong form of Knor–Škrekovski–Tepeh Conjecture 16.
- **Computation.** The identity holds for **all 11,716,571 connected graphs on 10 vertices** (run complete), all connected graphs on ≤ 9 vertices, all connected subcubic graphs on ≤ 15 vertices, and all chemical graphs (Δ ≤ 4) on 11 vertices. **So Conjecture 16 holds, in its strong form, for every graph on ≤ 10 vertices.** An independent brute force over all 2^m orientations (n ≤ 7, and n = 8 with m ≤ 18) agrees.
- **Obstruction.** A graph with χ ≥ 4 and girth ≥ 6 has no short orientation (Gallai–Roy), so the identity fails for every such graph. These graphs are the natural place to look for a counterexample to Conjecture 16.
- **Conjecture.** Every R-minimal orientation of a subcubic graph is short. This would prove Conjecture 16 for all subcubic graphs.

Code is in `code/` (C programs reading graph6 from `geng`):
- `h1fast.c`: checks W_min = 2R_min − m.
- `wcmp.c`: computes W_min and the best 3-colouring orientation, and looks for cyclic optima.
- `rmin_bb.c`: branch and bound for R_min over acyclic orientations, with a test for a short optimum. Used for n = 10, subcubic n = 15 and chemical n = 11.
- `brute.c`: independent check over all 2^m orientations.
- `rshort.c`: tests whether R-minimizers are short.
- `rmoves.c` / `rvec.c`: local-move experiments.
