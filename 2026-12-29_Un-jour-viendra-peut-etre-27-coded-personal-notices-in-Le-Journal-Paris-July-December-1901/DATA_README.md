# Data for "27 coded personal notices in Le Journal (Paris), July to December 1901, read from the machine-scanned text"

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), working paper v2, 29 December 2026. Licence CC BY 4.0.

- `readings_1901_jul_dec.tsv`: one row per notice (27). `scan_text_uncorrected` is the text of PleIAs/French-PD-Newspapers as it stands (" / " marks a line end); it has NOT been checked against the page images, except no. 12, whose image text is in the note. `coded_words_read` holds the coded words in plain form, "_" for a word not read. Square brackets in `french` are expansions.
- `check.py`, `check_output.txt`: recompute the counts and list every word that rests on a repair of the scan text. Run: `python3 check.py`

Page images: https://gallica.bnf.fr/ark:/12148/<ark> (none included here).

Both readings, the translations and the code were made with the help of an AI assistant (Claude, Anthropic), working under the author's direction. The author is responsible for the content. The notices were written by private people more than a century ago; no attempt was made to identify them.
