# Data: Chicherin's SWET cipher radiogram no. 309 to Kopp, 4 July 1921 (CypherSolver catalogue 9181)

Licence: CC BY 4.0. Author: Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

- `transcription.txt`: D. Oranchak's transcription of CAW-WBH I.301.8.660/2, PDF p. 26 (upper message), from https://github.com/doranchak/misc-crypto-mysteries (`cyphersolver-6254-radiogram/swet_open/transcripts/9181.txt`), unchanged.
- `key.json`: CypherSolver's SWET order 095, the three fixed readings, the eleven emendations, and the expected texts.
- `words.tsv`: the 24 word slots of the reading, with their status (received, emended, unread).
- `check.py`: rebuilds the text from the transcription and recounts every number in the paper. `python3 check.py CS`, with CS a clone of https://github.com/dbourdeau/cyphersolver (uses `targets/swet1921`), runs everything, including the phrase-family controls (several minutes); add `--quick` to skip those.
- `check_output.txt`: output of `python3 check.py CS` with CypherSolver at commit 1ff23cf.
- `paper.md`: source of the paper.

The reading, emendations and controls were made with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content.
