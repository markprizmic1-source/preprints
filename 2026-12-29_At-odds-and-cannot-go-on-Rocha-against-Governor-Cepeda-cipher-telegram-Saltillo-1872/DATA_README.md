# Data for the working paper in this folder

- `data.txt`: the two telegrams, clear words as written and cipher in square brackets.
- `keys.tsv`: the two keys (R General Rocha's code; C Carrillo's), one value per line with its source.
- `readings.txt`: the intended text of every cipher passage; `{n}` marks a sign that is not read.
- `check.py`, `check_output.txt`: decode every passage, compare it with the reading and print the counts in the paper (run `python3 check.py`).
- `paper.md`: source of the PDF.

No images are included; the scans are linked in the paper.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction. There is no independent second transcription.
Key C is from CypherSolver (target carrillo1869).
Licence CC BY 4.0.
