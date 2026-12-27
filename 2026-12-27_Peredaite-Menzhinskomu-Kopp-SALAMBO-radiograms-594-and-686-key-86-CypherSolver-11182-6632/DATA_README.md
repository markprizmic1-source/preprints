# Data for Prizmic (2026), Kopp's SALAMBO radiograms no. 594 and no. 686, key 86

- `transcription_eye.txt`: no. 686 (CAW-WBH I.301.8.660/5, PDF pp. 80–81) as read by eye; `?` = a letter missing from a 4-letter group.
- `transcription_corrected.txt`: the same with every change of `corrections.tsv` applied.
- `corrections.tsv`: group number, eye reading, corrected reading, the letters changed.
- `transcription_594_p22.txt`: no. 594 (I.301.8.660/1, PDF p. 22, lower message), typed copy, 24 groups, 118 letters.
- `key.json`: SALAMBO key 86, width 19, the wire-block order and the grid convention.
- `decryption.txt`: no. 686 decoded from both transcriptions, rows of 19.
- `words.tsv`: the words of no. 686 in order, each with its status (read / name / unread / sep).
- `check.py`: recounts every number in the paper. Run `python3 check.py /path/to/cyphersolver` with a clone of github.com/dbourdeau/cyphersolver (used only to build the letter model). `check_output.txt` is its output on commit 9f1629461.

The transcriptions, the key search and the reading were made by the author with an AI assistant (Claude, Anthropic) as the single reader of the scans. No archive image is included. Licence: CC BY 4.0.
