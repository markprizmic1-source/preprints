# Data for "Mieczysław Broński's cipher radiogram no. 28, Vienna to Moscow, 29 April 1921, on an offer of grain-cleaning machines"

- `transcription.txt`: the 52 cipher groups of NARA M316, roll 42, frame 0258, as used. No image is included.
- `key.json`: width 21 and the sending order, recovered from the ciphertext alone, with the indicator.
- `decryption.txt`: the grid as decrypted, one row per line.
- `reading.tsv`: one row per word. Status L = as received, R = corrected, M = separator x.
- `check.py`: rebuilds the decryption from the transcription and the key, recounts every number in the paper and runs the random-order control (standard library only). `check_output.txt` is its output. Running it also rewrites `decryption.txt` and `reading.tsv`.

The transcription, key search, decipherment and counts were made with the help of an AI assistant (Claude, Anthropic), directed and checked by the author. The Russian letter counts behind the search model are those of the CypherSolver project (targets/swet1921/dvp.u32.gz).
