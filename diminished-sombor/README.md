# The minimum diminished Sombor index of connected graphs with given order and size

Mark Vladimir Prizmic, preprint, December 2026 (v3.9: double chains and bridges added; complete solution for n ≥ 4r+10). [PDF](dso_order_size.pdf) · [LaTeX source](dso_order_size.tex)

## Problem
The diminished Sombor index is DSO(G) = Σ_{uv∈E} √(d_u² + d_v²)/(d_u + d_v).

Akbari, Ali, Furtula, Movahedi and Rahmani Moghadam (*MATCH Commun. Math. Comput. Chem.* 96 (2026) 611–624) asked for the minimum of DSO over connected graphs with n vertices and m edges when m ≥ max{n+3, ⌈3n/2⌉}.

## Results
Write 2m = rn + s with 0 ≤ s < n (so r ≥ 3), and let g(a,b) = √(a²+b²)/(a+b) − 1/√2.

- **Universal lower bound.** Every non-regular connected graph satisfies DSO(G) − m/√2 ≥ 2g(r,r+1) if r is even, and ≥ g(r,r+1) + g(r+1,r+2) if r is odd.
- **Exact minimum, with all extremal graphs:**

| case | minimum of DSO − m/√2 | extremal graphs |
|---|---|---|
| r even, r+2 ≤ s ≤ n−r−1 | 2g(r,r+1) | degrees r and r+1, exactly two edges between the classes |
| r odd, s ≥ 3r+10 | g(r,r+1) + g(r+1,r+2) | three-block chain r – r+1 – r+2 joined by single edges |
| r odd, r+2 ≤ s ≤ min(3r+9, n−r−1) | 2g(r,r+1) | as in the first row |
| r even, 2 ≤ s ≤ r, n ≥ 3r+3+s | g(r−1,r) + g(r,r+1) | three-block chain r−1 – r – r+1 |

- For fixed r and n ≥ 4r+10, this determines the minimum for all but at most ⌈(r+1)/2⌉ values of m in each interval rn/2 ≤ m < (r+1)n/2.
- **New in v2 (Theorem 5): the two boundary families.** These are r odd with 1 ≤ s ≤ r+1, and r even with s ≥ n−r. Let ρ be the even member of {r−1, r}, write 2m = (ρ+1)n + σ, and put P(ρ) = 2g(ρ,ρ+1) + g(ρ+1,ρ+2) + g(ρ+2,ρ+3).
  - For every n, DSO(G) − m/√2 ≥ P(ρ). Equality holds exactly for **ρ-ladders**: nearly regular degree classes ρ, ρ+1, ρ+2, ρ+3 joined by 2, 1 and 1 edges. The class of degree ρ+1 may split into two blocks.
  - Ladders exist iff n ≥ 6ρ+24−σ (ρ ≥ 4), or n ≥ 32−σ (ρ = 2).
  - **New in v3.7 (Theorem 5(g)): double chains.** Put Q(ρ) = 2g(ρ,ρ+1) + 2g(ρ+1,ρ+2) > P(ρ). Every graph other than a ladder has DSO − m/√2 ≥ Q(ρ), with equality exactly for **ρ-double chains**: nearly regular classes ρ, ρ+1, ρ+2 joined by 2 and 2 edges. They exist iff n ≥ 3ρ+4+σ (σ ≥ 2), n ≥ 3ρ+7 (σ = 1), n ≥ 3ρ+8−σ (σ ≤ −1), for ρ ≥ 4; and n ≥ 10 (r=3, s=2), n ≥ 9 (r=3, s=3). So below the ladder threshold the minimum is Q(ρ). Checked exhaustively (geng) for r = 3: (n,m) = (9,15), (10,16), (11,18), (12,19) — minimum Q(2), all minimizers double chains; scripts `code/epsmin.c`, `code/epsle.c`, `code/ischain2.py`, `code/chain2build.py` (396 constructions), `code/chain2ineq.py`.
  - The exception is r = 3, s ∈ {1,4}. There the minimum is 4g(3,4) for every n, attained exactly by the "hubs" (the degree-4 vertices form a K_s).
- **Corollary 6: complete solution for n ≥ 4r+10** (was n ≥ 7r+24 before v3.7). For n ≥ 4r+10 the minimum and all extremal graphs are determined for every m, so the problem of Akbari et al. is solved for all m ≤ n(n−10)/8. Only n < 4r+10 remains open (apart from the dense results below).
- **New in v3.8 (Theorem 7): bridges.** An (x,y)-bridge is two nearly regular blocks of degrees x and y joined by a single edge.
  - (a) r even ≥ 6, 2 ≤ s ≤ r, n ≤ 3r+2+s: DSO − m/√2 ≥ g(r−1, r+1), with equality exactly for (r−1, r+1)-bridges. They exist iff n ≥ 2r+2+s and n ≡ s+2 (mod 4). This is the range just below the chain of Theorem 3(d).
  - (b) r odd ≥ 5, n−r+1 ≤ s ≤ 3r+9 (no pair, no chain): DSO − m/√2 ≥ g(r, r+2), equality exactly for (r, r+2)-bridges, which exist iff s ≥ 2r+8 and s ≡ 2 (mod 4).
  - A single "long" mixed edge beats two short ones: g(r−1,r) + g(r,r+1) < g(r−1,r+1) < 2g(r−1,r) + 2g(r,r+1).
  - The optimal (14,30) graph below is the (3,5)-bridge (r = 4). For r = 4 and r = 3 the bound itself can fail: hub graphs (one degree-4 vertex, or a K₄ of degree-4 vertices) reach g(3,4)+3g(4,5) ≈ 0.93·g(3,5) at (13,27), (16,33), (18,38) and (20,39). Bridges are the unique minimizers at (12,25), (14,30) and (16,31). These seven cases are settled by a threshold-bound degree-sequence filter plus SAT (`code/bridge_seqfilter.py`, `code/bridge_satcheck.py`, `data/bridge_R4_results.txt`). (12,25) was also checked exhaustively: 2.3·10⁹ graphs.
  - Checks: `code/bridgeineq.py` (the inequalities, R ≤ 2000), `code/blockenum.py` (independent block-structure enumeration: only bridges survive for R = 6, …, 16), `code/hub13.py`.
- **The (14, 30) example of Akbari et al. is settled (Proposition 34, computer-assisted).** The minimum is 30/√2 + g(3,5), so their candidate with degrees 3⁵5⁹ is optimal. Here the extremal mixed edge is of type (r−1, r+1), not (r, r+1). The proof combines a cut bound, which leaves only 7 degree sequences, with SAT over mixed-edge count vectors. See `code/n14m30_degseqs.py`, `code/n14m30_exact.py` and `data/n14m30_exact.txt`.
- **Dense regime (v3.1, Dec 2026).** Conjecture 22, the two-class formula M₂·g(r, r+1) for 2r ≥ n−1, is now proved in three cases:
  - the layers r = n−3 and r = n−4, for all n (Theorems 25 and 31);
  - every layer r = n−1−q with n ≥ 32q, i.e. all r ≥ n − 1 − n/32 (Theorem 32; Theorem 30 is the simpler n ≥ 16q² version);
  - the layer r = n−2, by the earlier Theorem 21.

  The method compares each mixed edge's true cost with the squared difference of complementary degrees. It then proves the combinatorial inequality Q(H) = Σ_{uv∉H}(h_u−h_v)² ≥ M₂ plus slack, via two "centred" identities. Hubs are excluded by a ratio-2 argument. Checks are in `code/layer/`: the weight lemmas were verified numerically over 1.58·10⁹ (n, q, a, b) cases, the identities on random graphs, plus exhaustive small cases and annealing.
- **Minimum sigma index (Corollary 33).** The combinatorial core is a statement about the sigma index σ(G) = Σ_{uv∈E}(d_u−d_v)². Every connected graph with r ∈ {n−2, n−3, n−4} has σ(G) ≥ M₂ = max{s(r+2−s), (n−s)(r+1−n+s)}, and this is sharp (n ≥ 8 for r = n−4). Exhaustively, σ_min = M₂ in all 83 dense cases (2r ≥ n−1) with n ≤ 11. We conjecture this holds throughout the dense regime.
- The proofs use cut-and-parity arguments, elementary inequalities for g, and a local superadditivity lemma for g (via convexity of √(1+tanh²u)).

- **New in v3 (Theorem 21): the dense end r = n−2.** For m = C(n,2) − k with 1 ≤ k < n/2, the minimum of DSO − m/√2 is 2k(n−2k)·g(n−2, n−1). The unique minimizer is K_n minus a matching of size k. The proof works in the complement and uses the inequality g(n−1−h, n−1) > h²·g(n−2, n−1) for h ≥ 2.
- **Conjecture 22 (dense regime).** If 2r ≥ n−1 and M₂ = max{s(r+2−s), (n−s)(r+1−n+s)} > 0, then the minimum excess is M₂·g(r, r+1), the two-degree-class counting bound. It matches the exhaustive minimum in 96 of the 101 cases with M₂ > 0 and n ≤ 11, including every case with 2r ≥ n−1. The 5 mismatches all have r ≤ 4 < (n−1)/2. A complement enumeration for n = 12, 13, 14 (`code/dense_comp.c`, the top 3–4 layers) agrees in all 40 further non-regular cases (`data/dense_complement_n12_14.txt`).

## Verification
- `code/dso.c` computes the exhaustive minima over all connected graphs with n ≤ 11 (generated by `geng`, more than 10⁹ graphs at n = 11). Results are in `data/n*.txt`, with columns m, min DSO, excess, number of minimizers and one minimizer in graph6. In the problem's range there are 131 (n,m) pairs with n ≤ 11. Of these, 25 are regular (s = 0); Theorem 3 decides 5 of the others and Theorem 5 decides 7 more (the hubs). Every prediction agrees with the exhaustive minimum.
- `code/construct.py` builds the extremal graphs and checks their DSO for every admissible (n,m) with n ≤ 60.
- `code/lemmas.py` checks the auxiliary inequalities numerically for r ≤ 20000.
- `code/anneal.py` runs a random local search trying to beat the lower bound. It found no violation.
- `code/dense.py` checks the dense-regime lemma for n ≤ 3000, the r = n−2 theorem against all 23 exhaustive cases, and the dense conjecture against all exhaustive data. `code/dense_comp.c` enumerates complements for n = 12–14.
- `code/extended.py` checks Theorem 5 in four ways.
  - It checks the inequalities for r ≤ 20000.
  - It compares the new bounds with all 78 exhaustive boundary-family minima for n ≤ 11. The bounds are never violated, and they are attained exactly where predicted.
  - It builds and verifies 2582 extremal hubs and ladders for n ≤ 120.
  - It runs a local search on 300 random boundary instances with n ≤ 34. No graph went below the bound.
