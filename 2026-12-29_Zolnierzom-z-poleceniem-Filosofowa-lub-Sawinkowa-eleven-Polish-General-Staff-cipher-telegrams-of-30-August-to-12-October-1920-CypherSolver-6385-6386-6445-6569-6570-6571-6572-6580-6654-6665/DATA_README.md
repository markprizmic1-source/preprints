# Data for: eleven Polish General Staff cipher telegrams of 30 August to 12 October 1920 to Belgrade, Bucharest, Reval, Budapest, Washington, Paris and Brussels (Kod St I)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Changes in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v1). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640, parts 3, 6 and 7; '#' lines give emendations and doubtful groups |
| orders.tsv | Digit order of each text or part, first and last group, cut offset |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (X, N, S, C) and evidence. In the evidence, 9xxx, 8xxx, 6xxx and labels with a, b, f are other telegrams of the same code (CypherSolver kodst1920, kodst1920b and audit sheets); p9xxx and B-numbers are the author's earlier papers and working lists |
| emendations.tsv | Units left out (filler), with reasons |
| texts.md | Polish text as sent, and English |
| check.py | Re-derives each digit order by full search, runs the shuffle and 2000-random-order controls, decodes, recounts units and words |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about one minute).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920).

Method note. All groups were read twice by eye from the scans. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
