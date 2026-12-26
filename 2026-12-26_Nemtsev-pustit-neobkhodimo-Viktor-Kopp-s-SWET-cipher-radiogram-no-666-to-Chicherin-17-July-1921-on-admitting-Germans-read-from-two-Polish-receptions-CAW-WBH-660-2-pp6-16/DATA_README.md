# Data for "Viktor Kopp's SWET cipher radiogram no. 666 to Chicherin, 17 July 1921"

- `copyA_p16.txt`: the groups of copy A, CAW-WBH I.301.8.660 part 2, PDF p. 16, middle block (opener and 85 body groups; counters removed; `?` = figure lost or unclear).
- `copyB_p6.txt`: the groups of copy B, same file, PDF p. 6, middle block (110 body groups; counters kept in the file and dropped by check.py).
- `collation.tsv`: the 112 adopted body groups, with A, B and the basis for each (A = B, A only, B only, A/B differ and taken figure by figure, or restored).
- `body_collated.txt`: the adopted body.
- `key.json`: SWET column order 071, width 20, fill 2, 538 cells. The order was recovered by D. Oranchak and is held in CypherSolver targets/krestinsky1921no499. It is applied unchanged.
- `swet_table.tsv`, `decimal.txt`: the SWET table and decimal indicator table from CypherSolver targets/swet1921 (MIT licence, (c) 2026 Dan Bourdeau; table by C. Vander Galien). Unchanged.
- `words.tsv`: the word division. One row per word gives the pair span, the cells (collated, with restorations) and the word as read.
- `bigrams.tsv`: letter-pair counts from the CypherSolver SWET Russian readings (targets/swet1921/texts/*/ru.txt; no. 666 is not among them), used only for the control.
- `check.py`: recounts every number in the paper (standard library only). `check_output.txt` is its output.

No archive image is included.

The transcriptions, collation, decipherment and counts were made with the help of an AI assistant (Claude, Anthropic), directed and checked by the author. Each copy was transcribed once from the scan, with doubtful groups checked at higher magnification.
