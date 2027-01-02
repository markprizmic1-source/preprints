# Data for: five Polish General Staff cipher telegrams of January and March 1920 (Kod St I), CypherSolver audit nos. 9238, 9239, 9240, 9251, 9282

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Changes in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper, version 2; version 1: 28 December 2026, https://doi.org/10.5281/zenodo.25712820). CC BY 4.0.

Changes in version 2: value 3885 (ton) withdrawn to a conjecture, 11 values added; readings of 9240, 9238, 9239, 9282; counts. Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scan of CAW-WBH I.301.8.652, part 1 (PDF pp. 27-32, 51-52); first group = indicator |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (P, S, X) and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit 7b7478d5 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 3 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the values 1475 and 2166 are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
