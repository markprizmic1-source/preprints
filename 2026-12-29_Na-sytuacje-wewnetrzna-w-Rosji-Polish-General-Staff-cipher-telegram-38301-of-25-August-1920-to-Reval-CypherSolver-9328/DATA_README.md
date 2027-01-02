# Data for: cipher telegram 38301 of 25 August 1920, Polish General Staff to Captain Boguslawski, Reval (Kod St I)

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups of both sheets, from the official WBH scans of CAW-WBH I.301.8.640, part 6, PDF pp. 46-47 |
| orders.tsv | Digit order, the group left out, and the pencil count of units on each sheet |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (X, N, S, C, U) and evidence |
| texts.md | Polish text as sent, and English |
| check.py | Tests the doubled group at every cut offset, re-derives the digit order by full search, runs the shuffle and 2000-random-order controls, decodes, recounts units and words |
| check_output.txt | Output of check.py at CypherSolver commit 7b7478d52 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920).

Method note. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
