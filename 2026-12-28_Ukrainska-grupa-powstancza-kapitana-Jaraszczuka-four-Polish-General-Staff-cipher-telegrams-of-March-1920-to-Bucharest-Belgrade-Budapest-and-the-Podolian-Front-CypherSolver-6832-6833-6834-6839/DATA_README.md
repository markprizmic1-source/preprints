# Data for: four Polish General Staff cipher telegrams of March 1920 (Kod St I), CypherSolver catalogue 6832, 6833, 6834, 6839

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Changes in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 28 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| t6832a.txt, t6832b.txt, t6833.txt, t6834.txt, t6839.txt | Transcriptions of the cipher groups from the official WBH scan of CAW-WBH I.301.8.652, part 2 (PDF pp. 98-125); first token = indicator; '#' lines give the source and transcription notes; o typed for 0 is written 0; ?886 = one figure under a punch hole |
| values.py | The values used beyond the grade A/B entries of the CypherSolver key, each with its tier (P, C, S, F) and evidence |
| check.py | Re-derives each digit order with the CypherSolver `fit.py`, decodes with `key.tsv` + values.py, prints the tiered counts, the decoded unit strings and a 2000-random-order control |
| check_output.txt | Output of check.py at CypherSolver commit e129e0b |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about 3 minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920). Unit 7814 = ^9 is from the author's paper on catalogue 6743 (doi:10.5281/zenodo.25707728).

Method note. The transcriptions, fits, parallel searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
