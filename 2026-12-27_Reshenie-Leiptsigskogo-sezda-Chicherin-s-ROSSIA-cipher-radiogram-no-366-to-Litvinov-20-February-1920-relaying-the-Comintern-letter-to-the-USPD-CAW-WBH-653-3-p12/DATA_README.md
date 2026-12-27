# Data: ROSSIA radiogram no. 366, Chicherin to Litvinov, 20 February 1920 (CypherSolver 6280)

Licence: CC BY 4.0. The column order is CypherSolver's (`targets/rossia1920/keys.json`, entry 6243); the letter model is built at run time from the CypherSolver repository, which is not included.

| File | What it is |
|---|---|
| `paper.md` | The paper's source. |
| `transcription.txt` | The 107 cipher groups of CAW-WBH I.301.8.653/3, PDF p. 12, row by row as on the sheet; `?` = unread sign. Two independent readings of the scan, collated (see paper, section 1). Both readings were made by an AI assistant (Claude, Anthropic): the first by the assistant that did the analysis, the second blind by a separate instance that saw no other transcription. |
| `key.json` | Width 23, the readout order (from rossia1920 entry 6243), the lost-letter position and the stream changes (the frame), with the rule for applying them. |
| `grid.txt` | The deciphered 23 × 23 grid, one string, row by row (`?` = unknown cell). |
| `words.tsv` | The grid divided into words: letters received, reading ([ ] = supplied or corrected letters, { } = received letter dropped), tier (E exact, C corrected, S separator *x*), Russian, note. |
| `check.py` | Rebuilds the grid from the transcription and the frame, checks words.tsv against it, and recounts every number in the paper: `python3 check.py /path/to/cyphersolver` (Python 3 only). The slow refit control: add `--refit 40`. |
| `check_output.txt` | Its output, including the refit control (CypherSolver commit 9f16294). |

No archive image is included.
