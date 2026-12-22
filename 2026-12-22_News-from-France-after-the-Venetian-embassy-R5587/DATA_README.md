# Data for: news from France in cipher, R5587 (ASMi, Carteggio Visconteo-Sforzesco, cart. 1598 no. 113)

Prizmic, M. V. (2026), working paper v1, 22 December 2026.

Files
- `R5587_transcription.txt` — first-pass sign transcription of the cipher lines (tab after the line label; braces = clear text; `B1` = the sign first transcribed as "1" + ring, value b).
- `R5587_key_solver.tsv` — the key found by the solver from the crib of the contemporary glosses (one value per label).
- `R5587_candidates_viterbi.tsv` — the same key, with two or three candidate values for the seven labels that the first transcription merged.
- `R5587_viterbi.py` — Viterbi decoder choosing one candidate per occurrence by an Italian 4-gram model (usage in the script; the 21-letter quadgram table is not included).
- `R5587_decode_viterbi.txt` — its output, on which the edition in the paper is based.

Source and method
- Image: DECODE record 5587 (IMG_R5587_I30682), de-crypt.org. No image is included; DECODE images are not in the public domain.
- The transcription was made by one reader, an AI assistant, from the DECODE image; no blind second transcription exists. It is a first pass; see the paper, §2, on merged signs.

Licence: CC BY 4.0.
