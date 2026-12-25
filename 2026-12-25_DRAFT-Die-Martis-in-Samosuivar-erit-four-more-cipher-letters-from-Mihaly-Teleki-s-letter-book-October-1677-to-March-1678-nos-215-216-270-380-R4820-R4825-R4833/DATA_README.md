# Data for the working note on Teleki letter book nos. 215, 216, 270 and 380 (DECODE R4820, R4825, R4833)

Licence: CC BY 4.0. No archival image is included.

Files: `no215_R4820.txt`, `no216_R4820.txt`, `no270_R4825.txt`, `no380_R4833.txt`, `key_V.tsv`, `key_L.tsv`, `key_P.tsv`, `check.py`, `check_output.txt`, `paper.md`. Run `python3 check.py` in this folder.

## Transcriptions
One line of a file is one line of the manuscript: a label, then the numbers in order. `[..]` text in clear, abridged and read quickly (an aid, not an edition); `~` numbers lost in the gutter or under a stain (not counted); `?` a doubtful figure; `u/` before a number: its value or the word it belongs to is not settled; `w/` (version 2): the number has a settled value but its word is not read; `p/` (version 2): the word is read but the figure is doubtful; `N:` a number used for a name, a word or a null.

## Keys
`key_*.tsv`: number and value. `key_V.tsv` and `key_L.tsv` are the keys of the two working papers of 24 December 2026 with the additions of this note; `?` marks a number that is not placed or a value that is doubtful. `key_P.tsv` is the key of no. 380.

## How it was made
The transcription and reading were made by one reader, an AI assistant (Claude) working for the author, from the DECODE images on 25 December 2026, in one pass. Nothing was checked by a second reader. A modern pencil hand wrote letters over three lines of no. 270 and one number of no. 216; they are described in the paper and not marked in the files.

## Version 2 (25 December 2026)
Key P: 36 = ca and 35 = bu without a query, from the table of syllables (five to a consonant from ba 31). Key L: 92 withdrawn (only 93 occurs). `check.py` now prints two counts: numbers with a settled value (as in version 1) and numbers in read words. The changes were made from the transcriptions and tables; the images were not looked at again.
