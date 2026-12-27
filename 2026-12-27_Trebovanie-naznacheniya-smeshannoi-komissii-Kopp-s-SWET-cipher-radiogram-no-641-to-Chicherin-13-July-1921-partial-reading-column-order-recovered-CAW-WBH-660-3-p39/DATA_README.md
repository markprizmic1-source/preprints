# Data for: Viktor Kopp's SWET cipher radiogram no. 641 to Chicherin, 13 July 1921 (CAW-WBH I.301.8.660/3 p. 39; CypherSolver catalogue 9007), working paper v3, 27 December 2026

- `raw_with_counters.txt`: the 188 five-digit groups as typed on the copy, counters included (00100 is typed 00800).
- `transcription.txt`: the same without the counters, 181 groups (opener first). Made from the archive scan by one reader, an AI assistant, working for the author, with magnified crops; no image is included.
- `key.json`: the column order (24 columns; found by search in this work and identical to order 041 published first by D. Oranchak, 21 December 2026), the fill (2 digits), the positions of the two lost groups, and the earlier order for comparison. The substitution table is not copied here: it is `targets/swet1921/key.tsv` of CypherSolver (C. Vander Galien, MIT licence), used unchanged.
- `words.tsv`: the 99 word tokens, each with its decoded form, its reading and its status (exact, marked, unread).
- `check.py`: counts the counter blocks, reads the indicator, restores the lost groups, checks the length, decodes, runs 999 shuffled column orders as a control and counts the words. Run `python3 -I check.py <clone of dbourdeau/cyphersolver>`.
- `check_output.txt`: its output.
- `paper.md`: the source of the paper.

Licence: CC BY 4.0 (the CypherSolver files it reads keep their MIT licence).
