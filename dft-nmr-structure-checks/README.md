# Phaeocauline H revisited by two-core DFT–NMR

Mark Vladimir Prizmic, draft for submission, December 2026. [PDF](phaeocauline_h_dft_nmr.pdf) · [LaTeX source](phaeocauline_h_dft_nmr.tex) · [Submission notes](SUBMISSION.md)

## Summary
We used a free GIAO/DP4 workflow on two CPU cores (RDKit → GFN2-xTB → density-fitted PBE or B3LYP/6-31G* GIAO in PySCF) to re-examine **phaeocauline H** (Liu et al., *ACS Omega* 11 (2026) 42826, doi:10.1021/acsomega.6c04662).

- **Validation.** On sanguisorbaol L (X-ray, CCDC 2333292), B3LYP picks the X-ray diastereomer over its C-4/C-7/C-9 epimers with **97 %** DP4 (13C MAE 0.95 ppm, max 2.4 ppm). PBE is a screen only (48 %).
- **Constitution supported.** Of the 12 skeletons compatible with the robust NMR fragments, the reported bicyclo[4.3.1]decan-10-one fits best. Low-energy isomer A: 13C MAE 1.6 ppm, 1H MAE 0.05 ppm; joint DP4 96 % over all 8 scored candidates. The eudesmane alternatives fail (C-3/C-5 off by 7–15 ppm).
- **Stated configuration inconsistent.** The published descriptors (4R,5R,10S) specify the bridgehead diastereomer that is **22–25 kcal/mol higher** (PBE, B3LYP). In it the C-8 enone is twisted 54–90°, and C-11 is predicted at ~129 ppm vs 149.7 observed. The low-energy isomers differ from the published label at one center: A = (4R,5R,10R), B = (4R,5S,10S).
- **Skeleton has precedent.** The carbon graph is isomorphic to that of sanguisorbaol L (Nat. Prod. Bioprospect. 16 (2026) 63, online 12 May 2026). That paper places sanguisorbaol L after pogocablenes A and B (Phytochemistry 2023) in the same class.
- **Open.** A vs B is favored 96 % (PBE) and 89 % (B3LYP, lowest conformer only); this needs full B3LYP Boltzmann averaging. The authors' structure drawing was not inspected; only the text descriptors were checked.

A cautionary note is in the paper: an early screen in this study discarded stereoisomers by intuition and produced a false "misassignment" signal. Rank every stereoisomer by computed energy first.

## Files
- `code/pipe.py` — conformers, GFN2-xTB optimization, PBE GIAO, Boltzmann averaging, scaling, DP4.
- `code/hyb2.py` — density-fitted B3LYP GIAO for one stored conformer.
- `code/make_tables.py` — regenerates `data/results_table.csv` and all tables in the paper from `data/runs/`.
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
