# Data for: six Polish General Staff cipher telegrams of 2-28 December 1920 (Kod St I), old CypherSolver catalogue 8975, 8979, 8983, 8986, 8988, 8989; partial (90.0% of units)

Version 4, 1 January 2027: see "Changes in version 4" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 1 January 2027 (working paper, version 3; version 1: https://doi.org/10.5281/zenodo.25732978, version 2: https://doi.org/10.5281/zenodo.25756012). CC BY 4.0.

Changes in version 3: values.tsv, unit 7379 is "wypowiedzeni" (before: "trwani"); reading of 8989. Counts, transcriptions and digit orders are unchanged.

Changes in version 2: values.tsv (corrected and added values, see the evidence column), readings and counts: 8979 (Lwów, Śniatyn), 8983 (Polish intervention), 8986 (hardly possible; League of Nations; Łuniniec), 8988 (crossed the frontier; Kleck). Transcriptions and digit orders are unchanged.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, part 2, with digit orders, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier and evidence or source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts, and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit f7b0f24e1 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; a few minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
