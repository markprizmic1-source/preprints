# Data for the working note on DECODE R3762 (ASF, Dieci di Balia, Responsive 7, c. 70)

Working note by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), 23 December 2026. GitHub only; no DOI. One reader, an AI assistant working for the author; no second reader.

| file | what it is |
|---|---|
| `paper.md` | the note |
| `transcription.tsv` | the cipher signs of lines 4-17 in order: line, place, label, the values allowed at that place, and the word the sign falls in under the two mechanical cuts |
| `table.tsv` | the 119 sign labels with values, source (K = Gabbrielli's key 4, DECODE R5690, as read by me; L = found or chosen in this letter; C = code word; - = none) and number of uses |
| `reading.tsv` | the words read by hand: line, first sign, number of signs, word, grade (S sure, P probable, P* probable and needing a sign changed) |
| `words.tsv` | the mechanical word cuts (rule A is the rule of the R3759 paper; rule B is not used in the note) |
| `check.py`, `check_output.txt` | recounts every number of the note from the files above: `python3 check.py` |

The count that matters is the hand reading: 224 of 412 signs (54.4%), 132 sure and 92 probable. The mechanical cut is given only for comparison. No image of the document is included; it can be seen at https://de-crypt.org (record 3762, login needed).
