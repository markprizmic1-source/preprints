# Data for: five Polish General Staff cipher telegrams of 8-11 August 1920 (Kod St I), registers 34271, 34290, 34456, 35160, 34298 (withdrawn CypherSolver nos. 9387, 9388, 9367, 9389, 9368)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scan of CAW-WBH I.301.8.640, part 5 (PDF pp. 107-123), with source page and digit order; first group = indicator; o typed for 0 is written 0 |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (A, B, C, O) and evidence |
| check.py | Decodes each telegram with key.tsv + values.tsv and prints the counts of the paper (unit and word shares, strict count); with `fit` it re-derives each digit order with the CypherSolver fit.py and runs a 2000-random-order control |
| check_output.txt | Output of `check.py ... fit` at CypherSolver commit 361f4c7 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 3 minutes).

Credits. The Kod St I table, the digit-permutation model and fit.py are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920). Values marked O come from agp1p7 (CypherSolver research/kodst1920_key_proposals_2026-12) and from the author's earlier and parallel work on the same code.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
