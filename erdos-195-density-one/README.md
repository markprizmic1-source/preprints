# Listing the nonnegative integers and almost all negative integers without monotone four-term progressions

Mark Vladimir Prizmic · markvprizmic@alumni.ucla.edu · 22 December 2026 · not peer-reviewed

[Erdős Problem #195](https://www.erdosproblems.com/195) asks whether the integers can be listed, in some order indexed by 0, 1, 2, …, so that no four numbers in arithmetic progression appear in increasing or decreasing order of position. **The problem is open and this paper does not solve it.** Call such a listing of a set of integers *good*.

- [`paper.pdf`](paper.pdf), [`paper.tex`](paper.tex): the paper (22 pages)
- [`lean/`](lean): the Lean 4 proofs

## Results

| Result | Checked |
|---|---|
| There is an explicit set S of positive integers, of natural density one, such that all nonnegative integers together with −S have a good listing. | Lean: `density_one` in `TheoremD.lean` |
| Local criterion: a set V has a good listing if all but countably many 2-adic integers have a neighbourhood on which V is of a simple type (for instance one sign only, or negative elements that avoid arbitrarily large intervals (K, 4K]). | Lean: `theorem_MC` in `MC.lean` |
| The two criteria of the paper can be mixed, with different ones in different neighbourhoods. | Lean: `combined` in `Combined.lean` |
| For every countable closed set K of 2-adic integers, ℤ has a listing in which every monotone four-term progression has two terms of each sign and stays away from K. | Lean: `wall` in `NodeThm.lean` |
| Constructions of the kind used here have to delete integers, and the sum of 1/\|z\| over the deleted z diverges. | by hand only |

Good listings of density-one sets that delete integers of both signs were known (Lopez; Ledesma Márquez), as were good listings that keep all nonnegative integers and negative integers of *upper* density one (Ledesma Márquez). See Sections 1.3 and 8 of the paper.

## Checking the Lean files

Lean 4.14.0, core library only (no Mathlib):

```
cd lean && ./build.sh
```

This takes about a minute. There is no `sorry`, and the only axioms used are `propext`, `Classical.choice` and `Quot.sound`. Appendix A of the paper matches the theorems with the Lean names and explains the definitions.

## Use of AI

This work was done with Claude (Anthropic), under the author's direction. Claude found and wrote the proofs, wrote the Lean files, searched the literature and drafted the text. No mathematician has reviewed the paper. Corrections are welcome.

## License

CC BY 4.0
