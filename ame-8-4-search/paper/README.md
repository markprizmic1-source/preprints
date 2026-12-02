# Uniform-amplitude AME states of eight ququarts: orthogonal arrays, additive codes and exclusions

The paper is `ame84_uniform.tex` (PDF: `ame84_uniform.pdf`). Submission notes, the arXiv abstract and a cover letter draft are in `SUBMISSION.md`.

## Reproducing the computer-assisted results
Code lives in `../restricted/code/` and `../restricted/code/index2/`.

| Result | Script | Data / certificates | Verify with |
|---|---|---|---|
| Classifications (m = 6, 5, 4, 3, 2, 1) | `index2/classm.py m` | `codes_m{m}.pkl` | `index2/massm.py m` (nauty mass formula), `index2/count4.c` + `index2/mass4.py` (exact labelled count, m=4), `index2/mass3.py` (m=3), `index2/classcheck.py` (random) |
| Thm 3.5, dim 10 (m=6) | (covering radius) | `certs/codes_m6.pkl` | `index2/verify_certs.py 6 certs/codes_m6.pkl` |
| Thm 3.5, dim 11 (m=5) | `index2/certstore.py 5` | `certs/certs_m5_0.pkl.gz` | `index2/verify_certs.py 5 index2/codes_m5.pkl index2/certs/certs_m5_0.pkl.gz` |
| Thm 3.5, dim 12 (m=4) | `index2/certstore.py 4` | `certs/certs_m4_0.pkl.gz` | `index2/verify_certs.py 4 index2/codes_m4.pkl index2/certs/certs_m4_0.pkl.gz` |
| Thm 3.5, dim 13 (m=3) | `index2/refstore.py`, `index2/m3full.py` | `certs/certs_m3*.pkl.gz` | `index2/verify_certs.py 3 index2/codes_m3.pkl index2/certs/certs_m3*.pkl.gz` |
| Thm 4.2 (±1 signs) | `phasesat2.py`, `drive835.py real` (CaDiCaL 1.5.3) | — | independent cross-check: `b1one.py` (dephased-core encoding + Glucose 4), results `b1check_*.txt` |
| Rem. 3.7, dim 14 (m=2, partial) | `index2/certstore.py 2` | `certs/certs_m2_partial.pkl.gz` (6 codes) | `index2/verify_certs.py 2 index2/certs/codes_m2.pkl index2/certs/certs_m2_partial.pkl.gz` |
| Rem. 3.7, dim 15 (m=1) LP feasibility | `index2/orbcert.py 1 0 1 2 3` | — | orbit-reduced dual optimum 0 |
| App. A (±1, ±i) | `z4one.py`, `z4loop2.sh` | `z4res.txt` | (SAT) |
| Example 3.2 | `rectoa.py`, `phase.py` | `example_n4.tex` | numerically verified |

`verify_certs.py` is independent of the certificate generators. It uses only exact integer arithmetic and recomputes the codes and the deep holes from the stored configurations.
