# Data for: three Polish General Staff cipher telegrams of 3-18 September 1920 (Kod St I), old CypherSolver catalogue 9320, 9352, 9353

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v2). CC BY 4.0. Version 1: 10.5281/zenodo.25733740.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, parts 6 and 7, with digit orders and word divisions |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 2 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "published" come from the author's companion papers of 28 December 2026, named in values.tsv.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
