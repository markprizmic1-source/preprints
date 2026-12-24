# Data for: "O inimigo concentra-se em Orense": five code telegrams to the Portuguese Minister of the Interior, June 1911

Working paper v1, 24 December 2026. Mark Vladimir Prizmic.

| File | Content |
|---|---|
| `transcriptions.txt` | The five telegrams as read from the scans of the Museu da Presidência da República (records 56795, 56784, 56799, 56791, 56790). `[ ]` = struck out on the tape. |
| `key.tsv` | The 102 different groups with page, row and entry of the *Diccionario Cryptographico* (Lisbon, 1890), and a status: ok or open. |
| `decode.txt` | `key.tsv` applied to `transcriptions.txt`: `{entry page.row}`, `[?group]` = open. |
| `check.py` | Applies the page rule to every group, compares with `key.tsv` and counts. Run `python check.py` in this folder. |
| `check_output.txt` | Its output: 113 of 118 groups read; 98 of 102 different groups. |

No image of the telegrams or of the book is included. The book is on Google Books (id zNuWr_gIfCoC). The identification of the book is by joaocpst-code (CypherSolver issues #3314, #3315, #3318).

Licence: CC BY 4.0.
