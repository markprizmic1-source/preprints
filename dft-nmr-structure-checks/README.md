# Strained bridgehead configurations: phaeocauline H by two-core DFT–NMR, and a LOTUS database screen

Mark Vladimir Prizmic, December 2026. **Preprint:** ChemRxiv, [doi:10.26434/chemrxiv.15013290/v1](https://doi.org/10.26434/chemrxiv.15013290/v1) (v1, 3 Dec 2026); this folder holds the revised version (v7), archived on Zenodo: [doi:10.5281/zenodo.24988105](https://doi.org/10.5281/zenodo.24988105). [PDF](phaeocauline_h_dft_nmr.pdf) · [LaTeX source](phaeocauline_h_dft_nmr.tex) · [Submission notes](SUBMISSION.md)

## Summary (v7, 9 Dec 2026)
We re-examined **phaeocauline H** (Liu et al., *ACS Omega* 11 (2026) 42826, doi:10.1021/acsomega.6c04662) with a free two-core workflow: RDKit → GFN2-xTB → density-fitted PBE or B3LYP/6-31G* GIAO in PySCF, DP4 and a DP4+-type analysis, NOE distances and TDA-B3LYP ECD. We then used the key idea, a structure-only strain test for bridgehead configurations, to screen LOTUS natural-product records.

### Validation (three X-ray compounds, two groups)
- B3LYP ¹³C picks the X-ray diastereomer every time (74–100 %).
- ¹H picks a wrong epimer of paralemnanoid B with 100 % confidence. ¹H-containing probabilities are therefore not trusted on their own.

### Phaeocauline H
- **Published (4R,5R,10S) is a strained bridgehead diastereomer.** It lies 24 kcal/mol above the alternative (B3LYP single points). Its enone is twisted: C-11 is missed by 21 ppm and H-9β by 0.8–0.9 ppm. The published drawing, read by standard wedge conventions, encodes the same isomer.
- **Secure revision: the (5S\*,10S\*) bridgehead pair**, one stereobond from the drawing. The constitution is supported: every alternative skeleton fits worse, and the eudesmane is excluded by HMBC and by ¹H.
- **C-4 is open.**
  - For B (4R,5S,10S): ¹³C (87.5 %) and the Me-14/H-6 (2.86 ppm) NOE.
  - For A (4S,5S,10S): all 15 proton shifts (MAE 0.08 vs 0.17 ppm). This holds under every conformer weighting, but weakens with an explicit acetone H-bonded to OH-4.
  - H-6 (2.63) overlaps H-5 (2.61), so only one NOE discriminates.
  - The 13.4 Hz H-3β coupling is vicinal, and both isomers satisfy it.
- **ECD:** the computed spectrum matches the signs of the experimental Cotton effects for the authors' absolute sense of the core, but the 236 nm sign comes from near-cancelling transitions. Treat it as consistent with, not proof of, the absolute configuration.

### LOTUS screen (retrieved subset: 14,273 eligible bridged records)
- **Test:** MMFF94 energy of the recorded configuration minus that of the best single-bridgehead inversion. Final pass: 46 conformers embedded per stereoisomer, with counts logged (`code/bridge_converge2.py`). Flag if ΔE > 15 kcal/mol.
- **Random sample of 1,000:**
  - 24 of the 290 testable records are flagged (8.3 %, 5.4–12.1 %), 2.4 % of the sample.
  - Tier A (> 30 kcal/mol): 9 (3.1 % of testable, 0.9 % of the sample).
- **Ordered sample of 3,085:** 54 of 831 testable records flagged (6.5 %).
- **Convergence:** the final pass moved the 74 flags by a median of 0.0 kcal/mol; 73 of 74 stayed flagged.
- **Gate audit:** all 683 testable ordered-sample records that passed the one-conformer gate were recomputed; none exceeds 15 kcal/mol (three reach 14.4–14.8).
- **Controls:** 12 established structures, chosen post hoc, pass. Of 15 family-matched controls named in advance, 14 were not testable; majucin passes.
- Files: `data/screen/flags_final_annotated.tsv` (final flags, with `dE_v7` and `flag_v7`), `data/screen/v7/` (revision runs), `data/screen/` (earlier passes).

## Files
- `code/pipe.py` — conformers, GFN2-xTB optimization, PBE GIAO, Boltzmann averaging, scaling, DP4.
- `code/hyb2.py` — density-fitted B3LYP GIAO for one stored conformer.
- `code/score_hyb.py` — rescoring with B3LYP shieldings.
- `code/hyb_le.py`, `code/hyb_sangA.py`, `code/hyb_val3.py` — B3LYP drivers for phaeocauline H A/B, sanguisorbaol A and paralemnanoid B.
- `code/make_tables.py` — regenerates `data/results_table.csv` from `data/runs/`.
- `code/dp4_custom.py` — level-specific and leave-one-out DP4 (run from a folder containing `runs/` and the job files).
- `code/dp4plus_like.py`, `code/tms.py`, `code/tms_ref.json` — DP4+-type scaled + unscaled scoring and TMS references. Outputs: `data/dp4plus_*.json`.
- `code/noe_r6b.py` (+ `.txt`) — NOE effective distances (incl. Me-14/H-5).
- `code/h1_full.py`, `code/c4_population.py`, `code/acetone_complex.py`, `code/joint_dp4.py` (+ `.txt`) — all-proton ¹H scoring, conformer-weight and explicit-solvent tests for C-4, joint eight-candidate DP4.
- `code/skel_score.py`, `code/skel_score_twisted.py` (+ `.txt`) — alternative-skeleton scores.
- `code/fig_screen.py` — Figure 3.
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

Note: `code/job_skel.json` is an early job file whose labels differ from the `data/runs/phaeoH_skel` files; the skeleton scores come from `skel_score.py`, which reads `data/screen_geo.json`.

## Reproduce
```
pip install -r requirements.txt                          # pinned versions (Python 3.13)
cd code && python3 make_tables.py                       # tables from stored data
OMP_NUM_THREADS=2 python3 pipe.py job_bicLE.json        # example: recompute phaeocauline H A/B (~40 min on 2 cores)
```
