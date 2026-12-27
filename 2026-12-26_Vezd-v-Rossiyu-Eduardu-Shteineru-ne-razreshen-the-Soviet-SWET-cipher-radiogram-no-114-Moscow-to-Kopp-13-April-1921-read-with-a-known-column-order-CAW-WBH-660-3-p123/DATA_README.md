# Data for: Soviet SWET cipher radiogram no. 114, Moscow to Kopp, 13 April 1921 (CAW-WBH I.301.8.660/3 p. 123; CypherSolver catalogue 9197), working paper v1, 26 December 2026

- `transcription.txt`: the 93 five-digit groups as written on the Toruń copy (opener first). Made from the archive scan by one reader, an AI assistant, working for the author, with magnified crops; no image is included.
- `key.json`: the column order (Order 071, width 20), the fill (2 digits) and their sources. The substitution table is not copied here: it is `targets/swet1921/key.tsv` of CypherSolver (C. Vander Galien, MIT licence), used unchanged.
- `words.tsv`: the 53 words, each marked exact or marked, with the decoded form where it differs.
- `check.py`: reads the indicator, checks the length, decodes, runs 999 shuffled column orders as a control and counts the words. Run `python3 -I check.py <clone of dbourdeau/cyphersolver>`.
- `check_output.txt`: its output.
- `paper.md`: the source of the paper.

Licence: CC BY 4.0 (the CypherSolver files it reads keep their MIT licence).


**Version 2 (27 December 2026):** only the paper's statement of priority changed (D. Oranchak identified, decoded in part and summarised the message on 21 December 2026). Transcription, word ledger, key, check.py and its output are unchanged from v1.
