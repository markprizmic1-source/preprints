# Data for: the Polish General Staff circular on the Zeligowski mutiny, 10 October 1920, and five other telegrams of 1920 (Kod St I)

Version 5, 1 January 2027: only the note on priority in paper.md is changed.

Version 4, 1 January 2027: see "Changes in version 4" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, 29 December 2026 (working paper v3; v2 corrects unit 6471 to lip-, "w lipcu", July; v3 corrects unit 8444 to dłu-, "wzdłuż Rybczanki i Ilii"). CC BY 4.0.

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups from the official WBH scans of CAW-WBH I.301.8.640; '#' lines give emendations and doubtful groups |
| orders.tsv | Digit order of each text or part, first and last group, cut offset |
| values.tsv | Values used beyond the grade A/B entries of the CypherSolver key, each with its tier (X, N, S, C) and evidence. In the evidence, 9xxx, 8xxx, 6xxx and labels with a, b, f are other telegrams of the same code (CypherSolver kodst1920, kodst1920b and audit sheets); p9xxx and B-numbers are the author's earlier papers and working lists |
| texts.md | Polish text as sent, and English |
| check.py | Re-derives each digit order by full search, runs the shuffle and 2000-random-order controls, decodes, recounts units and words |
| check_output.txt | Output of check.py at CypherSolver commit b493608da0 |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `KODST=cyphersolver/targets/kodst1920 python3 check.py` (Python 3, NumPy; about ten minutes).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920).

Method note. All groups were read twice; three of the six telegrams the second time without sight of the first text. The transcriptions, fits, searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
