# Data for "Oh ! le bon petit nid à baisers": 34 coded personal notices in Le Journal (Paris), 1895-1899 and 1902

Mark Vladimir Prizmic, working paper v1, 29 December 2026. CC BY 4.0.

- `readings_1895-1902.tsv`: one row per notice. `coded_words` = coded words only, from the Gallica page image (clear words are in the reading); `mended` = coded words with a misprint that the sense settles; `open` = not settled; `status` = new, or published first by Bryce Adams (no. 12, not counted).
- `check.py`: decodes each row by its key and recomputes the counts. Python 3, no packages. `check_output.txt` is its output.
- `paper.md`: source of the PDF.

Images: Gallica, https://gallica.bnf.fr/ark:/12148/ followed by the `ark` column. Not reproduced here.
Transcription, decoding and the blind second pass were done with Claude (Anthropic) under the author's direction.
