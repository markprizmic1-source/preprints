# Data for: "Rząd koalicyjny dziś utworzony": five Polish General Staff cipher telegrams of June–August 1920 (Kod St I), old CypherSolver catalogue 9363, 9380, 9382, 9381, 9365

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scan of CAW-WBH I.301.8.640, part 5 (PDF pp. 53, 58, 61, 65, 88; second copies pp. 59, 66 agree); first group = indicator; key-change groups 6666 / 8888 / 2222 kept in place; doubts listed in the header |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (A, B, S new here; O companion readings or agp1p7; K key grade C accepted; C conjecture, not counted) and evidence |
| check.py | Decodes with key.tsv + values.tsv, prints every text, recounts every share, and with `fit` re-derives the digit order of each stretch and runs the shuffled and random-order controls |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit f16da9e (key.tsv and fit.py identical at 361f4c7) |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; about 6 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920, PR 1926); the values 6184 and (first proposal) 1704 are by agp1p7 (PR 3597). Cribs: Piłsudski Institute of America, files 701-002-025-007 and 701-002-025-036; S. Pomarański (ed.), *Pierwsza wojna polska (1918–1920)*, Warsaw 1920, communiqués 605–609.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
