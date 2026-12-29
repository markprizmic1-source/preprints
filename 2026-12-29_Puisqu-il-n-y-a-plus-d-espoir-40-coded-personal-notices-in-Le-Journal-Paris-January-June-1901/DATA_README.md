# Data for "40 coded personal notices in Le Journal (Paris), January to June 1901, read from the page images"

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), working paper v1, 29 December 2026. Licence CC BY 4.0.

- `readings_1901_jan_jun.tsv`: one row per notice (40). `transcription` is from the Gallica page image; `{KEY:...}` marks a coded part and names its key (the keys are listed in check.py); "_" is a worn letter. `repairs` lists letters corrected ("deciphered>meant"). Square brackets in `french` are expansions.
- `check.py`, `check_output.txt`: apply the keys and recompute the counts. Run: `python3 check.py`

Page images: https://gallica.bnf.fr/ark:/12148/<ark> (none included here).

Both readings, the translations and the code were made with the help of an AI assistant (Claude, Anthropic), working under the author's direction. The author is responsible for the content. The notices were written by private people more than a century ago; no attempt was made to identify them.
