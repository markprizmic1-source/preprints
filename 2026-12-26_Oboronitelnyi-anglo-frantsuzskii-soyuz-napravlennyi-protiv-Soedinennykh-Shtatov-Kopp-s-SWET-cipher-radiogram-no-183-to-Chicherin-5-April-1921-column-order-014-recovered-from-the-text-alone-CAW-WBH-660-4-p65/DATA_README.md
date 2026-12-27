# Data for: Viktor Kopp's SWET cipher radiogram no. 183 to Chicherin, 5 April 1921 (CAW-WBH I.301.8.660/4 p. 65 and /1 pp. 66–67; CypherSolver catalogue 6455), working paper v2, 27 December 2026

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0 (the CypherSolver files that check.py reads keep their MIT licence).

| file | content |
|---|---|
| transcription_typed.txt | copy A, part 4 p. 65, groups as typed, with counters and the resend |
| transcription_handwritten.txt | copy B, part 1 pp. 66–67, body groups (counters and resend left out) |
| transcription_collated.txt | the body used for the reading (opener first) |
| collation.tsv | the 18 differences between A and B, the reading taken and why |
| key.json | Order 014: width 29, column order, length 668, fill 2, framing (a partial version was published first by D. Oranchak, 21 December 2026) |
| reading_literal.txt | the decoded text, letter for letter |
| words.tsv | word list: source, status (L literal, D one-letter repair, H unread), reading |
| check.py, check_output.txt | recount of every number in the paper; run `python3 check.py /path/to/cyphersolver` (Python 3, no other packages) |
| search_controls.tsv | best score of the full search on 20 shuffled bodies |
| solver/ | the search: pm.c (even widths), pmo.c (odd widths), sa4.c (4-gram score and polish), solve2.py, polish.py, cpolish.py, prep4.py, mk4.py (builds lm4.bin from CypherSolver's dvp.u32.gz), swet.py, ctl183.sh (the shuffled control) |

The substitution table is not copied here. It is `targets/swet1921/key.tsv` of CypherSolver (recovered by Craig Vander Galien), used unchanged; `decimal.txt` and `dvp.u32.gz` come from the same folder.

The transcriptions, the search programs and the reading were made by an AI assistant (Anthropic's Claude) working for the author, from the archive's online scans, by one reader. There is no blind second transcription. The scans are not included.
