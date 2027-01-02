# Data for: five Polish General Staff cipher telegrams of March 1920 (Kod St I), CypherSolver audit nos. 9248, 9249, 9272, 9273, 9274

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper, version 2; version 1: 28 December 2026, https://doi.org/10.5281/zenodo.25714422). CC BY 4.0.

Changes in version 2: values.tsv (corrected and added values, see the evidence column), readings and counts: end of 9273; 9248, 9249, 9272, 9274. Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scan of CAW-WBH I.301.8.652, part 2 (PDF pp. 81-114), typed copies and telegraph tapes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (A, W, P, S) and evidence |
| check.py | Compares the copies, decodes with key.tsv + values.tsv (values.tsv goes first), recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the values of tier A (PR 3597) are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
