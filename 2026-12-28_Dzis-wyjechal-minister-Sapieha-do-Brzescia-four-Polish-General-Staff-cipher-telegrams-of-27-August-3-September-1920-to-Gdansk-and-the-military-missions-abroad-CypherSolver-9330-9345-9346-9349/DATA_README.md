# Data for: four Polish General Staff cipher telegrams of 27 August - 3 September 1920 (Kod St I), old CypherSolver catalogue 9330, 9345, 9346, 9349

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0. Zenodo DOI 10.5281/zenodo.25733627.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 6, with digit orders, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and evidence or source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit 2dcc8105 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; a few minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code. The press communiqués compared are those printed in S. Pomarański, Pierwsza wojna polska (Warsaw 1920).

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
