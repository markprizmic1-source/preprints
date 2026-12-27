# Data for "Viktor Kopp's SALAMBO cipher radiogram no. 744 of 15 December 1920 on an order placed FOB Stettin"

- `transcription.txt`: the cipher groups of CAW-WBH I.301.8.660 part 6, PDF pp. 83-84, as used (`?` = lost or unreadable letter). No image is included.
- `key.json`: SALAMBO key, width and sending order, recovered from the ciphertext alone.
- `decryption.txt`: the grid as decrypted, one row per line.
- `reading.tsv`: one row per word. Status L = as received, R = corrected, U = unread, M = separator x.
- `check.py`: recounts every number in the paper (standard library only). `check_output.txt` is its output.

The transcription, key search, decipherment and counts were made with the help of an AI assistant (Claude, Anthropic), directed and checked by the author. The key search used the annealer and Russian model of the CypherSolver project (targets/kopp1920no409/recovery), unchanged.
