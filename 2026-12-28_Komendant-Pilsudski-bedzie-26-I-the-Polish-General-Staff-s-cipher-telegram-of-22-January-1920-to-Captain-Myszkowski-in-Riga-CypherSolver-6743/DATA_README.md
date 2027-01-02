# Data: Ew/6 no. 1348/II to Captain Myszkowski, Riga, 22 January 1920 (CypherSolver 6743)

Version 3, 1 January 2027: only the note on priority in paper.md is changed.

Version 2, 1 January 2027: see "Change in version 2" in paper.md. The notes below are those of the version before.

- `transcription_6743.txt` — indicator and 85 four-figure groups; notes on the two copies (CAW-WBH I.301.8.652, part 1, PDF pp. 85–86).
- `digit_order.json` — the digit order of the sheet.
- `reading_6743.tsv` — the 34 words with the units they cover, their status and the reason. Status: *exact* (published key alone), *supported* (other telegrams or elimination), *notice* (Myszkowski's note of 23 January 1920), *conjecture*.
- `new_values.tsv` — code units without a value, or with a different grade C value, in the published key, with the evidence.
- `check.py`, `check_output.txt` — `python3 check.py /path/to/cyphersolver` (needs numpy) repeats the digit-order test, its controls, the decoding, the search for unit 7814 and every count. Run against CypherSolver commit 7ddff14; the key table is identical at e129e0b.

The code table (Kod St I) is not included. It is by Craig Vander Galien and contributors: CypherSolver, `targets/kodst1920/key.tsv`, <https://github.com/dbourdeau/cyphersolver>. No archive image is included.

Transcription, search and checks were done with the AI assistant Claude (Anthropic) under the direction of Mark Vladimir Prizmic.
