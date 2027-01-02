# Data for: five Polish General Staff cipher telegrams of 14-26 March 1920 (Kod St I), CypherSolver audit nos. 9275-9279

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scan of CAW-WBH I.301.8.652, part 2 (PDF pp. 126-161); '@' lines give the pages and the comparison of typed copy and tape; first group = indicator |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier and evidence |
| check.py | Finds each digit order again with the CypherSolver `fit.py`, decodes, prints the counts and the decoded units |
| check_output.txt | Output of check.py at CypherSolver commit 86d997c604 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver`, then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about five minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920). Unit 2166 = "ek" was proposed by agp1p7 (PR 3597).

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
