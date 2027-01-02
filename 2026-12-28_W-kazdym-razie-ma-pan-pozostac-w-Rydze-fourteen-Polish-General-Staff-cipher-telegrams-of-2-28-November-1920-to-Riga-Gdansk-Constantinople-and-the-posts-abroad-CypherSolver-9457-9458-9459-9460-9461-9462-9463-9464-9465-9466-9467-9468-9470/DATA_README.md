# Data for: fourteen Polish General Staff cipher telegrams of 2-28 November 1920 (Kod St I), old CypherSolver catalogue 9457-9468 and 9470

Version 5, 1 January 2027: see "Changes in version 5" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 1 January 2027 (working paper, version 4; version 1: https://doi.org/10.5281/zenodo.25733646, version 2: https://doi.org/10.5281/zenodo.25754808, version 3: https://doi.org/10.5281/zenodo.25757481). CC BY 4.0.

Change in version 4: George Lasry's earlier readings (www.ww1ciphers.com) credited in the paper; data unchanged.

Changes in version 3: values.tsv (corrected and added values, see the evidence column), readings and counts: 9457-9465 and 9468/9468b; list in the paper. Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 1, with digit orders of every key section, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and its source or evidence |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about an hour for the 34 key sections), or add `--quick` to skip the 10! searches.

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code (github.com/markprizmic1-source/preprints; the CypherSolver numbers in each title identify it). Values marked "sheet" come from the author's unpublished readings of other sheets of I.301.8.640.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
