# Strained bridgehead configurations: phaeocauline H by two-core DFT–NMR, and a LOTUS database screen

Mark Vladimir Prizmic, December 2026. **Preprint:** ChemRxiv, [doi:10.26434/chemrxiv.15013290/v1](https://doi.org/10.26434/chemrxiv.15013290/v1) (v1, 3 Dec 2026); this folder holds the revised version. [PDF](phaeocauline_h_dft_nmr.pdf) · [LaTeX source](phaeocauline_h_dft_nmr.tex) · [Submission notes](SUBMISSION.md)

## Summary
We re-examined **phaeocauline H** (Liu et al., *ACS Omega* 11 (2026) 42826, doi:10.1021/acsomega.6c04662) with a free workflow on two CPU cores. The workflow has four parts:
- RDKit → GFN2-xTB → density-fitted PBE or B3LYP/6-31G* GIAO in PySCF;
- DP4, plus a DP4+-type scaled + unscaled analysis;
- interproton distances for the published NOE contacts;
- TD-DFT ECD.

### Validation on three X-ray compounds from two groups
The compounds are sanguisorbaols L and A (CCDC 2333292, 2333284) and paralemnanoid B (CCDC 2339116, CDCl₃).
- **B3LYP ¹³C scoring picks the X-ray diastereomer every time:** 74–100 % with standard DP4 parameters, 89–100 % with level-specific or leave-one-out σ, 98–100 % DP4+-type.
- **¹H scoring picks a wrong epimer for two of the three.** For paralemnanoid B, the combined ¹³C+¹H probability goes to its C-4 epimer (98.6 %; wrong under 3 of 4 parameterizations).
- **So in this gas-phase workflow, ¹H-containing probabilities are not trusted.** Conclusions use B3LYP ¹³C plus geometric evidence. PBE is a screen only (its ¹³C fails for sanguisorbaol L).

### Results for phaeocauline H
- **Constitution supported.** Of 12 skeletons compatible with the robust NMR fragments, the reported bicyclo[4.3.1]decan-10-one fits (B3LYP ¹³C MAE 1.7–1.9 ppm). The eudesmanes fail.
- **Published descriptors (4R,5R,10S) specify a strained bridgehead diastereomer.**
  - It lies 22–25 kcal/mol higher in energy.
  - Its enone is twisted out of conjugation, and C-11 is predicted at ~129 ppm vs 149.7 observed.
  - The reported H-3/H-9 NOE is impossible in it (4.7–5.5 Å).
- **Relative configuration: B = (4R\*,5S\*,10S\*).**
  - Only B satisfies all three published NOE contacts (2.5–2.6 Å). In A, both H-6 are >4.2 Å from Me-14.
  - B3LYP ¹³C favors B (87–99 %). ¹H favors A, but ¹H was unreliable in validation.
- **Absolute configuration: (4R,5S,10S).**
  - TDA-B3LYP ECD, with the sign calibrated on (1R,4R)-camphor, reproduces the positive Cotton effects at 236 and 303 nm for this enantiomer.
  - This differs from the published label only at C-5. Because the bridgeheads are coupled, (5R,10S) is the strained arrangement.
- **The published drawing encodes the same strained isomer.** Transcribed with its wedges and read by RDKit (as ChemDraw would), Figure 1 of the original paper gives (4R,5R,10S); flipping only the C-5–C-1 bond gives the revised (4R,5S,10S) (`code/fig1_drawing.py`, `fig_drawing.png`).
- **¹³C verdicts survive solvent-corrected conformer weights** (B3LYP + ALPB); ¹H and combined verdicts do not (`code/solvent_weights.py`).
- **Skeleton has precedent.** The carbon graph is isomorphic to sanguisorbaol L (online 12 May 2026), which in turn follows pogocablenes A/B (2023).
- **Weakest point: the C-4 assignment.** It rests on ¹³C (once only 74 % in validation) and NOE geometry. The ECD uses the two main conformers of B (97 % of the population; both give the same signs), in the gas phase, with no diffuse functions. The authors' structure drawing was not inspected.

### Database screen: strained bridgeheads in LOTUS (v4, after independent review)
- **Test:** MMFF94 energy of each recorded bridged configuration vs. the best single-bridgehead inversion; flag if ΔE > 15 kcal/mol after a convergence pass (≥46 conformers per stereoisomer).
- **Data:** LOTUS via Wikidata (5 Dec 2026): 132,827 compounds; 14,273 with specified bridgeheads (≤40 heavy atoms); first 3,085 screened (QID order, not random).
- **Controls:** 12 well-established bridged natural products (cytisine CID 10235, N-methylcytisine, sparteine, lupanine, morphine, codeine, anisatin, ingenol…) all pass; published phaeocauline H fails (+32.9).
- **Result:** 54 flags (1.8 % of screened; 5.6 % of the 964 testable); 40 tier A. GFN2-xTB kept all 16 tier-A flags tested above 15 kcal/mol.
- **Database errors, not literature errors (where checked):** the records named cytisine and N-methylcytisine fail while the established structures pass. PubChem stores all 54 identically, and for 47 also holds a plausible stereoisomer.
- **v6 headline:** ordered sample 55/831 testable flagged (6.6%); random sample 24/290 (8.3%), 2.4% of eligible (95% CI 1.5–3.6%); audit of the fast first pass found 0/222 missed flags. Supporting Information in supporting_information.pdf.
- **Random sample (v5):** 1,000 random eligible records (seed 20261205): 24 flags = 2.4 % (95 % CI 1.5–3.6 %); 7.5 % of the testable; ~340 (210–510) of 14,273 projected.
- **157 more** cannot be embedded in their recorded configuration; 95 of them, embedded without chirality enforcement, keep it at ≥59 kcal/mol (listed separately).
- Files: `code/bridge_*.py`; `data/screen/flags_final_annotated.tsv` (final flag list), `converged.tsv`, `controls_dE.tsv`, `noembed_energy.tsv`.

A cautionary note is in the paper: an early screen discarded stereoisomers by intuition and produced a false "misassignment" signal. Rank every stereoisomer by computed energy first.

## Files
- `code/pipe.py` — conformers, GFN2-xTB optimization, PBE GIAO, Boltzmann averaging, scaling, DP4.
- `code/hyb2.py` — density-fitted B3LYP GIAO for one stored conformer.
- `code/score_hyb.py` — rescoring with B3LYP shieldings.
- `code/hyb_le.py`, `code/hyb_sangA.py`, `code/hyb_val3.py` — B3LYP drivers for phaeocauline H A/B, sanguisorbaol A and paralemnanoid B.
- `code/make_tables.py` — regenerates `data/results_table.csv` from `data/runs/`.
- `code/dp4_custom.py` — level-specific and leave-one-out DP4 (run from a folder containing `runs/` and the job files).
- `code/dp4plus_like.py`, `code/tms.py`, `code/tms_ref.json` — DP4+-type scaled + unscaled scoring and TMS references. Outputs: `data/dp4plus_*.json`.
- `code/noe_full.py`, `code/noe_full.txt` — Boltzmann-averaged NOE distances and Karplus couplings.
- `code/ecd.py`, `code/ecd_B.txt` — TDA ECD (sign calibrated on camphor; `data/runs/ecd_test/`) and the computed spectrum of B.
- `code/weights_sensitivity.py`, `code/weights_sensitivity.txt` — DP4 verdicts with DFT instead of GFN2-xTB conformer weights; per-conformer ¹H errors for paralemnanoid B.
- `code/ecd_boltz.py`, `fig_ecd.pdf` — Boltzmann-weighted ECD of B and the figure.
- `code/fig1_drawing.py` (+ `.txt`) — transcription of the published drawing and the four bridgehead wedge markings.
- `code/solvent_weights.py` (+ `.txt`) — DP4 with GFN2 vs B3LYP+ALPB conformer weights.
- `code/pcm_nmr.py` — abandoned solvent shortcut (gave unphysical shifts; kept for the record).
- `code/enum_skel.py`, `code/screen_geo.py`, `code/widesearch.py` — constitution enumeration, enone-planarity screen, exhaustive conformer search.
- `code/job_*.json` — experimental shifts and candidate SMILES (atom maps = literature numbering).
- `data/runs/<set>/<isomer>.json` — GFN2-xTB geometries, energies and PBE shieldings. `data/runs/<set>_hyb/` holds the B3LYP shieldings, `data/runs/phaeoH_bicLE_ecd/` the ECD.
- `data/screen_geo.json` — all stereoisomers of all 12 skeletons with GFN2 energies and enone torsions.

## Reproduce
```
pip install pyscf rdkit tblite networkx git+https://github.com/pyscf/properties
cd code && python3 make_tables.py                       # tables from stored data
OMP_NUM_THREADS=2 python3 pipe.py job_bicLE.json        # recompute (~40 min on 2 cores)
```
