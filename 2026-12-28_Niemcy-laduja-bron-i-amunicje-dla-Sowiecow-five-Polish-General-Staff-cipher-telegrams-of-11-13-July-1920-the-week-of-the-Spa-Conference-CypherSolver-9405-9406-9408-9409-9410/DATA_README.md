# Data for: five Polish General Staff cipher telegrams of 11–13 July 1920 (Kod St I), CypherSolver audit nos. 9405, 9406, 9408, 9409, 9410

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scans of CAW-WBH I.301.8.640, part 4 (PDF pp. 111–126), both encipherments of 9405 and 9408, with digit orders and key-change blocks |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (K, X, P, S, C, U) and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit 91c49c6c4 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 7 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
