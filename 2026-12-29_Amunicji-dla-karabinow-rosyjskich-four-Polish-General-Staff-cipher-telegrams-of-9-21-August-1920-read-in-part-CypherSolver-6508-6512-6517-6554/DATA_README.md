# Data for: four Polish General Staff cipher telegrams of 9 to 21 August 1920 to Budapest, Helsinki and Bucharest, read in part (Kod St I)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, parts 5 and 6; no group is in doubt |
| orders.tsv | Digit order of each text |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (X, N, S, C) and evidence. In the evidence, numbers with a, b, f, m are other telegrams of the same code (CypherSolver kodst1920, kodst1920b, audit sheets, the author's companion papers) |
| emendations.tsv | Empty: no unit is emended (kept because check.py reads it) |
| texts.md | Polish text as sent, and English |
| check.py | Re-derives each digit order by full search, runs the shuffle and 2000-random-order controls, decodes, recounts units and words |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920).

Method note. All groups were read twice. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
