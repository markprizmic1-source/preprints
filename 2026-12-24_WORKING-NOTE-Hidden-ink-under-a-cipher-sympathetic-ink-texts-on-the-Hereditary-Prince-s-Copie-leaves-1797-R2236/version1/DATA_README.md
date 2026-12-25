# Data for "Hidden ink under a cipher" (R2236, working note v1, 24 Dec 2026)

- `readings/` - the fifteen blind readings (three per leaf: s089, s264, s269, s270R, s272; files *_reading_A/B/C.tsv) and the blank-paper control (s_x_reading_A.tsv). Columns: line, side, position, word, confidence (C/P), note. "line" is the strip number made by `make_strips.py`.
- `readings_linesmoothed/` - one further reading per leaf on the line-smoothed filter (not used in the totals).
- `confirmed_words.tsv` - every confirmed word occurrence with the readers who gave it.
- `blindread.py` - the merging and chance test; `check.py` - recounts every number in paper.md (run `python3 check.py`).
- `filter_bandpass.py`, `filter_masked.py`, `filter_linesmooth.py`, `make_strips.py` - image processing. They expect the Royal Collections full-size images (ids 177591, 177766, 177771, 177772, 177774, from https://cms.koninklijkeverzamelingen.nl/api/images/rendition/<id>/format-png/); no archive images are included here.
- `copie1_transcription_cyphersolver.txt` - transcription of Copie No. 1 by the CypherSolver project (MIT licence, (c) 2026 Dan Bourdeau), unchanged.

The blind readings were made by independent AI readers (each saw only the image strips and wrote its own file); the counting rule and the chance test are designed for that. The blank-paper control tests for words seen in noise.

Zenodo record: https://doi.org/10.5281/zenodo.25616403 (working note PDF and this data as a zip, version v1, 24 December 2026).
