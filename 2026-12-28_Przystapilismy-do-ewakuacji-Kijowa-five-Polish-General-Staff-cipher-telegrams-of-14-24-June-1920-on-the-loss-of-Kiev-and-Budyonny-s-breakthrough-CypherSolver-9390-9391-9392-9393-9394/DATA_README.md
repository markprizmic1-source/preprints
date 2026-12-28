# Data for: five Polish General Staff cipher telegrams of 14–24 June 1920 (Kod St I), CypherSolver audit nos. 9390, 9391, 9392, 9393, 9394

<<<<<<< HEAD
Mark Vladimir Prizmic, 28 December 2026 (working paper v2: adds the comparison with the printed communiqués and four values confirmed by them). CC BY 4.0.
=======
Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.
>>>>>>> 06033df (CypherSolver 9241, 9242, 9243, 9253, 9254: six Kod St I telegrams of 9-26 January 1920, with README row)

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scans of CAW-WBH I.301.8.640, part 4 (PDF pp. 3–44); first group = indicator; copy differences in the header |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (K, O, A, B, C) and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit f16da9e11 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; a few minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the values 1475 and 6184 are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
