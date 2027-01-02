# Data for: five Polish General Staff cipher telegrams of January and February 1920 (Kod St I), CypherSolver audit nos. 9263, 9265, 9267, 9268, 9269

Version 4, 1 January 2027: only the note on priority in paper.md is changed.

Version 3, 1 January 2027: see "Change in version 3" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v2; v2 corrects unit 6200 to należy, "szyfrow(ać) należy" in 9263). CC BY 4.0.

| File | Content |
|---|---|
| t9263.txt, t9265_circular.txt, t9265_riga.txt, t9267_circular.txt, t9267_riga.txt, t9268.txt, t9269.txt | Transcriptions of the cipher groups from the official WBH scan of CAW-WBH I.301.8.652, part 2; first group = indicator; '#' lines give source and notes |
| values.tsv | Every value used beyond the grade A/B entries of the CypherSolver key, with its class (K, E, P, S, A, B, G) and evidence |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, runs the random-order control, decodes, counts, and compares the two copies of 9265 and 9267 |
| check_output.txt | Output of check.py at CypherSolver commit 86d997c60 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 4 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); three values marked P are proposals of agp1p7 (PR 3597), whose transcriptions in kodst1920b supplied many parallels. The digit orders before the key changes also appear in CypherSolver's audit of 13 December 2026.

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
