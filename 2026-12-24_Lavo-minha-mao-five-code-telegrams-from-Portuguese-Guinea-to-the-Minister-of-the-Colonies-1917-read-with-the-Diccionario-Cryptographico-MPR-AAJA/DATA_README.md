# Data for: "Lavo minha mão": five code telegrams from Portuguese Guinea to the Minister of the Colonies, January to April 1917

Working paper v1, 24 December 2026. Mark Vladimir Prizmic.

| File | Content |
|---|---|
| `transcriptions.txt` | The telegrams as read from the scans of the Museu da Presidência da República: five telegrams (records 57459, 169124, 57271, 168974, 57282) and one correction telegram (168411), which are counted; two more sheets (168440, 169170), which are not. |
| `key.tsv` | The 89 different groups that are read, with page, row and entry of the *Diccionario Cryptographico* (Lisbon, 1890). |
| `minute.tsv` | The 28 glossed groups of record 136284 (the ministry's copy of its telegram of 24 April 1917), with the page, row and entry the rule gives. 27 agree. |
| `decode.txt` | `key.tsv` applied to `transcriptions.txt`: `{entry page.row}`, `*` = read with the figure of the correction telegram, `[?group]` = open. Written by `check.py`. |
| `check.py` | Applies the page rule to every group, compares with `key.tsv` and `minute.tsv`, counts, and writes `decode.txt`. Run `python check.py` in this folder. |
| `check_output.txt` | Its output: 102 of 103 groups of the five telegrams read; 107 of 108 with the correction telegram. |
| `paper.md` | Source of the paper. |

The transcriptions and the look-ups were made by one reader, an AI assistant (Claude), working from the online scans and the Google Books page images, and were not checked by a second reader.

No image of the telegrams or of the book is included. The book is on Google Books (id zNuWr_gIfCoC). The identification of the book is by joaocpst-code (CypherSolver issues #3314, #3315, #3318). The record numbers and the list of the 28 glossed groups come from the CypherSolver notes (`research/hunt_2026-12-22/mpr`, catalogue entry 12000).

Licence: CC BY 4.0.
