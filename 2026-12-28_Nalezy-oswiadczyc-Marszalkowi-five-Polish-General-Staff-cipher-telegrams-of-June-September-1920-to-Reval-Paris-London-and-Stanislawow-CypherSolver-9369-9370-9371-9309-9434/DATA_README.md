# Data for: five Polish General Staff cipher telegrams of June-September 1920 (Kod St I), old CypherSolver catalogue 9434, 9369, 9370, 9371, 9309

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v2). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, parts 3, 5 and 7, with digit orders, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its grade and evidence |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the counts, the decoded unit strings and a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 4 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920). Values marked "agp1p7 PR 3597" in values.tsv were first proposed there by that contributor.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
