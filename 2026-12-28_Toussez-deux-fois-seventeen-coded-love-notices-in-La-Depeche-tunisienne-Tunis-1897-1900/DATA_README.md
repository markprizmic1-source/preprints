# Data: coded notices in La Dépêche tunisienne, 1897–1900 (v3: adds T22–T37 and E04; v2 added T18–T21)

- `readings.tsv`: one row per notice (id, date, Gallica identifier, series, heading, claim, CypherSolver number, doubtful words, French reading, English translation).
- `image_transcriptions.tsv`: the printed text of each notice as transcribed from the Gallica page image (page 4 of each issue).
- `check.py`, `check_output.txt`: recount of every figure in the paper (run `python3 check.py`).
- `paper.md`: source of the PDF.

Gallica page images: https://gallica.bnf.fr/ark:/12148/<identifier>/f4.item. No images are included.
Transcription, decipherment and drafting were done with Claude (Anthropic) under the author's direction.
Licence CC BY 4.0.
