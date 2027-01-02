# Data for: five Polish General Staff cipher telegrams of 17-26 July 1920 to London, Sevastopol, Vienna, Washington and Copenhagen, read in part (Kod St I)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 5 |
| orders.tsv | Digit order of each text |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (X, N, S) and evidence. In the evidence, four-figure numbers from 8000 up are the author's other telegrams of the same code and audit sheets, numbers from 6200 to 7200 are CypherSolver kodst1920 and kodst1920b texts or telegrams of this paper; p-numbers and B-numbers are the author's earlier papers and working lists |
| texts.md | Polish text as sent, and English |
| check.py | Re-derives each digit order by full search, runs the shuffle and 2000-random-order controls, decodes, recounts units and words |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; a few minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920).

Method note. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
