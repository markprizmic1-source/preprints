# Data for: six four-digit cipher telegrams of 7-12 October 1920 to the Polish peace delegation in Riga, Kod St I with a second encipherment (old CypherSolver catalogue 9449-9453, 9455)

Version 2
, 1 January 2027: see "Correction in version 2
" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1, analysis; no reading). CC BY 4.0.

| File | Content |
|---|---|
| sheets.txt | Cipher groups of the six sheets from the official WBH scans of CAW-WBH I.301.8.640, part 2, PDF pages 123-127, 129, and of the control sheet 45945 (part 3, PDF 38) |
| check67.py | Tests 1-3 of the paper: full 10! search with the CypherSolver `fit.py` rule (and other starts), 26-group windows, every 2nd/3rd group, repeated groups |
| check67_output.txt | Output of check67.py at CypherSolver commit 4e206523 (kodst1920 unchanged to 2dcc8105) |
| check9453.py, check9453_output.txt | 9453 with its first group kept: search, shuffle control, key A/B hits against 2000 random orders |
| check_9452_lasry.py, check_9452_lasry_output.txt | New in version 2: check of George Lasry's solution on sheet 9452 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check67.py` (Python 3, NumPy; about 12 minutes).

Credits. The Kod St I table, the digit-permutation model, the unit frequency table and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b).

Method note. The transcriptions, tests and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
