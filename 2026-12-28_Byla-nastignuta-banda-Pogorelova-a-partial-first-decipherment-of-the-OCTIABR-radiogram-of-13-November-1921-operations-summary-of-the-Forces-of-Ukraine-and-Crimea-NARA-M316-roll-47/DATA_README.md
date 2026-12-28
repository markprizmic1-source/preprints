# Data for: «Была настигнута банда Погорелова» (CypherSolver 12703 + 12704)

- `transcription_12703_A.txt`, `transcription_12703_B.txt`: two independent transcriptions of NARA M316 roll 47 frames 0185–0189 (B made without seeing A). `transcription_12703_C.txt`: merged (A with two groups from B).
- `key_12703.tsv`: strip, alphabet (Tarrucks, CypherSolver issue #4516) and the table of 32 shift numbers.
- `reading_12703_D.txt`: word list, E = exact as received, H = hole.
- `decryption_12703.txt`: the decryption written by check.py.
- `check.py`, `check_output.txt`: `python3 check.py --controls` rebuilds the decryption and recounts every number in the paper, including both controls.
- `lm29.py`, `ru29.bin`: the 29-letter Russian four-letter model used for the controls, and the script that rebuilds it from a CypherSolver clone.

Prepared with the help of Claude (Anthropic) for transcription, computation and checking.
