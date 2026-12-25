# Data for: "Co piszę cytryną" (DECODE R7467), working paper v1, 25 December 2026

- `transcription.txt`: the cipher lines sign by sign, one group per line (version 2). Made from the DECODE image shown in a browser by one reader, an AI assistant, in two sittings; no image is included.
- `key.tsv`: sign, value, status (sure, probable, open) and the words that fix it. Nineteen values agree with the table of CypherSolver target `sanguszko444` (A. Beling and contributors, 12 December 2026; repository under the MIT licence); see the paper, section 2.
- `check.py`: decodes the transcription with the key and recounts the numbers of the paper. Run `python3 check.py`.
- `check_output.txt`: its output.
- `paper.md`: the source of the paper.

Licence: CC BY 4.0.
