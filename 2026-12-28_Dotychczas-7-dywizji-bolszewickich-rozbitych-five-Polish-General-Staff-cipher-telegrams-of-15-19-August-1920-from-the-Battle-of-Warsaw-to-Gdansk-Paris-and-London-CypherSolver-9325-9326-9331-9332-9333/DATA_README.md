# Data for: five Polish General Staff cipher telegrams of 15-19 August 1920 (Kod St I), old CypherSolver catalogue 9325, 9326, 9331, 9332, 9333

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scan of CAW-WBH I.301.8.640, part 6 (PDF pp. 4-6, 14, 17, 18), with digit orders and notes |
| values.py | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (P, S, X, W, J) and evidence; tiers X and W are column E of the paper |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the counts, the decoded unit strings and a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit 86d997c |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 4 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920). The values 1475, 0165, 6184 and 1568 were first proposed there by agp1p7 (PR 3597).

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
