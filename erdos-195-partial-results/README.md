# Partial results on Erdős Problem #195

Mark Vladimir Prizmic · markvprizmic@alumni.ucla.edu · November 2026

[Erdős Problem #195](https://www.erdosproblems.com/195) asks for the largest k such that every listing (ω-enumeration) of the integers ℤ contains a monotone k-term arithmetic progression. The answer is known to be 3 or 4. It is 3 exactly when some listing of ℤ has no monotone 4-term progression.

**This repository does not solve #195.** It contains two short notes with partial results: obstructions to specific families of constructions, computer certificates, and a few general lemmas. All code needed to reproduce the computations is included.

## Contents

| Folder | What it is | Status |
|---|---|---|
| [`note1/`](note1) | *Certified window obstructions for band layouts in Erdős Problem #195* (9 pp.), source and PDF. Ancillary code in `note1/anc/`. | Complete; arXiv submission pending (December 2026) |
| [`note2/`](note2) | *Seam obstructions, Geneson's layout, and the single-negative condition in Erdős Problem #195* (draft, 9 pp.), source, PDF and a claim-by-claim `CHECKLIST.md`. Certificate for Theorem A in `note2/cert/`. | Draft; not yet posted |
| [`seam/`](seam) | Encoders for the seam instances SEAMV(NK, PK, X, Y) used in note 2. | Code |

## Main results

Labels: **[certified]** = SAT verdict with a DRAT proof checked by an independent checker, against a formula that two separately written encoders produce identically; **[Lean]** = kernel-checked, standard axioms only; **[proved]** = hand proof, not yet refereed.

**Note 1**
- **[certified]** The window problems SW(1,200,55), SW(1,200,56), SW(1,250,71–74) and SW(2,300,86) have no solution. 30 of Lopez's instances were re-certified as well.
- **[proved + certified]** Lopez's Theorem-H-type band layouts (any non-decreasing modulus schedule reaching 4) cannot be completed by any in-band orders for any base in (249/74, 50/3) ≈ (3.365, 16.667). The key tool is an exact rescaling lemma: one unsolvable window kills an interval of bases.
- **[proved + certified]** Geneson's constant-modulus-2 layout fails for every base in [150^{1/4}, 60/17), which contains 7/2.
- **[Lean]** Lopez's reinsertion obstructions Z3 and Z3′ also hold at base 7/2.

**Note 2 (draft)**
- **[certified]** Seam lemma: no ordering of [8, 35] without a monotone 4-term progression puts 3p+2q before 2p+q for all 44 pairs with p ∈ [1,7], q ∈ [0,7]. Hence no good listing of ℤ lists [−7,0] before [1,7] before [8,35], nor any affine image of this pattern.
- **[proved + certified]** Geneson's layout cannot be completed for any base in (1+√2, 16.55).
- **[proved]** Exact description of which seam instances an alternating band layout must solve.
- **[proved]** Single-negative condition: in any good listing of ℤ, for each u ≥ 1 only finitely many y have y, 2y+u, 3y+2u listed in increasing order, and all of them precede the decreasing ones.
- **[proved]** Compactness lemma: #195 is equivalent to a statement quantified over all growth bounds, so no single finite computation can decide it.
- **[proved]** Two-stage 2-adic orders have no monotone 4-term progression.
- Computational evidence about thin windows, clearly labelled as evidence.

## Reproducing note 1's certificates

```
cd note1/anc
gcc -O2 -o rupcheck2 rupcheck2.c
python3 mkproof.py 1,200,55 out/sw_1_200_55     # writes .cnf, .map, .drat (needs python-sat)
./rupcheck2 out/sw_1_200_55.cnf out/sw_1_200_55.drat   # VERIFIED ...
python3 compare_lite.py 1,200,55 out/sw_1_200_55       # identical: True
```

The checker v1 (`rupcheck.c`), the byte-range checker, `window_check.py` and the run logs are in note 1's arXiv ancillary files, not here. The proofs (25 MB to 922 MB) are not stored: the solver (CaDiCaL 1.5.3 via python-sat) is deterministic, and the proof SHA-256 prefixes are in note 1, Table 2.

The Lean files `Base72.lean` and `Base72Binary.lean` build inside Lopez's repository [erdos-195-valuation-bands](https://github.com/Alex-lop/erdos-195-valuation-bands) at commit `a2da7af` (Lean v4.35.0, Mathlib). Copy them into its `Erdos195Bands/` folder.

The note 2 Theorem A certificate: `note2/cert/seam_min.cnf` and `seam_min.drat` (check with `rupcheck2`; proof sha256 prefix `30f181941f6b858f`). `cmp_seam.py` compares the two encoders.

## Related work

- A. Lopez (with Claude), *Monotone arithmetic progressions in lists of the integers*: [github.com/Alex-lop/erdos-195-197-paper](https://github.com/Alex-lop/erdos-195-197-paper). The band layouts, window problems and bottom-zone obstructions studied here are his.
- B. S. Ho, arXiv:2609.12780 (solution of #196, the positive-integer version).
- J. Geneson, arXiv:2608.12604; S. Adenwalla, Discrete Math. 347 (2024).

## Use of AI

The computations, encoders, proof checker, Lean proofs and drafts were produced with substantial assistance from Claude (Anthropic), working under the author's direction. The author takes responsibility for the content. The hand proofs have not been refereed.

## License

Papers: CC BY 4.0. Code: MIT. See `LICENSE`.
