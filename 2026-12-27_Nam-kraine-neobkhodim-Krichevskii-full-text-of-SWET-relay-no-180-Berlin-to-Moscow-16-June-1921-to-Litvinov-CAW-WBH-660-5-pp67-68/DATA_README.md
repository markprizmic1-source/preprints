# Data: SWET relay no. 180, Berlin to Moscow, 16 June 1921 (CypherSolver catalogue 6672)

- `transcription_collated.txt`: the 139 groups on CAW-WBH I.301.8.660/5, PDF pp. 67–68 (opener, counters and body), collated against the scan; five corrections listed in the paper, one of them (92984) following D. Oranchak's transcription.
- `key.json`: Order 020 (width 29), length 644, fill 1, with sources. Order 020 is D. Oranchak's (new_orders.tsv, "new 020 (9069)"); it was found again independently in this work.
- `decryption.txt`: the letter stream given by the table and Order 020.
- `words.tsv`: the 78 words, each literal, restored or unread, with the decrypted letters behind it.
- `check.py`, `check_output.txt`: recount of every number in the paper. Run `python3 check.py /path/to/cyphersolver` in this folder.

The SWET table is CypherSolver's `targets/swet1921/key.tsv` (recovered by Craig Vander Galien) and is not copied here.

The transcription, collation and reading were made by one reader, an AI assistant (Claude, Anthropic), working for the author.
