# Data for: five Polish Supreme Command cipher telegrams of 17-23 July 1920 (Kod St I), CypherSolver audit nos. 9362, 9372, 9373, 9374, 9375

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v2; v1: 28 December 2026). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the scan of CAW-WBH I.301.8.640, part 5 (PDF pp. 25-26, 29-31, 37, 41-42, 44, 45); first group = indicator; "//" = change of digit order |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, with tier (P, S, X) and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Changes in v2: 0012 is upoważnienia (v1: inicjatywy); key values 8770 and 5716 corrected; seven open units read (1411, 2049, 3184, 4162, 4213, 6638, 7543); check.py lets values.tsv overrule the key. The transcriptions are unchanged.

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy; a few minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the values 9036 and 6184 are by agp1p7.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
