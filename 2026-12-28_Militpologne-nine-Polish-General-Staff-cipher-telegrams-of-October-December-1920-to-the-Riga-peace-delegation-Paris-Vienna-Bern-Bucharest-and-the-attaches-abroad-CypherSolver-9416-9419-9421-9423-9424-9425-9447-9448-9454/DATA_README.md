# Data for: nine Polish General Staff cipher telegrams of October-December 1920 (Kod St I), old CypherSolver catalogue 9416, 9419, 9421, 9423, 9424, 9425, 9447, 9448, 9454

Version 2, 1 January 2027: see "Changes in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, parts 2 and 3, with digit orders, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and evidence or source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit 4e206523 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 4 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
