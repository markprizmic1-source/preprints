# Data for: „Dla uregulowania stosunków polsko-gdańskich”: three Polish General Staff cipher telegrams of 29 January – 2 February 1920 (CypherSolver audit nos. 9285, 9257, 9261)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

Mark Vladimir Prizmic, working paper v1, 28 December 2026. CC BY 4.0.

| File | Contents |
|---|---|
| transcriptions.txt | Cipher groups of 9285 (p. 103), 9257 (p. 109, Karnicki copy; and the two Riga copies, pp. 110, 111) and 9261 (p. 127), CAW-WBH I.301.8.652 part 1 |
| values.tsv | Every value used beyond the grade A/B entries of the CypherSolver key, with tier (O the author's companion work; X agp1p7; P, S this paper; C key grade C checked here), source and evidence |
| check.py | Decodes with key.tsv + values.tsv, recounts every share, leaves out the key words before key changes, re-derives the digit orders (option `fit`), and runs a control of 2,000 random orders per key segment |
| check_output.txt | Output of `check.py CLONE fit` at CypherSolver commit d51a27b |
| paper.md | Source of the paper |

Run: `git clone https://github.com/dbourdeau/cyphersolver` then `python3 -I check.py cyphersolver fit` (Python 3, NumPy).

Credits. The Kod St I table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (target kodst1920); the kodst1920b parallels and the proposed values marked X are by agp1p7. The rule that the word before a key change names the next digit order is set out in the author's companion note, doi:10.5281/zenodo.25713137.

Method note. The transcriptions, fits, parallel searches, archive searches and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
