# Data for "A tempo nuovo": a cipher letter to Francesco Sforza in the key "with Cosimo de' Medici" (DECODE R5527)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"A tempo nuovo\": a cipher letter to Francesco Sforza in the Milan chancery's key \"with Cosimo de' Medici\", read in large part and dated to the winter of 1452-53", v1, 23 December 2026.

The letter is Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 53 (DECODE record 5527). The key is Cremona, Biblioteca Statale, ms. Albertoni 97, ff. 3v-4r and f. 18r (DECODE record 2853, images P17 and P29). The key is the Milan chancery's; it was not made for this paper.

## Files

| file | what it is |
|---|---|
| `transcription.tsv` | the 22 cipher lines, one row per line: the signs as labels (my names for the shapes), separated by spaces. `|` and `/` are strokes written by the clerk; `[faintclear]` marks a faint clear word at the end of line 1. None of these three is counted as a sign |
| `spans.tsv` | every run counted as `unread`, `doubtful` or `filler`: line, status, and the run as it stands in `transcription.tsv` |
| `reading.tsv` | the reading line by line, as printed in the paper |
| `R5527_transcription_v4.txt` | the working file behind `transcription.tsv`, with its notes on the word-sign labels and the edits between versions |
| `check.py` | recounts every number in the paper from `transcription.tsv` and `spans.tsv` |
| `check_output.txt` | its output |
| `DATA_README.md` | this file |

## Labels to know

`ET` is the word sign "Si" (si, se) and `NOI` the word sign "non": the names are kept from earlier versions, when the two labels of f. 4r were misread. `SV` = la S. V.; `PHIO` = ambasatori; `ARMATA`; `LL` = denari; `QUE` (four dots); `COMO`; `ZHONG` = per; `q3` = che; `po` = pace; `co` = con, written in clear; `TT.` = the cipher sign for con; `oT` = et. A `?` at the end of a label marks a shape I was not sure of.

There is no sign-by-sign table of values in this version. The reading in `reading.tsv` was made from the labels with the key sheet; where a sign has look-alikes the choice was made on the image and by sense, as the paper says (section 4).

## How to reproduce the numbers

With Python 3 (no other packages), in this folder:

```
python3 check.py
```

It should print, among other lines:

```
lines: 22; signs: 1160
line 22 (filler): 18 signs; lines 1-21: 1142 signs
in runs not read: 167 (14.6%); in runs that give words: 975 (85.4%)
of those, in runs read with a doubt mark: 35; read without one: 940 (82.3% of lines 1-21)
```

## How the data were made

The signs were transcribed from the DECODE images by one reader, an AI assistant working under the author's direction, at about 2 to 4.5 times magnification, against the sign stock of the key sheet. No image is included.

## Licence

CC BY 4.0. The images belong to the Archivio di Stato di Milano and the Biblioteca Statale di Cremona and are not reproduced.
