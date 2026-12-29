# Data for the working paper in this folder

- `data.txt`: the eight telegrams, clear words as written and cipher in square brackets.
- `keys.tsv`: the three keys (A "Clave Vallarta con Santacilia"; S "clave Santacilia"; G "clave del gral Guerra"); values marked INFERRED are not in any decipherment, one value per line with its source.
- `readings.txt`: the intended text of every cipher passage; `?` marks a sign that is not read.
- `check.py`, `check_output.txt`: decode every passage, compare it with the reading and print the counts in the paper (run `python3 check.py`).
- `paper.md`: source of the PDF.

No images are included; the scans are linked in the paper.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction. There is no independent second transcription.
The keys are from CypherSolver (targets corona1871, corona1873, the latter by A. Beling, and garciaguerra1871, by B. Dudout).
Licence CC BY 4.0.
