# Data for: the first published text of the Soviet SWET cipher radiogram no. 406, Berlin to Moscow, 20 May 1921 (CAW-WBH I.301.8.660/5 pp. 4–5; CypherSolver catalogue 6535), working paper v1, 26 December 2026

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0. The CypherSolver files that check.py reads keep their MIT licence.

| file | content |
|---|---|
| transcription.txt | the Polish reception, groups as on the sheet with the counters; ? = digit missing on the sheet |
| key.json | Order 073a: width 20, column order, length 386, fill 4, framing, source of the order |
| reading_literal.txt | the decoded text, letter for letter |
| words.tsv | word list: source, reading, status (L literal, D restored, H unread) |
| check.py, check_output.txt | recount of every number in the paper. Run `python3 check.py /path/to/cyphersolver` (Python 3, no other packages) |

The substitution table is not copied here. It is `targets/swet1921/key.tsv` of CypherSolver (recovered by Craig Vander Galien), used unchanged. `decimal.txt` and the readings used for the letter model come from the same folder.

The column order is David Oranchak's (21 December 2026; CypherSolver `targets/kametsky1921no506`). He identified this message and summarised it first. This paper gives its first published Russian text.

The transcription and the reading were made by an AI assistant (Anthropic's Claude) working for the author, from the archive's online scans, by one reader. The scans are not included.
