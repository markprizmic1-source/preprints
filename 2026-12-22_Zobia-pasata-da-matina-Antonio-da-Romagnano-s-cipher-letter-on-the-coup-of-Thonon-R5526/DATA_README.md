# Data for "Zobia pasata da matina": DECODE record 5526

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"Zobia pasata da matina\": a cipher letter of Antonio da Romagnano to Francesco Sforza on the coup of Thonon, 12 July 1462, read with its key", v1, 22 December 2026.

The letter is Milano, Archivio di Stato, Carteggio Visconteo-Sforzesco, cart. 1598 no. 52 (DECODE record 5526). The key is Cremona, Biblioteca Statale, ms. Albertoni 97, f. 123v (DECODE record 2853, image P133, left page).

## Files

| file | what it is |
|---|---|
| `R5526_transcription.tsv` | the letter, sign by sign: one row for each line of the leaf (28 lines and the subscription) |
| `key.tsv` | the key of f. 123v: one row for each sign, `value <TAB> label [<TAB> note]`, with a description of the labels in the header |
| `decode.py` | decodes the transcription with the key, one value for each sign, no language model |
| `R5526_decode.txt` | the output of `decode.py` |
| `check.py` | recounts every number given in the paper, and the weekday of 12 July 1462 |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py key.tsv R5526_transcription.tsv > out.txt
diff out.txt R5526_decode.txt          # no output: the same
python3 decode.py key.tsv R5526_transcription.tsv v   # also shows each word sign by sign
python3 check.py
```

`check.py` should print, among other lines:

```
cipher signs: 1087  in 350 groups (writer's words)
  letter          787
  syllable        230
  double letter    13
  word sign        35
  name sign         9
  null             13
passages in clear: 5
doubtful forms (?): 6  slips (!): 5  signs without a value: 0
sign types used: 109
key entries: 162 ...
12 July 1462 (Julian) was a Monday
the Thursday before it: 8 July 1462
```

## Marks in the transcription

- signs are separated by spaces; ` | ` is a space the writer left between words;
- `{...}` is writing in clear (the date figure and the raised ending *re* of S^re^);
- `?` after a sign: the form is doubtful (the value given is the one the word needs);
- `!` after a sign: the sign as written has another value than the word needs, a slip of the writer (or of the reading); the paper lists them;
- name signs decode to their value in square brackets, for example `[Re de Franza]`; nulls decode to nothing.

The line cut off at the top edge of the image is not transcribed.

## How the transcription was made

The transcription and the key table were made from the images served by the DECODE database, by one reader, an AI assistant working for the author, at four to ten times magnification, on 22 December 2026. They have not been checked by a second reader. The images are not included here; they can be seen in DECODE (https://de-crypt.org), records 5526 and 2853.

## Credits and licence

- Images: DECODE database (B. Megyesi and colleagues), from originals in the Archivio di Stato di Milano and the Biblioteca Statale di Cremona. No image or part of an image is included.
- The record was found through the CypherSolver catalogue (D. Bourdeau and contributors, MIT licence), entry 2645, which lists it as unread. No key, reading or code from CypherSolver is used here.
- The files of this data set are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).
