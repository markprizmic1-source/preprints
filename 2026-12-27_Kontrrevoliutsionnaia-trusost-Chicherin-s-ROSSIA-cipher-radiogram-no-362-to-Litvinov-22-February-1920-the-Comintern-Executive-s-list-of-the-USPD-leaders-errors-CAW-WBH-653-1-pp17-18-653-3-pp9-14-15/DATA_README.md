# Data: ROSSIA radiogram no. 362, Chicherin to Litvinov, intercepted 22 February 1920 (CypherSolver 6220)

Licence: CC BY 4.0. The column order is CypherSolver's (`targets/rossia1920/keys.json`, entry 6608). The letter model is built from the CypherSolver repository, which is not included; `rossia_sub_pairs.json` is derived from it.

| File | What it is |
|---|---|
| `paper.md` | The paper's source. |
| `transcription_L.txt` | Lwów fixed station copy, CAW-WBH I.301.8.653/1, PDF pp. 17–18, in groups as on the sheet. Read by an AI assistant (Claude, Anthropic) and collated with Jozef Krajčovič's transcription (CypherSolver issue #3551, CC BY 4.0). |
| `transcription_S10.txt`, `transcription_K.txt` | Station 10 copy (653/3, PDF pp. 14–15) and Kraków copy (653/3, PDF p. 9); `-` = gap marked by the operator. Read by the AI assistant that did the analysis. |
| `transcription_S10_second.txt`, `transcription_K_second.txt` | Second readings of the same two copies, made blind by a separate instance of the assistant that saw no other transcription. |
| `key.json` | The order (width 25), the frame (the start of each block in the stream), the look-alike letter pairs and how they were derived, the re-read decisions, and the ROSSIA-slip threshold. |
| `words.tsv` | The grid divided into words: letters as deciphered (`?` = lost cell), reading (`[ … ]` = unread). |
| `rossia_sub_pairs.json` | Letter substitutions between received and read text in CypherSolver's other readings (`targets/*/alignment.tsv`, commit 9f16294), counted by pair. |
| `rereads_1.tsv`, `rereads_2.tsv` | Two blind, targeted re-readings of single letters in all three copies (by separate instances of the assistant, given only the masked group): best reading, alternatives, confidence, stroke notes. |
| `check.py` | Collates the three copies, rebuilds the grid from the order and the frame, checks `words.tsv` against it and recounts every number in the paper: `python3 check.py` (Python 3 only). The language-model controls need `lm.bin`: first run `python3 mklm.py /path/to/cyphersolver`. |
| `check_output.txt` | Its output (model built from CypherSolver commit 9f16294). |
| `mklm.py` | Builds `lm.bin`, the letter four-gram model. |
| `fit/` | The block-shift fitter (`6220_shiftfit.c`, compile with `gcc -O3 -o shiftfit 6220_shiftfit.c -lm`), the majority stream it reads (`stream.txt`), the blind refit control script and its output (`refit_controls.txt`). |

No archive image is included.
