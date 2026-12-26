# Data for the paper on the Kozani telegram of 22 March 1922 (Ε19-84)

Working paper v1, 26 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

- `groups.tsv`: the 37 code groups in order; status and reading before the clear text Ε19-86 was opened; the word of the clear text (letters in brackets belong to neighbouring groups); whether they agree.
- `key_1922.tsv`: the 23 labels fixed for the key "Διοικητικόν 1922" (21 pages, two tables of verb forms). Pages above 35 are counted from the order of the 1925 labels, not seen in print.
- `rows_11879.tsv`: 16 words of the telegram and their expected place (0 to 99) in the row order, with the source.
- `crib_11880.tsv`: seven words or syllables of telegram Ε17-166 and the group of the same word in the 1925 key.
- `row_order.tsv`: the printed row numbers in order, from CypherSolver `targets/dioikitikon1925/key` (Andrew Beling; MIT licence, copyright 2026 Dan Bourdeau).
- `check.py`: recounts the figures: `python3 check.py` (Python 3, no packages). `check_output.txt`: its output.

The groups and the clear text were transcribed by an AI assistant from the museum's images; there was no second independent transcription. No image is included. Licence: CC BY 4.0, except `row_order.tsv`.
