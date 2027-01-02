# Data for: four Polish General Staff cipher telegrams of 19-28 September 1920 (Kod St I), old CypherSolver catalogue 9300, 9305, 9313, 9316

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0. Zenodo DOI 10.5281/zenodo.25732682.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 7, with digit orders, word divisions and notes, one entry per part |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and evidence or source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit e4a8eb43 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 4 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code, among them the paper on 9293-9315 (10.5281/zenodo.25732163).

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
