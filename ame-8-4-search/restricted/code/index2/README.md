# Index-2 (|C|=512) supports: group codes and affine dimension

Theorem numbers below refer to `../../ame84_restricted.pdf`.

- `classm.py m`: classifies additive [8, m/2, ≥5]_4 codes as configurations of zero, point and line subspaces in PG(m−1,2). It reports 1579 for m=6, 26,299 for m=5 and 5,114 for m=4. Output goes to `codes_m{m}.pkl`.
- `deepholes.py m`: counts the cosets of L^⊥ with minimum weight ≥5 (deep holes). Output goes to `deep_m{m}.pkl`.
- `covrad.py`: confirms the covering radius is 4 for all 1579 codes with m=6.
- `fourier5.py` / `fourierm.py`: CP-SAT feasibility of a 0/1 function of density 2^{m−7} with Walsh support in {0}∪Z. Results for m=5 are in `results/m5_cpsat.txt` (11,503 codes, all INFEASIBLE). `f5control2.py` holds the planted positive controls.
- `farkas3.py`: for m=4, the autocorrelation LP with an exact rational Farkas certificate. Results are in `results/m4_farkas.txt` (5,114 codes, all OK).
- `phase.py`: exact torus-solvability test for the rectangle phase equations (2-adic Smith form).
- `rectoa.py`, `gamma.py`: the n=4 and n=6 rectangle-OA experiments (CEGAR SAT and partner-involution group).
- `lp512.py`: Delsarte LP for N=512.
