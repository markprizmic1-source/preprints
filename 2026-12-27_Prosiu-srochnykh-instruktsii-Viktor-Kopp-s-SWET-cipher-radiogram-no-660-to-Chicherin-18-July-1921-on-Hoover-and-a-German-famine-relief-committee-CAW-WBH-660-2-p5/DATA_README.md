# Data: SWET radiogram no. 660, Berlin to Moscow, 18 July 1921 (CypherSolver 6325)

Licence: CC BY 4.0 (the SWET table is not included; it is CypherSolver's `targets/swet1921/key.tsv`, MIT licence).

| File | What it is |
|---|---|
| `paper.md` | The paper's source. |
| `transcription.txt` | The sheet (CAW-WBH I.301.8.660/2, PDF p. 5), group by group, counters kept, `?` = unread figure. One reader. |
| `frame.tsv` | The 181 body groups as sent: for each, the sheet group it comes from (index into the sheet without counters; 0 = opener), the source (sheet, copy 1, copy 2, lost), every figure that differs from the sheet and the kind of change (Morse, overstrike, non-Morse). |
| `frame.json` | The same frame as a list, with the order and fill. |
| `key.json` | Order 031, length 882, fill 3. |
| `reading_literal.txt` | The decoded text (`·` = pair with a masked figure). |
| `words.tsv` | The reading divided into words, with tiers L (letter for letter), M (a correction the sheet supports), R (restored), G (unread). |
| `check.py` | Recounts every number in the paper: `python3 check.py /path/to/cyphersolver` (Python 3, no other packages). |
| `check_output.txt` | Its output (CypherSolver commit aabae496d). |

No archive image is included.
