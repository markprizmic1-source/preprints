# Data for the working paper on SALAMBO radiogram 97251 (catalogue 9211; Prizmic 2026)

- transcription.txt — the cipher groups as read from the scan (CAW-WBH I.301.8.660, part 7, PDF p. 71; page images not included). '.' = dot on the form for a lost letter; {B: ...} = the five places where the independent second reading was adopted.
- stream.txt — the 251-letter ciphertext as used: transcription with the column-9 repair and the lost letters ('?') placed.
- key.json — the key-97 column order (from catalogue 6646, Zenodo 10.5281/zenodo.25676071), length and lost-letter positions.
- decryption.txt — the text as the key gives it, in rows of 18.
- words.tsv — each word: letters as keyed, reading, class (E exact / C corrected / U not read / S stop), changes.
- col.py — columnar decryption.  lm.py — four-letter model.
- build_corpus.py — rebuilds corpus2.txt from a clone of github.com/dbourdeau/cyphersolver (Russian texts transliterated to the SALAMBO scheme, plus its 1920 letter-radiogram decryptions); corpus2.txt itself is not redistributed. Reproduced exactly from commit 7ddff1434.
- check.py — recounts the words, shares, positional tests and the 200-order control.  gap_control.py — the control with lost letters re-fitted for each shuffled order.
- Run: `python3 -I build_corpus.py <cyphersolver clone>`, then `python3 -I check.py` and `python3 -I gap_control.py`. Output as published: check_output.txt.

Transcription, search, decryption, word division and count were made with the AI assistant Claude (Anthropic) working for the author, who reviewed them; the second transcription was made independently from the image.
