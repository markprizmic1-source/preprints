# Data for the working paper in this folder

- `data.txt`: one cipher word per line: signs | reading | note on any mended sign. Lines starting ">" are the clear text of the form. "?" marks an open word.
- `check.py`, `check_output.txt`: decode every word with the keys and print the counts in the paper (run `python3 check.py`).
- `paper.md`: source of the PDF.

No images are included; the scans are linked in the paper.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction. The second, blind transcription of the cipher signs was made by a separate Claude instance that had not seen the keys or the readings.
Licence CC BY 4.0.
