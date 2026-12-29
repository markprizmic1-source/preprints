# Data for the working paper in this folder

- `data.txt`: the 22 telegrams, clear words as written and cipher as numbers. The header gives file and page, sender, date, key and where a clear copy stands.
- `keys.tsv`: the seven keys, one value per line with its source.
- `readings.txt`: the intended text of every cipher passage; {n} marks a sign whose value is not proved.
- `check.py`, `check_output.txt`: decode every passage, compare it with the reading and print the counts in the paper (run `python3 check.py`).
- `paper.md`: source of the PDF.

No images are included; the scans are linked in the paper.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction. The second reading of the ten telegrams without a clear copy was made by the same Claude session, not blind.
Known keys are credited in the paper: Narváez 2015; CypherSolver contributors B. Dudout, A. Beling, agp1p7 and tox5tox5.
Licence CC BY 4.0.
