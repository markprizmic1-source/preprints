# Data for "Se apoderará de dicho puerto": thirteen cipher letters of the Felicista conspiracy, Mexico City, 1921–1922 (CEHM-Carso, Fondo DCXXI)

Mark Vladimir Prizmic, working paper v1, 29 December 2026. CC BY 4.0.

| File | What it is |
|---|---|
| `paper.md`, PDF | the paper |
| `transcription.txt` | the cipher runs as typed, one line each: `page clear-words-before: run`; `@SHELFMARK key` starts each letter |
| `key_mina.tsv` | the Ariza ("José Mina") key, each value marked CypherSolver / new / pattern |
| `key_E.tsv` | Clave E, from CypherSolver `targets/servin1923` (with 84 = enviado) |
| `key_lozano.tsv` | the Amaya–Lozano table of CypherSolver lane mexico5, with 13 values added from context |
| `readings.tsv` | every run: shelfmark, page, clear words before, cipher, key output, reading, status (read / emended / hole) |
| `quadgrams_es.tsv` | Spanish four-letter counts (from the Quijote, accents removed), for the control |
| `check.py`, `check_output.txt` | decodes the transcription, checks it against readings.tsv, recounts, and tests the key against 1,000 shuffled keys (Python 3, standard library only) |

Keys: CypherSolver (D. Bourdeau and contributors; agp1p7, B. Dudout), https://github.com/dbourdeau/cyphersolver. Images: CEHM-Carso public viewer; not reproduced (the archive reserves its rights).

The transcription, decoding, word spacing of the readings and the draft of the paper were made with an AI assistant (Anthropic's Claude), working for the author, who is responsible for the content. No person other than the author has checked them.
