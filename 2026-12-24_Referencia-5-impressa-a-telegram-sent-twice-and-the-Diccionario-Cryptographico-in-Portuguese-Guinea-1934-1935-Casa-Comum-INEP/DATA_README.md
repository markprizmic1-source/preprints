# Data for: "Referência 5 impressa": a telegram sent twice gives the two ways the Negócios Indígenas of Portuguese Guinea used the Diccionario Cryptographico, 1934 to 1935

Working paper v1, 24 December 2026. Mark Vladimir Prizmic.

| File | Content |
|---|---|
| `transcriptions.txt` | The typed copies as read in the Casa Comum viewer: three texts that are read (10428.198; 10430.089 images 3 and 4) and two that are not (10427.065, 10415.037). |
| `key.tsv` | The 33 groups that are read (22 in the keyed form, 11 in the plain form) with page, row and entry of the *Diccionario Cryptographico* (Lisbon, 1890). |
| `decode.txt` | `key.tsv` applied to `transcriptions.txt`: `{entry page.row}`, `[?group]` = open. Written by `check.py`. |
| `check.py` | Checks every page in `key.tsv` against the two rules, counts, and writes `decode.txt`. Run `python check.py` in this folder. |
| `check_output.txt` | Its output: 38 of 41 groups read in the three texts. |
| `paper.md` | Source of the paper. |

In the keyed form the rule allows two or three pages for most groups; `key.tsv` holds the page chosen by the sense, and `check.py` only verifies that it is one the rule allows.

The transcriptions and the look-ups were made by one reader, an AI assistant (Claude), working from the online viewer and the Google Books page images, and were not checked by a second reader.

No image of the telegrams or of the book is included. The identification of the book is by joaocpst-code (CypherSolver issues #3314, #3315, #3318). The references of the telegrams come from the CypherSolver catalogue, entries 4532 to 4536.

Licence: CC BY 4.0.
