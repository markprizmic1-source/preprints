# Data: CypherSolver catalogue 9204 (CAW-WBH I.301.8.660, part 5)

Zenodo record: https://doi.org/10.5281/zenodo.25676075

Licence: CC BY 4.0. Author: Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

| file | what it is |
|---|---|
| transcription.txt | the cipher groups as read in the second pass, one line per line of the forms (`?` = a letter lost inside a group) |
| key.json | the column order (plain column filled by each wire block, in sending order), the indicator and the places of the lost letters |
| reading.json | width, cells, order, lost-letter places and the reading, word by word (`X` = separator, `#` = not read) |
| decryption.txt | the decryption as the key gives it, in rows (`?` = lost cell) |
| words.tsv | each word of the reading with the letters the key gives and its class (exact, glyph, restored, repaired, unread) |
| check.py | recounts every number; `python3 check.py /path/to/cyphersolver` also runs the 1000-shuffle control with a general-text Russian model |
| check_output.txt | output of check.py (CypherSolver at commit 9f1629461) |

The transcription and the reading were made by one reader, an AI assistant working under the author's direction, and have not been checked by a second reader. The column order was found with CypherSolver's `targets/moscow1920no356/recovery/salsa.c`.
