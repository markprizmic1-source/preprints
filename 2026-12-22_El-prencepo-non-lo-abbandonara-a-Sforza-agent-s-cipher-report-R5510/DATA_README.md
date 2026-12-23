# Data for: "El prencepo non lo abbandonarà": Angelo Geraldini's cipher report of 19 November 1459 and his letter to Cicco Simonetta of 30 April [1460] (DECODE records 5510 and 5417), version 2

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), working paper v2, 22 December 2026. Licence: CC BY 4.0.

The documents are Milano, Archivio di Stato, Carteggio Visconteo-Sforzesco, cart. 1598 no. 36 (DECODE record 5510) and cart. 1597 no. 117 (DECODE record 5417).

## Files

| file | what it is |
|---|---|
| `R5510_transcription.txt` | the report, line by line (L01–L35); unchanged from v1 except in L27, where the sign read in v1 as a word sign is written in clear (`[.q.]`) |
| `R5417_transcription.txt` | the second letter, line by line (L01–L13); new in v2 |
| `key.tsv` | sign label, value, short description; v2 gives W1 the value King René and adds Qb (King of France) and W4 (not read) |
| `decode.py` | unchanged from v1: decodes a transcription with the key, one value for each sign, no language model |
| `R5510_decode.txt`, `R5417_decode.txt` | the output of `decode.py` for each letter |
| `check.py` | recounts the figures of § 8 of the paper |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py key.tsv R5510_transcription.txt     # = R5510_decode.txt
python3 decode.py key.tsv R5417_transcription.txt     # = R5417_decode.txt
python3 check.py
```

`check.py` should print, for 5510, 216 groups, 985 signs, 964 letter signs, 60 passages in clear, 19 word signs (King René 9, *che* 8, not read 2), 32 doubtful signs, 2 signs without a value and 44 sign types; for 5417, 123 groups, 546 signs, 540 letter signs, 20 passages in clear, 6 word signs (King of France 1, King René 3, not read 2), 6 doubtful signs and 24 sign types.

## Marks in the transcriptions

Signs are separated by spaces; `/` is the writer's slash in 5510 and the division by reading in 5417; `[..]` is text written in clear; `{..}` is a struck-out passage; `HY` is the writer's double stroke at a line end; a trailing `?` marks a doubtful sign. The sign labels are explained in `key.tsv`.

## How the transcriptions were made

The transcriptions were made from the DECODE images by one reader, an AI assistant working for the author, and have not been checked by a second reader or against the originals. No image of the documents is included; they can be seen in DECODE (https://de-crypt.org), records 5510 and 5417.

## Credits

The images are served by the DECODE database (B. Megyesi and colleagues) from originals in the Archivio di Stato di Milano. The records were found through the CypherSolver catalogue (D. Bourdeau and contributors, MIT licence), entries 2645 and 2401; no key, reading or code from CypherSolver is used. The files are released under CC BY 4.0.
