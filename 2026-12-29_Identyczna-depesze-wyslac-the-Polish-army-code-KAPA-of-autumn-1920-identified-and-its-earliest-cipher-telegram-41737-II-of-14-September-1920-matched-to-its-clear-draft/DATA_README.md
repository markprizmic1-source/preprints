# Data for: the Polish army code "KAPA" of autumn 1920 identified, and its earliest cipher telegram (41737/II, 14 September 1920) matched to its clear draft

Mark Vladimir Prizmic, 29 December 2026 (working paper v1). CC BY 4.0. Zenodo: https://doi.org/10.5281/zenodo.25754802

| File | Content |
|---|---|
| transcriptions.txt | Cipher groups of the twelve sheets in the three-figure code (CAW-WBH I.301.8.640, parts 1, 2 and 7), one block per sheet; 8972b and 6262b are second copies; '?' marks an unread digit |
| draft_and_units.txt | Clear draft of 41737/II (I.301.8.647, part 1, PDF p. 34), the 123 units of the cipher, and the fixed values |
| check.py | Recomputes every count in the paper: units, repeats, the vocabulary test with cut offsets and 2,000 shuffles, coverage, firm values |
| check_output.txt | Output of check.py |
| paper.md | Source of the paper |

Run: `python3 check.py` (Python 3, standard library only).

Credits. The sheets 6260-6263 and 8971-8982 are catalogued by the CypherSolver project, which also holds 41737 without a reading. The names and dates of the 1920 Polish codes are from K. Leszczyński (2023).

Method note. All groups were read twice from the scans and checked against a machine reading. The transcriptions, searches, tests and drafting were done with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content. The archive images are not redistributed.
