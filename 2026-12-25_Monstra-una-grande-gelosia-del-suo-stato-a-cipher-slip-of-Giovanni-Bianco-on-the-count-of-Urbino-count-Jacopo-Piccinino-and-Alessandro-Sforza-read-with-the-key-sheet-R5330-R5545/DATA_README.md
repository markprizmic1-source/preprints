# Data for: "Monstra una grande gelosia del suo stato" (DECODE R5545, key sheet DECODE R5330), working paper v2, 25 December 2026

- `transcription.txt`: the ten cipher lines, one label per sign (v3, 512 signs, 92 forms), with the labels explained at its head. Each label names a cell of the key sheet. Made from the DECODE image shown in a browser, with the key sheet beside it, by one reader, an AI assistant; no image is included. `label=value` marks 41 signs whose shape the image does not separate from a neighbour and whose value is taken from the sense; `?` marks the 6 unsure signs.
- `key.tsv`: label and value (every value is a cell of the key sheet).
- `key_sheet_R5330.md`: the key sheet as read (cart. 1597 no. 30), signs described in words.
- `check.py`: decodes `transcription.txt` with `key.tsv`, prints the letter stream and recounts the numbers of the paper. Run `python3 check.py`.
- `check_output.txt`: its output.
- `paper.md`: the source of the paper.

Version 1 (477 of 514 signs, from a transcription made before the key was found) is at https://doi.org/10.5281/zenodo.25646467; its readings of lines 3 to 7, 9 and 10 are replaced by this version.

Licence: CC BY 4.0.
