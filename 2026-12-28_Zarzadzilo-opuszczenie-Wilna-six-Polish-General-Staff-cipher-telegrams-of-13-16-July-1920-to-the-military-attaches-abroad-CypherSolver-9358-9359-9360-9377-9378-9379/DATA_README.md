# Data for: six Polish General Staff cipher telegrams of 13–16 July 1920 (Kod St I), CypherSolver audit nos. 9358, 9359, 9360, 9377, 9378, 9379

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v2). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scan of CAW-WBH I.301.8.640, part 5 (PDF pp. 3–15); first token after each header = indicator; '#' lines give the source and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (N, S, X, C) and evidence |
| words.tsv | Word division of each text (unit positions per word) |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, runs the shuffle and 2000-random-order controls, decodes with `key.tsv` + values.tsv, recounts units and words, prints the readings |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; several minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920). Values 0165, 1475, 2166, 4550 and 9869 were proposed by agp1p7 (CypherSolver PR #3597).

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
