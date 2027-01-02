# Data for: three Polish General Staff cipher telegrams of 31 May - 11 June 1920 to Bucharest, Constantinople and Paris, read in part (Kod St I)

Version 2, 1 January 2027: see "Changes in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 3 |
| orders.tsv | Digit order of each telegram |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (X, N, S, C) and evidence. In the evidence, numbers are other telegrams of the same code (CypherSolver kodst1920, kodst1920b and old audit numbers); for tier X the DOIs are the author's earlier papers that give the value |
| texts.md | Polish text as sent, and English |
| check.py | Searches all digit orders, runs the shuffle and 2,000-random-order controls, decodes, recounts units and words |
| check_output.txt | Output of check.py at CypherSolver commit 7b7478d52 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; some minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920).

Method note. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
