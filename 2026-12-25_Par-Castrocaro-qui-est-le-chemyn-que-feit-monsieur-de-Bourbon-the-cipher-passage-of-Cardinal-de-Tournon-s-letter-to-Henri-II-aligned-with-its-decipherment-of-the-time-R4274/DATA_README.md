# R4274 data

- `paper.md`: the working paper (source of the PDF).
- `align.tsv`: one row per word of the passage: cipher line (C-1 = the five signs at the end of the clear line, C0 to C11 = the twelve cipher lines), word, letters, letters placed on a sign, the signs by working label.
- `check.py`: `python3 check.py align.tsv` prints every figure used in the paper (125 words, 541 letters, 507 placed, 93.7%; per line; 106 words in full; lines C1 to C9 406 of 419; lines C10 and C11 50 of 61).
- `check_output.txt`: the output of that command.

The transcription and alignment were made by one reader, an AI assistant (Claude), working from Gallica's public images under Mark Prizmic's direction, in one pass. No second reader has checked them. No image of the manuscript is included.

License: CC BY 4.0.
