# Data for the working paper on radiogram no. 937 (Prizmic 2026)

- transcription.txt — the cipher groups as read from the scan (CAW-WBH I.301.8.660; page images not included). '?' = letter not read.
- key.json — column order (and, for 422, the fitted gaps).
- decryption.txt — the text as the key gives it, row by row.
- seg937.txt — the editor's word division of that text; '?' marks a word not read.
- words_937.tsv — each word: reading, letters as keyed, status (exact / corrected / not read / protocol), letters changed.
- check.py — recomputes the decryption, the word count and the 1,000-order control. Run: `python3 -I lm.py <clone of github.com/dbourdeau/cyphersolver>` then `python3 -I check.py`. Output as published: check_output.txt.
- lm.py — rebuilds the letter model l4.bin from CypherSolver's published decryptions and its Russian Wikipedia sample (CC BY-SA 4.0); l4.bin itself is not redistributed.
- an.c — the column-order annealer (gcc -O3 an.c -lm; reads l4.bin). search_real.txt / search_shuffled.txt — its output on the copy and on letter-shuffled copies.


Transcription, search, decryption, word division and count were made with the AI assistant Claude (Anthropic) working for the author, who reviewed them; the transcription was read once from the scan, with doubtful groups re-read at full size.
