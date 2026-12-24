# Data for the working paper on Teleki letter book nos. 273 and 274 (DECODE R4826 and R4827)

Files: `no273_R4826.txt`, `no274_R4827.txt`, `key_V.tsv`, `key_L.tsv`, `check.py`, `check_output.txt`, `control.py`, `control_output.txt`, `model.npz`, `paper.md`. Run `python3 check.py` in this folder; `control.py` also needs numpy.

No archival image is included. Transcription and reading were made by one reader, an AI assistant (Claude) working for the author, from the DECODE images on 24 December 2026; nothing was checked by a second reader.

## Transcriptions
One line of the file is one line of the manuscript: a label, then the numbers in order. `[..]` text in clear, abridged with `...` and read quickly (an aid, not an edition); `~` one or more numbers lost in the gutter or under a stain (not counted); `?` a doubtful figure; `u/` before a number: the word it belongs to is not settled; `p/` the word is probable only; `N:` a number used for a name or a word; `|` a word break seen while reading.

## Keys
`key_*.tsv`: number and value. A number that is not in the key is a name or word code. In key L a value can be a syllable; the counts are of plaintext letters, with an unread number counted as one letter.

## Pencil
A modern hand wrote plain letters over some numbers on the leaves of nos. 221, 258, 273 and 274. They were used; they are described in the paper and not marked in the files.

## Control
`model.npz`: log probabilities of four-letter sequences over 34 Hungarian letter units, counted from the printed text of S. Gergely, *Teleki Mihály levelezése* VII-VIII (Budapest 1916, 1926). It holds no text.

Licence: CC BY 4.0.
