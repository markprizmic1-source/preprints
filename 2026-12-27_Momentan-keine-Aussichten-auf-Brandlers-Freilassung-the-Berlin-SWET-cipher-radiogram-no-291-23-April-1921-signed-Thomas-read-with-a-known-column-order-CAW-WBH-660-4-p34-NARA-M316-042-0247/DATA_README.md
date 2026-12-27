# Data for: the Berlin SWET cipher radiogram no. 291 of 23 April 1921, signed Thomas (CAW-WBH I.301.8.660/4 p. 34; NARA M316-042-0247; CypherSolver catalogue 9076), working paper v1, 27 December 2026

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0 (the CypherSolver files that check.py reads keep their MIT licence).

| file | content |
|---|---|
| transcription_A_NARA_042-0247.txt | copy A (NARA M316, frame 042-0247), all groups with counters |
| transcription_P_CAW_660-4_p34.txt | copy P (CAW 660/4 p. 34), all groups with counters; readings after D. Oranchak's transcription, checked against the scan |
| transcription_collated.txt | the body used for the reading (opener first), rebuilt by check.py |
| key.json | Order 059: width 23, column order, length 816, fill 4, sources, the two proposed pair values |
| reading_literal.txt | the decoded text, letter for letter |
| words.tsv | word list: literal span, status (L literal, D one-pair repair), reading, note |
| check.py, check_output.txt | recount of every number in the paper; run `python3 check.py /path/to/cyphersolver` (Python 3 with numpy) |

The substitution table is not copied here. It is `targets/swet1921_latin/key.tsv` of CypherSolver, used unchanged, with three values (27, 30, 75) from `targets/swet1921_latin/extended_key.tsv` of the same folder; `de.u32.gz` (German letter counts) comes from the same folder and `decimal.txt` from `targets/swet1921` (table recovered by Craig Vander Galien). Order 059 is from CypherSolver `targets/swet1921/pool.tsv`.

The transcription of copy A, the check of copy P, the collation and the reading were made by an AI assistant (Anthropic's Claude) working for the author, from the archives' online scans. There is no blind second transcription. The scans are not included.
