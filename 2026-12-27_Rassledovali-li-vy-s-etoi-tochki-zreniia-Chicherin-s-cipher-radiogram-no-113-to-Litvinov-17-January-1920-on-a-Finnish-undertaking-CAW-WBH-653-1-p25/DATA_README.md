# Data: Chicherin's cipher radiogram no. 113 to Litvinov, 17 January 1920 (CypherSolver catalogue 6214)

Licence: CC BY 4.0. Author: Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

- `transcription.txt`: the two copies of station 6's reception, group by group. W = CAW-WBH I.301.8.653/1, PDF p. 25 (Wilno teletype relay); T = I.301.8.653/2, PDF p. 83 (station 6 typescript).
- `key.json`: the column order (CypherSolver's order for dispatch 1586, unchanged), the grid, and the frame (first column, lost group, copy choices).
- `words.tsv`: the 32 words of the reading, in transliteration and Russian.
- `check.py`: rebuilds the grid from the two copies and recounts every number in the paper. `python3 check.py` needs only these files. `python3 check.py CS`, with CS a clone of https://github.com/dbourdeau/cyphersolver, also places the lost group and runs the controls (999 random orders, 999 shuffled streams).
- `check_output.txt`: output of `python3 check.py CS` with CypherSolver at commit 9f16294.
- `paper.md`: source of the paper.

The transcription, decryption and controls were made with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the author is responsible for the content.
