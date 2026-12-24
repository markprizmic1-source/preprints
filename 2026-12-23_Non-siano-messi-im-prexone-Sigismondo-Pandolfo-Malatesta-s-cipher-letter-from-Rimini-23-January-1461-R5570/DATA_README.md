# Data for "Non siano messi im prexone": Sigismondo Pandolfo Malatesta's cipher letter from Rimini, 23 January 1461 (DECODE R5570 and R5568)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"Non siano messi im prexone\": Sigismondo Pandolfo Malatesta's cipher letter from Rimini, 23 January 1461, and its postscript, identified and read with their key", v1, 23 December 2026.

The letter is Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 96 (DECODE record 5570). The slip is the third piece of cart. 1598 no. 94 (DECODE record 5568). The key is Cremona, Biblioteca Statale, ms. Albertoni 97, f. 116v (DECODE record 2853, image P125, left page). The key is the Milan chancery's; it was not made for this paper.

## Files

| file | what it is |
|---|---|
| `transcription.tsv` | lines 2-29 of the letter (L2 ... L29) and the five lines of the slip (S1 ... S5), one row per sign. Columns: line; pos (number of the sign in its line); label (my name for the sign's shape); value; source; doubtful |
| `table.tsv` | the 58 labels: description of the sign, value, class (letter, double, syllable, word, null, none, clear) and number of uses |
| `decode.py` | prints the text line by line from `transcription.tsv`; no language model |
| `decode_output.txt` | its output |
| `check.py` | recounts every number in the paper from the two data files |
| `check_output.txt` | its output |
| `DATA_README.md` | this file |

## The column `source`

| code | meaning |
|---|---|
| K | a letter, a double consonant or the syllable con, by the value of the key sheet |
| W | the trident (one of the signs for t) standing alone for et |
| C | a word sign of the key sheet: [Duca], [Papa], [perche], [ambassatore] |
| S | a value set by sense where the sign written has another value on the sheet (2 places) |
| N | a null |
| U | not read (two signs under blots; two signs in line 14) |
| F | the figures 1461, written in clear inside line 28; not counted as a cipher sign |

`doubtful` is 1 for the readings the paper marks as doubtful. In the output of `decode.py`, `·` is a null, `(x)` a doubtful reading and `[..]` a sign not read.

## What is not in the files

- Line 1 of the letter after the clear words "Spectabilis vir", and lines 30-31: spans between the key's two marker signs, which by the key's rule mean nothing. They were not transcribed.
- Three signs with a line through them at the start of the slip's second line.
- The first two pieces of DECODE record 5568, which are in other ciphers.

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py > out.txt
diff out.txt decode_output.txt     # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
cipher signs: 1024 (letter, lines 2-29: 896 in 28 lines; slip: 128 in 5 lines)
signs that carry text: 983; read: 979 (99.6%); not read: 4
doubtful readings among the signs read: 8; read without a doubt mark: 971 (98.8% of the signs that carry text)
```

## How the data were made

The signs were transcribed from the DECODE images by one reader, an AI assistant working under the author's direction, at about 1.7 times magnification, against the sign stock of the key sheet; the doubtful places were looked at again at 2 to 2.5 times. No image is included.

Before the key sheet was found, a first transcription was solved in part by simulated annealing (homophonic substitution with nulls, an Italian letter 5-gram model). That step only pointed to the writer and so to the sheet. It is not needed to reproduce the reading and is not included.

## Licence

CC BY 4.0. The images belong to the Archivio di Stato di Milano and the Biblioteca Statale di Cremona and are not reproduced.
