# Data for "“Moe kategoricheskoe trebovanie ob otmene prikaza ostaetsia v polnoi sile”: Viktor Kopp’s VIOLET radiogram no. 928 of 4 January 1921 on an order about the use of weapons in the camps, read from the cipher alone"

- `transcription.txt` — the cipher body as received (CAW-WBH I.301.8.660, part 7), one pass from the scan; `?` = a letter not written.
- `key.json` — width, cell count, the sending order of the plain-text columns, and the tape (received letters with `?` for lost cells).
- `decryption.txt` — the key applied to the tape, in rows of the key width.
- `reading.txt` — the reading cell by cell: lower case = exactly what the key gives; capitals = corrected or filled letters; `.` = not read. Words separated by spaces.
- `words.tsv` — each word with its class (E whole from the key, C corrected or filled, U not read).
- `check.py` — recounts every number in the paper (Python 3 standard library). Usage: `python3 -I check.py /path/to/cyphersolver` (a clone of github.com/dbourdeau/cyphersolver; its published decryptions of the 1920 traffic train the letter model). `check_output.txt` is its output at CypherSolver commit 9f1629461.

Transcription, key search, reading and counts were done by the AI assistant Claude (Anthropic) working for the author; the author directed the work and takes responsibility for it.
