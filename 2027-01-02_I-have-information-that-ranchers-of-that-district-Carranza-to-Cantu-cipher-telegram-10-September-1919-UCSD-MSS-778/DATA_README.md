# Data for the working paper in this folder

- `telegram.txt`: the 208 cipher numbers, line by line as on the sheet.
- `reading.txt`: the words read.
- `check.py`, `check_output.txt`: decode with the key Z W U P, list the slips, print the counts (run `python3 check.py`).
- `search.py`, `search_output.txt`: try every setting of the four rows, and the same on 200 shuffled copies (run `python3 search.py 200`; needs numpy).
- `trigrams.tsv`: three-letter counts, made from decipherments of Spanish-language telegrams in the CypherSolver repository, used only for scoring.
- `paper.md`: source of the PDF.

No images are included; the scan is linked in the paper.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction. There is no independent second transcription.
Licence CC BY 4.0.
