# Data for: two Polish General Staff cipher telegrams of 5 and 7 October 1920 to the liaison officer with Petliura (Kod St I), CypherSolver audit no. 9417 and telegram 45460/II

Version 2, 1 January 2027: see "Changes in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scan of CAW-WBH I.301.8.640, part 3 (PDF pp. 35-37); @ line = label, page, digit order; first group = indicator |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (C, P, S; G = guess, not counted) and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, runs 2,000 random orders per sheet, and re-derives the digit orders (option `fit`) |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit 91c49c6 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and several values are by agp1p7 (PR 3597); other values come from the other working batches of this project, as marked in values.tsv.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
