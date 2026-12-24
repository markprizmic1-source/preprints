# Data for "Lassaria inanci cadere el cielo": a partly ciphered letter from Milan to Francesco Sforza, 17 July 1452 (DECODE R5536)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"Lassaria inanci cadere el cielo\": a partly ciphered letter from Milan to Francesco Sforza, 17 July 1452, solved without a key", v1, 23 December 2026.

The letter is Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 62 (DECODE record 5536). No key was used; the values were found from the letter.

## Files

| file | what it is |
|---|---|
| `transcription.tsv` | lines 3-45 in order: every cipher sign, every stroke between groups and every clear passage. Columns: line; pos (number of the sign in its line); kind (sign, stroke, clear); label (my name for the sign's shape); value; source; seen_twice; doubtful |
| `table.tsv` | the 76 labels: description of the sign, value, class (letter, null, word, none) and number of uses |
| `decode.py` | prints the letter line by line from `transcription.tsv`; no language model |
| `decode_output.txt` | its output |
| `check.py` | recounts every number in the paper from the two data files |
| `check_output.txt` | its output |
| `DATA_README.md` | this file |

## The column `source`

| code | meaning |
|---|---|
| T | a letter, by the value given for the label in `table.tsv` |
| P | a letter or group whose value was set at that place (look-alike signs under one label, or a sign with more than one use) |
| G | the second sign of the pair "a c", which together stand for ch |
| W | a word sign: [per], [con], [et], [non], [SV], and the figures [1] and [7] of the date |
| N | a null |
| F | padding: a run of vowel signs that makes no word |
| U | not read |

`seen_twice` is 1 for signs in lines that were read on the image a second time with the values in hand. `doubtful` is 1 for readings the paper marks as doubtful.

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py > out.txt
diff out.txt decode_output.txt     # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
cipher signs: 884
signs that carry text: 751; read: 738; not read: 13
doubtful readings among the signs read: 44; read without a doubt mark: 694 (92.4% of the signs that carry text)
```

## How the data were made

The signs were transcribed from the single DECODE image of the page by one reader, an AI assistant working under the author's direction, at about 2.3 times magnification, with the clear words around each cipher run. No image is included.

The first-pass transcription was solved by simulated annealing (homophonic substitution with nulls, an Italian letter 5-gram model, a letter-frequency term, a cost of 7.0 per null). The runs were then read a second time on the image with the values found; that pass set the per-place values, the nulls, the padding and the word signs. The annealer and the model are not needed to reproduce the reading and are not included.

The clear passages are a working transcription and were not collated letter by letter.

## Licence

CC BY 4.0. The image belongs to the Archivio di Stato di Milano and is not reproduced.
