# Data for: Savona, October 1478 — cipher letter R5547 (ASMi, Carteggio Visconteo-Sforzesco, cart. 1598 no. 73)

Prizmic, M. V. (2026), working paper v1, 22 December 2026.

Files
- `R5547_transcription.txt` — first-pass sign transcription of the 32 cipher lines (one line per manuscript line; one character = one sign except `R^o`, `R^u` and the dotted word signs `.b.`, `.d.`; `?` = unread). The header explains the labels.
- `R5547_solver_run.txt` — score and key of the solver run (identical in three runs from different random keys).
- `R5547_key_solver.tsv` — the same key as a table, with notes on labels that cover two signs.
- `R5547_decode_perword.py` — decoder that lets each word choose between the values of the merged labels by an Italian word list and quadgram score (models not included).
- `R5547_decode_perword.txt` — its output, reproduced by `python3 R5547_decode_perword.py R5547_solver_run.txt <words> <quad> R5547_transcription.txt J=z E=& 9=a b=t` (the four overrides fix values settled by hand).
- `R5547_reading.txt` — the normalised reading printed in the paper (`[..]` unread, `(?)` doubtful, braces = clear text).

Source and method
- Image: DECODE record 5547 (IMG_R5547_I30632), de-crypt.org. No image is included; DECODE images are not in the public domain.
- The transcription was made by one reader, an AI assistant, from enlarged views of the DECODE image; no blind second transcription exists. The key was found from the ciphertext alone by a hill-climbing solver (quadgrams over letters and word spaces, word frequencies, letter counts; Italian model built from fifteenth-century chancery Italian).

Licence: CC BY 4.0.
