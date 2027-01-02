# Data for: three Polish General Staff cipher telegrams of 13-22 December 1920 to Col. Matuszewski in Riga (Kod St I), old CypherSolver catalogue 9445, 9446

Version 3, 1 January 2027: see "Changes in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 1 January 2027 (working paper, version 2, partial reading; version 1: 28 December 2026, https://doi.org/10.5281/zenodo.25733685). CC BY 4.0.

Changes in version 2: values.tsv, unit 7379 added ("wypowiedzeni"); reading and counts of 9446b; title; new sections in the paper. Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 2, PDF pages 52, 55, 58; one section per part between key changes, with the digit order, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and evidence or source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit f7b0f24e1 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 3 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "paper" or "companion paper" come from earlier papers on other telegrams of the code; "sheet" marks the author's unpublished readings of other sheets of the same file.

Method note. The transcriptions, fits, context searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
