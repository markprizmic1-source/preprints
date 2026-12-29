# Data: SWET radiogram no. 520, Berlin to Moscow, 17 June 1921 (CypherSolver catalogue 6625)

- `transcription.txt`: opener and 72 body groups, CAW-WBH I.301.8.660/5, PDF p. 47; D. Oranchak's transcription, checked against the scan.
- `words.tsv`: each word with the pairs meant and its class (E exact, R restored, U unread, - punctuation mark).
- `key.tsv`: the SWET table recovered by Craig Vander Galien, copied unchanged from CypherSolver `targets/swet1921` (CC BY 4.0).
- `ru_sample.txt`: letters of the published SWET readings (CypherSolver `targets/swet1921/texts/*/ru.txt`), used only for the control.
- `check.py`, `check_output.txt`: recompute every count in the paper. Run `python3 check.py` in this folder.

The transcription check and the reading were made by one reader, an AI assistant (Claude, Anthropic), working for the author.
