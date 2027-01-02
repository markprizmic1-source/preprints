# Data for: six Polish General Staff cipher telegrams of 9-26 January 1920 (Kod St I), CypherSolver audit nos. 9241, 9242, 9243, 9253, 9254

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v2). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scans of CAW-WBH I.301.8.652, part 1 (PDF pp. 70-91), office copies checked against the Hughes tapes; first group of each text = indicator; 9254 changes key after 7777, 0000, 5555, 3333 |
| values.tsv | Every value used beyond the grade A/B entries of the CypherSolver key, with tier (P, S this paper; O the author's companion papers; X agp1p7's proposals; C key grade C checked here), source and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders per key segment |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 7 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the proposed values marked X are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
