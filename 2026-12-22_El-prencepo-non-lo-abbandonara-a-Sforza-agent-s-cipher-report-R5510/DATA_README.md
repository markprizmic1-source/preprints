# Data for: "El prencepo non lo abbandonarà": a Sforza agent's cipher report on the Angevin party in the Kingdom of Naples (ASMi, Carteggio Visconteo-Sforzesco, cart. 1598 no. 36; DECODE record 5510)

Mark Vladimir Prizmic, working paper v1, 22 December 2026. Licence: CC BY 4.0.

Files
- `R5510_transcription.txt`: the leaf line by line (L01-L35). Signs are separated by spaces; `/` is the writer's slash; `[..]` is text written in clear; `{..}` is a struck-out passage; `HY` is the writer's double stroke at a line end; a trailing `?` marks a doubtful sign. The sign labels are explained in `key.tsv`.
- `key.tsv`: sign label, value, short description of the sign (44 rows; 2 signs have no value).
- `decode.py`: decodes the transcription with the key, one value for each sign, no language model:

      python3 decode.py key.tsv R5510_transcription.txt

- `R5510_decode.txt`: the output of that command (the lines, then the counts: 217 groups, 986 signs, 964 letter signs, 20 word-sign occurrences, 2 signs without a value, 32 doubtful signs, 44 sign types).

The transcription was made from the DECODE image by one reader, an AI assistant, and has not been checked by a second reader or against the original. No image of the document is included. The second letter in the same cipher (DECODE record 5417) is not transcribed here.
