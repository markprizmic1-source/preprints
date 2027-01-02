# Data for: five Polish General Staff cipher telegrams of 11-15 January 1920 (Kod St I), CypherSolver audit nos. 9234, 9235, 9236, 9237, 9250

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper, version 2; version 1: 28 December 2026, https://doi.org/10.5281/zenodo.25712809). CC BY 4.0.

Changes in version 2: values.tsv (corrected and added values, see the evidence column), readings and counts: sense of 9235; 9234, 9250, 9236, 9237. Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scans of CAW-WBH I.301.8.652, part 1 (PDF pp. 8, 10-14, 16-17, 22-23); first group = indicator |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (P, S, X, K, C, R) and evidence |
| check.py | Decodes with key.tsv + values.tsv (values.tsv goes first), recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 3 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the values 1475 and 2015 are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
