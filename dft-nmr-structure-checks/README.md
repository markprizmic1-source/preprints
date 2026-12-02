# Phaeocauline H revisited by two-core DFT–NMR

Mark Vladimir Prizmic, draft for submission, December 2026. [PDF](phaeocauline_h_dft_nmr.pdf) · [LaTeX source](phaeocauline_h_dft_nmr.tex) · [Submission notes](SUBMISSION.md)

## Summary
We used a free GIAO/DP4 workflow on two CPU cores (RDKit → GFN2-xTB → density-fitted PBE or B3LYP/6-31G* GIAO in PySCF) to re-examine **phaeocauline H** (Liu et al., *ACS Omega* 11 (2026) 42826, doi:10.1021/acsomega.6c04662).

- **Validation (two X-ray compounds).** B3LYP picks the crystallographic diastereomer for sanguisorbaol L (CCDC 2333292; **97 %** vs its C-4/C-7/C-9 epimers) and sanguisorbaol A (CCDC 2333284; **>99.9 %** vs its C-4/C-9 epimers). With level-specific error parameters (13C σ 1.34 ppm, 1H σ 0.140 ppm) the results are 99.8 % / 100 %, and leave-one-out gives 99.5 % / 100 %. PBE is a screen only (48 % for sanguisorbaol L).
- **Constitution supported.** Of the 12 skeletons compatible with the robust NMR fragments, the reported bicyclo[4.3.1]decan-10-one fits best: B3LYP 13C MAE 1.7–1.9 ppm, 1H MAE 0.07–0.11 ppm. The low-energy bridgehead pair takes essentially all of the joint DP4 over the 8 scored candidates at both PBE and B3LYP. The eudesmane alternatives fail.
- **Stated configuration inconsistent.** The published descriptors (4R,5R,10S) specify the bridgehead diastereomer that is **22–25 kcal/mol higher** (PBE, B3LYP). In it the C-8 enone is twisted 54–90°, and C-11 is predicted at ~129 ppm vs 149.7 observed. The low-energy isomers differ from the published label at one center: A = (4R,5R,10R), B = (4R,5S,10S).
- **Skeleton has precedent.** The carbon graph is isomorphic to that of sanguisorbaol L (Nat. Prod. Bioprospect. 16 (2026) 63, online 12 May 2026). That paper places sanguisorbaol L after pogocablenes A and B (Phytochemistry 2023) in the same class.
- **C-4 configuration unresolved.** Within the low-energy pair, full B3LYP Boltzmann averaging gives A:B = 43:57. 13C favors B (88 %; 97 % level-specific) and 1H favors A (84 %; 92 %). 13C was the more reliable discriminator in validation, so B is mildly preferred, but not assigned.
- The authors' structure drawing was not inspected; only the text descriptors were checked.

A cautionary note is in the paper: an early screen in this study discarded stereoisomers by intuition and produced a false "misassignment" signal. Rank every stereoisomer by computed energy first.

## Files
- `code/pipe.py` — conformers, GFN2-xTB optimization, PBE GIAO, Boltzmann averaging, scaling, DP4.
- `code/hyb2.py` — density-fitted B3LYP GIAO for one stored conformer.
- `code/make_tables.py` — regenerates `data/results_table.csv` and all tables in the paper from `data/runs/`.
- `code/dp4_custom.py` — level-specific and leave-one-out DP4 (run from a folder containing `runs/` and the job files).
- `code/hyb_le.py`, `code/hyb_sangA.py` — B3LYP drivers for the phaeocauline H A/B and sanguisorbaol A conformers.
- `code/enum_skel.py`, `code/screen_geo.py` — constitution enumeration and enone-planarity screen.
- `code/widesearch.py` — exhaustive conformer search (300 starts) for one isomer.
- `code/job_*.json` — experimental shifts and candidate SMILES (atom maps = literature numbering).
- `data/runs/<set>/<isomer>.json` — GFN2-xTB geometries, energies, PBE shieldings. `data/runs/<set>_hyb/` — B3LYP shieldings.
- `data/screen_geo.json` — all stereoisomers of all 12 skeletons with GFN2 energies and enone torsions.

## Reproduce
```
pip install pyscf rdkit tblite git+https://github.com/pyscf/properties
cd code && python3 make_tables.py                       # tables from stored data
OMP_NUM_THREADS=2 python3 pipe.py job_bicLE.json        # recompute (~40 min on 2 cores)
```
