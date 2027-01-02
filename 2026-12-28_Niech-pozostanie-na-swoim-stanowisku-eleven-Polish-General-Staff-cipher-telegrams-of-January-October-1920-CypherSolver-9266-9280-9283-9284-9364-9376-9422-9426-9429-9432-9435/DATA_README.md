# Data for: eleven Polish General Staff cipher telegrams of January-October 1920 (Kod St I), old CypherSolver catalogue 9266, 9280, 9283, 9284, 9364, 9376, 9422, 9426, 9429, 9432, 9435

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Changes in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v2). CC BY 4.0. Zenodo: v1 10.5281/zenodo.25731807 (twelve telegrams; 9361 withdrawn in v2); concept DOI 10.5281/zenodo.25731806.

| File | Content |
|---|---|
| telegrams.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640 (parts 3 and 5) and I.301.8.652 (parts 1 and 2), with key segments, digit orders, word divisions and notes |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (P published, N new, S one place, C conjecture, U open) and evidence or source |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes, prints the readings and the counts (with and without the one-place values), and runs a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit f507c0c2 (key.tsv and fit.py unchanged to 3c84d992) |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 8 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (targets kodst1920, kodst1920b). Values marked "companion paper" come from the author's papers of 28 December 2026 on other telegrams of the code. Seven values rest on the printed communiqués of the Polish General Staff in S. Pomarański, *Pierwsza wojna polska (1918-1920)*, Warszawa 1920.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
