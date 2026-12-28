# Data for "Dieser Antrag mit zweizwei gegen zweidrei Stimmen abgelehnt": SWET radiogram no. 753, Berlin to Moscow, 5 August 1921 (CypherSolver catalogue 11240)

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Working paper v1, 28 December 2026. CC BY 4.0.

Files:
- `framing_11240.json`: the five figure readings that differ from Oranchak's transcription and the eight gap events (losses and doublings in the reception), by position in the digit stream.
- `order_049.json`: column order 049, width 26, as published in CypherSolver (`targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`).
- `words_11240.tsv`: the 95 words of the decryption, each literal (as received) or a hole.
- `check.py`, `check_output.txt`: recount every number in the paper. Run `python3 check.py CYPHERSOLVER_DIR ORANCHAK_DIR`.

Not included (used unchanged from their sources): the Latin SWET table and the German 4-gram counts (CypherSolver `targets/swet1921_latin/extended_key.tsv` and `de-trim.u32.gz`) and the transcription (D. Oranchak, doranchak/misc-crypto-mysteries, `cyphersolver-6254-radiogram/swet_open/transcripts/11240.txt`).

No archive images are included. The work was done with the help of an AI assistant (Claude, Anthropic), directed and checked by the author.
