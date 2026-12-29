# Data for the working paper in this folder

- `words.tsv`: one row per word of cable 501 (position, word, value, status, evidence). Status: exact = in the code lists; bracketed = placed between listed neighbours; clear = written in plain language.
- `check.py`, `check_output.txt`: count the words by status and test the January figures against El Economista Mexicano (run `python3 check.py`).
- `paper.md`: source of the PDF.

No images are included; the page images are linked in the paper.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction. The second, blind transcription of the code words was made by a separate Claude instance that had not seen the code or the readings.
Licence CC BY 4.0.
