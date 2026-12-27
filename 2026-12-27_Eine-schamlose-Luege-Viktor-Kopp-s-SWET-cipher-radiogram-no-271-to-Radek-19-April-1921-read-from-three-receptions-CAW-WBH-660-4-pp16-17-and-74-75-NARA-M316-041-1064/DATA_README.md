# Data for: Viktor Kopp's SWET cipher radiogram no. 271 to Radek, 19 April 1921 (CAW-WBH I.301.8.660/4 pp. 16–17 and 74–75; NARA M316-041-1064; CypherSolver catalogue 9070), working paper v1, 27 December 2026

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0 (the CypherSolver files that check.py reads keep their MIT licence).

| file | content |
|---|---|
| transcription_A_NARA_head.txt | copy A (NARA M316-041-1064), opening block as transcribed |
| transcription_P1_CAW_660-4_pp16-17.txt | copy P1 (CAW 660/4 pp. 16–17), body groups |
| transcription_P2_CAW_660-4_pp74-75.txt | copy P2 (CAW 660/4 pp. 74–75, repeat received 4 May 1921), all groups with counters |
| transcription_two_copy_collation_v0.txt | the earlier text from A and P1 alone |
| transcription_collated.txt | the body used for the reading (opener first) |
| collation.tsv | the 28 collation points: readings of A, P1, P2, the reading taken and the rule |
| key.json | Order 077: width 23, column order, length 662, fill 3, sources |
| reading_literal.txt | the decoded text, letter for letter |
| words.tsv | word list: literal span, status (L literal, D one-pair repair, H unread), reading |
| check.py, check_output.txt | recount of every number in the paper; run `python3 check.py /path/to/cyphersolver` (Python 3 with numpy) |

The substitution table is not copied here. It is `targets/swet1921_latin/key.tsv` of CypherSolver, used unchanged; `de.u32.gz` (German letter counts) comes from the same folder and `decimal.txt` from `targets/swet1921` (table recovered by Craig Vander Galien). Order 077 is from CypherSolver `targets/lutovinov1921no349` and matches D. Oranchak's order of 21 December 2026.

The transcriptions, the collation and the reading were made by an AI assistant (Anthropic's Claude) working for the author, from the archives' online scans. Copy P2 was found and transcribed by a second Claude instance and checked on the scan. There is no fully blind second transcription. The scans are not included.
