# Data for "Vaschi 737 i 738 ne rasschifrovyvaiutsia" (SWET radiogram no. 422, 8 August 1921; CypherSolver catalogue 9042)

- `paper.md`: the paper source.
- `transcription_CAW_660-3_pp33-34.txt`: the cipher groups as read from CAW-WBH I.301.8.660/3, PDF p. 34 and the first line of p. 33 (opener first, counter 00025 kept; the operator's repeated run dropped once). Comment lines give the re-readings.
- `division.txt`: the word division; `literal~reading` marks a word that needs a repair.
- `reading_literal.txt`: the decoded pairs.
- `key.json`: order, length, fill and the sources of the table and the order.
- `check.py`, `check_output.txt`: recount every number in the paper. Run `python3 -I check.py /path/to/cyphersolver` on a clone of https://github.com/dbourdeau/cyphersolver (tested at commit bee4d18c4).

The SWET tables are not copied; they are CypherSolver's `targets/swet1921_latin/key.tsv` and `extended_key.tsv`, used unchanged. No archive image is included. The transcription was made by one reader, an AI assistant (Claude), with the figures behind every damaged word re-read on the scan; the work was directed and checked by the author.
