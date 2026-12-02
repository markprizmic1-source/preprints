# Searching for lower-energy cluster global minima on two CPU cores: a null result

Mark Vladimir Prizmic, data and code, December 2026. No paper: no published record was improved. This folder documents what was tried, so it need not be repeated, and provides validated code.

## 1. Model-potential clusters (Cambridge Cluster Database)
- `code/bh.c`: a basin-hopping engine in C with L-BFGS minimization.
  - Moves: random displacement, surface relocation, A/B swap.
  - Potentials: Dzugutov, Gupta, Sutton–Chen, Morse, LJ, binary LJ.
  - Build: `gcc -O3 -o bh bh.c -lm`.
- **Validation:**
  - Reproduces every tabulated record exactly: Dzugutov (98 sizes), Gupta Zn and Cd (123 each; Cleri–Rosato parameters, coordinates in units of r0). See `code/verify.sh`.
  - Rediscovers the Zn38 record from random starts (2/2 runs).
- **Search** (`code/driver.py`):
  - about 75 min of seeded basin hopping, from the records at N and N±1;
  - Zn/Cd/Dz N = 30–125, then Zn/Cd N = 80–125 and Dz N = 60–100.
- **Result: no record improved.** The Doye–Wales tables are robust at this compute scale. Untested and probably softer targets: Gupta/Murrell–Mottram Na (up to N ≈ 380), Gupta Pb, Z1/Z2.

## 2. TIP4P water clusters
- `code/water.c`: rigid-body TIP4P basin hopping (reference orientation plus rotation vector, analytic gradients).
- Fitted constants reproduce all CCD records n = 2–21 to 1e-7 kJ/mol, including four sizes held out of the fit: ε = 0.6486852628 kJ/mol, σ = 3.153581618 Å, k_C = 1389.354738.
- Growth-sequence bests for n = 22–40 are in `data/water_best/` (energies in kJ/mol, e.g. n = 30: −1351.03; n = 40: −1840.79).
  - **They were still improving when stopped, and are almost certainly above the literature values** (Kazachenko & Thakkar, J. Chem. Phys. 138 (2013) 194302).
  - Compare before using.

## 3. Real-element clusters (Quantum Cluster Database)
- `code/qcd_nomad_pull.py` downloads QCD entries from NOMAD (dataset vDrK65kaR1myz2YRXjyZ3A). All 1336 Mg entries were pulled.
- `code/qcd_xtb_rankcheck.py` tests GFN2-xTB as a screen.
- **Result: GFN2-xTB (tblite) is unusable for Mg clusters.**
  - SCF failures on 39 of 41 Mg20 structures;
  - spurious states;
  - Spearman ρ = 0.62 against PBE at Mg15.
- DFT-level searching does not fit on 2 cores.

## Data
- `data/cambridge_records.json` — record energies parsed from the Cambridge Cluster Database tables (Dz, Zn, Cd, Pb/Na Gupta, Na Murrell–Mottram, Z1, Z2).
