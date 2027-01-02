# Data for: five Polish General Staff cipher telegrams of 3–6 August 1920 (Kod St I), old CypherSolver catalogue 9383, 9366, 9384, 9385, 9386

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scan of CAW-WBH I.301.8.640, part 5 (PDF pp. 89, 90, 94, 95, 97, 102, 106; second readings from pp. 98, 103, 105); first group = indicator; key-change blocks marked [K …] |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (A, B, S new here; O from other readings; C key grade C) and evidence |
| check.py | Decodes with key.tsv + values.tsv, prints every text, recounts every share, and with `fit` re-derives the digit orders and runs the shuffled and random-order controls |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit 86d997c60 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 4 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920, PR 1926); the value 6184 is by agp1p7 (PR 3597). War-news parallels: S. Pomarański (ed.), *Pierwsza wojna polska (1918–1920)*, Warsaw 1920, communiqués 612–618.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
