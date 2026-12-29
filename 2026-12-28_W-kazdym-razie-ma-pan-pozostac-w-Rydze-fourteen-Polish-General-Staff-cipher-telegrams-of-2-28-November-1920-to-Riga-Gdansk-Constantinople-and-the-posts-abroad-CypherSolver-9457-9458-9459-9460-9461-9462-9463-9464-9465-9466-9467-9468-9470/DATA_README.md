# Data for: fourteen Polish General Staff cipher telegrams of 2-28 November 1920 (Kod St I), old CypherSolver catalogue 9457-9468 and 9470

Mark Vladimir Prizmic, 28 December 2026 (working paper v2; v2 corrects unit 8444 to dłu- and adds 6200, 3954, 1433 and 6360). CC BY 4.0.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 1, with digit orders of every key section, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and its source or evidence |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit e4a8eb43 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about an hour for the 34 key sections), or add `--quick` to skip the 10! searches.

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code (github.com/markprizmic1-source/preprints; the CypherSolver numbers in each title identify it). Values marked "sheet" come from the author's unpublished readings of other sheets of I.301.8.640.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
