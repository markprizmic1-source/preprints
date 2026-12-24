# Data for "Starà più obstinado ad summa grossa": a ciphered postscript read with the Milan chancery's key for Giovanni de Ulesis (DECODE R5585)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), v1, 23 December 2026.

The slip is Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 111 (DECODE record 5585). The key is Cremona, Biblioteca Statale, ms. Albertoni 97, f. 59r (DECODE record 9807), dated Milan, 26 February 1455. The key is the Milan chancery's; it was not made for this paper.

## Files

| file | what it is |
|---|---|
| `transcription.tsv` | the ten cipher lines, one row per sign. Columns: line; pos (number of the sign in its line); label (my name for the sign's shape); value; class |
| `table.tsv` | the 56 labels: value, class (letter, double, word, null), shape in the slip, place on the key sheet, number of uses |
| `decode.py` | prints the text line by line from `transcription.tsv`; no language model |
| `decode_output.txt` | its output (`·` a null, `[.]` the sign lost in the hole, `[word]` a word sign) |
| `check.py` | recounts every number in the paper from the two data files |
| `check_output.txt` | its output |
| `paper.md` | the source of the paper |
| `DATA_README.md` | this file |

Labels: `6n` and `infn` are the 6 and the lying 8 where they stand at the head of a line and are taken as nulls; `6` and `inf` are the same shapes as letters (o and u). `pi1` and `pi2` are the pi with one ring and with two rings above. `?` is the place of the hole in line 9.

## What is not in the files

The clear words "Post datum. Signore" before line 1 and "datum ut in litteris" after line 10. No image.

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py > out.txt
diff out.txt decode_output.txt     # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
cipher signs: 258
by class: letter 218, double 10, word 5, null 24, lost 1
signs that carry text: 234 ; read: 233 (99.6%) ; lost in the hole: 1
```

## How the data were made

The signs were transcribed from the DECODE image by one reader, an AI assistant working under the author's direction, at about 1.7 times magnification, and read again against the key sheet at 2 to 3 times. No image is included.

Before the key sheet was found, a first transcription was solved in part by simulated annealing (several signs to a letter, nulls, an Italian letter 5-gram model). That step only pointed to the sheet. It is not needed to reproduce the reading and is not included.

## Licence

CC BY 4.0. The images belong to the Archivio di Stato di Milano and the Biblioteca Statale di Cremona and are not reproduced.
