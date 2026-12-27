#!/bin/sh
# Re-finds the key-68 order from the ciphertext of no. 717 alone, widths 20-28, 2 random restarts each.
# Needs lm_clean.bin (written by: python3 -I check.py CS --write-lm) and gcc.
gcc -O3 -o sa sa.c -lm
python3 -c "s=''.join(open('717_transcription.txt').read().split()).replace('r','v');print(len(s),s)" > 717.in
for W in 20 21 22 23 24 25 26 27 28; do ./sa lm_clean.bin $W 1500000 2 5 10 < 717.in; done
