# Data for two papers on SALAMBO radiograms of 9–10 December 1920 (CAW-WBH I.301.8.660/5)

- Paper A: A. Eiduk's no. 717 (CypherSolver catalogue 6634), first decipherment, key-68 order recovered from the ciphertext.
- Paper B: V. Kopp's nos. 694 and 696 (catalogue 6636, 6637), first decipherments with the key-10 order of CypherSolver (no. 772) and the key-68 order.

## Files
| File | Content |
|---|---|
| `694_transcription.txt`, `696_transcription.txt`, `717_transcription.txt` | cipher groups as on the sheets, line by line; `?` = cell not read or lost |
| `key68.json`, `key10.json` | column orders (plain column in sending order) and the frame convention; key 10 is CypherSolver's `772.key` inverted |
| `694_reading.txt`, `696_reading.txt`, `717_reading.txt` | the readings, one word per token; letters of each word line up cell by cell with the deciphered grid (`x` = separator) |
| `words.tsv` | each word, the letters the key gives, and its class (exact / lookalike / corrected) |
| `check.py`, `check_output.txt` | rebuilds every grid, recounts every number in both papers, runs the controls. `python3 -I check.py /path/to/cyphersolver` (numpy) |
| `sa.c`, `anneal.sh`, `anneal_output.txt` | the annealer and the run that re-finds the key-68 order from no. 717 alone (`python3 -I check.py CS --write-lm` first) |

## How the work was done
The transcriptions, the decipherment and the readings were made with Claude (Anthropic), an AI model, working under the author's direction on the author's copy of the Warsaw PDF. Each message was transcribed twice by independent Claude instances that did not see each other's work, and collated letter by letter; a third instance checked on the scan every letter the readings correct, and a further instance reviewed the Russian of the readings. The author takes responsibility for the results.

## Credits
Key-10 order: CypherSolver `targets/kopp1920/supplement-771-772` (Andrew Beling's research team). No. 716, of which no. 717 is the continuation: Jacob Houtrouw, CypherSolver issue #3759. Corpus and catalogue: CypherSolver (Dan Bourdeau and contributors). Licence: CC BY 4.0.
