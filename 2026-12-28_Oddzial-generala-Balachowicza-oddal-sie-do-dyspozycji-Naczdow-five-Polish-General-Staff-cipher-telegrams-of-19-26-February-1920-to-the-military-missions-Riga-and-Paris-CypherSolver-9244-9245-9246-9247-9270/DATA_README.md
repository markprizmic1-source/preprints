# Data for: five Polish General Staff cipher telegrams of 19–26 February 1920 (Kod St I), CypherSolver audit nos. 9244, 9245, 9246, 9247, 9270

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper, version 2; version 1: 28 December 2026, https://doi.org/10.5281/zenodo.25714288). CC BY 4.0.

Changes in version 2: values 5937 (own), 8131, 1487 corrected, 3086 added; 9244 and 9245 readings; counts. Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scans of CAW-WBH I.301.8.652, part 2 (PDF pp. 43–57), one `@page` line per sheet with its digit order; first group = indicator; `?` = lost at a punch hole or overtyped |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key and the lists of others, with grade (A, B, C) and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, re-derives every digit order with `fit.py`, and runs a control of 2,000 random orders per sheet |
| check_output.txt | Output of `check.py` at CypherSolver commit 7b7478d5 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver` (Python 3, NumPy; about eight minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920, pull request 1926); the key proposals (`research/kodst1920_key_proposals_2026-12`) and the kodst1920b parallels are by agp1p7. Values 0710, 5002 and 8770 come from companion readings of this series.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
