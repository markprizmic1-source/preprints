# Rational 6-cycles of x² + c after the BSD papers of December 2026

> **Update, 29 December 2026: (H1) is now supplied. The case N = 6 is settled, conditional only on two unrefereed Lean developments.**
>
> - The anonymous Lean library [constantterm/gln](https://github.com/constantterm/gln) proves, inside `Results.purity_and_riemann_hypothesis` (the conjunct `FontaineMazurTheory.HasseWeilWithTrueFactors`), that the L-function of every geometric ℓ-adic representation is entire and satisfies a functional equation. Applied to H¹ of X₀^dyn(6), this gives (H1).
> - The remaining step, L'''(J,1) ≠ 0, is now done rigorously with ball arithmetic: L'''(J,1) = 0.836013594… ± 4·10⁻¹⁰.
>
> Paper: [oeis-conjecture-proofs/paper/poonen_period6.pdf](https://github.com/markprizmic1-source/oeis-conjecture-proofs/blob/main/paper/poonen_period6.pdf) (Zenodo: https://doi.org/10.5281/zenodo.25755294). Code: [scripts/poonen_period6](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/main/scripts/poonen_period6). The text below is the 27 December note, kept as it was.

Mark Vladimir Prizmic, 27 December 2026

## Summary

Poonen's conjecture says that no f_c(z) = z² + c with c ∈ Q has a rational periodic point of exact period N > 3. What is known:

- N = 4: settled by Morton (1998).
- N = 5: settled by Flynn, Poonen and Schaefer (1997).
- N = 6: settled by Stoll (2008), but only conditionally.

Stoll ("Rational 6-cycles under iteration of quadratic polynomials", LMS J. Comput. Math. 11 (2008) 367–380, arXiv:0803.2836) needs two hypotheses about the Jacobian J of the genus-4 curve X₀^dyn(6):

- **(H1)** L(J, s) extends to an entire function satisfying the standard functional equation.
- **(H2)** Weak BSD for J: rank J(Q) = ord_{s=1} L(J, s).

**Observation.** OpenAI's 25 December 2026 paper, *The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields* (openai/math, family 387, Lean statement `OAI.AlgebraicGeometry.AbelianVariety.birchSwinnertonDyer`), proves that for every abelian variety A over a number field:

- L(A, s) continues holomorphically from Re s > 1 to a disc around s = 1;
- the order of vanishing there equals rank A(Q).

Taken as true, this establishes (H2). Its continuation is only local around s = 1, and the paper says that global meromorphic continuation and the functional equation remain open in general. So (H1) is not supplied.

**Consequence.** The non-existence of rational 6-cycles for z² + c now depends only on (H1), the Hasse–Weil functional equation for this one abelian fourfold. The only other input is a rigorous numerical check that L'''(J, 1) ≠ 0; Stoll found L'''(J, 1) ≈ 0.836.

## Why (H1) cannot be obtained another way

The usual route to a functional equation is modularity. Here:

- J is absolutely simple with End(J_Q̄) = Z (Stoll, Lemma 2), so it is not of GL₂-type.
- Potential modularity results are known only for abelian surfaces.

Without a functional equation, the value of L at s = 1 and its derivatives cannot be evaluated, because the Euler product diverges there. The local continuation in the 25 December paper therefore does not by itself bound the analytic rank of J.

A descent-based route avoids L-functions altogether, but it is blocked too. Stoll notes that a 2-descent needs arithmetic in a degree-119 number field. OpenAI's finiteness of Ш (19 December) and the finite spanning certificates of *Synthetic arithmetic cohomology II* (25 December) guarantee that some higher descent eventually certifies rank J(Q) = 3. Neither gives a practical bound for this J.

## Exact status of the steps

| Step | Source | Status |
|---|---|---|
| rank J(Q) ≥ 3 (ten known points generate Z³) | Stoll | unconditional |
| ord_{s=1} L(J, s) = rank J(Q) | OpenAI, 25 Dec 2026 | proved there (unrefereed; Lean formalization) |
| ord_{s=1} L(J, s) ≤ 3 | Stoll's numerics | needs (H1) |
| Chabauty at p = 5 ⇒ X₀^dyn(6)(Q) is the ten known points ⇒ no rational 6-cycles | Stoll | unconditional once rank = 3 |

So of Stoll's two hypotheses, (H2) is gone and (H1) remains. The case N = 6 is not settled unconditionally.
