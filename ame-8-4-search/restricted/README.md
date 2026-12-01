# AME(8,4): restricted non-stabilizer families

Note: `ame84_restricted.pdf` (source `ame84_restricted.tex`).

## Results
- **Lemma (support).** A uniform-modulus AME(8,4) state has support an OA(256λ,8,4,4). The Delsarte LP bound forces λ ≥ 2.
- **Lemma A1.** No uniform-modulus AME(8,4) state, with any phases, has an additive support of size 512. Such a support would need an additive [8,3.5,5]_4 code, which does not exist by Kurz, n_{3.5}(3)=7.
- **Classification.** There are exactly 1579 inequivalent additive [8,3,≥5]_4 codes, i.e. additive OA(1024,8,4,4). They are listed in `code/codes835.txt` as 8 lines of PG(5,2).
- **Theorem B1.** None of the 1579 supports carries a ±1 sign pattern that is AME(8,4). Additivity is labelling-independent (S4 = AGL(2,2)), so this covers every additive or coset support of size 1024.
- **Z4 phases {±1,±i}.** See the status section of the note.

## Code (`code/`)
- `codelines.py`: orderly generation with nauty isomorph rejection, producing `codes835.pkl`. Line indices follow the enumeration order used in `drive835.py`.
- `phasesat2.py`: the block / complex-Hadamard SAT encoding with gauge fixing. Running it as a script performs the n=6 positive control (SAT, verified AME(6,4)). The `verify` function imports `ame.py` from `../../code/`.
- `drive835.py PAR BUDGET MODE`: the sweep, with MODE `real` or `z4`. It resumes from `prog835_*`, and any SAT result is written to `SAT_FOUND.txt`.
- `b0space.py`: computes the dimension of the mod-2 (b0) constraint space.
- `z4cad.py`: compares CaDiCaL with and without Tseitin-encoded parity constraints.
- `rectsat.py`: the n=4 rectangle-support experiment (non-additive rectangle arrays exist).

Requirements: python-sat (CaDiCaL 1.5.3), numpy, pynauty.
