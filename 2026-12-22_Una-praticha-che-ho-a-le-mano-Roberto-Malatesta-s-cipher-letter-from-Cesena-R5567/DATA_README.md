# Data for "Una praticha che ho a le mano": DECODE record 5567

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"Una praticha che ho a le mano\": Roberto Malatesta's cipher letter to Francesco Sforza from Cesena on the Rimini affair of January 1465, read with its key", v1, 22 December 2026.

The letter is Milano, Archivio di Stato, Carteggio Visconteo-Sforzesco, cart. 1598 no. 93 (DECODE record 5567). The key is Cremona, Biblioteca Statale, ms. Albertoni 97, f. 143r (DECODE record 2853, image P163, right page; also DECODE record 10054).

## Files

| file | what it is |
|---|---|
| `R5567_transcription.tsv` | the letter, one row for each line of the leaf: cipher signs one by one, the writer's clear text in `{...}` as written |
| `key.tsv` | the key of f. 143r for the signs of the letter, and all 28 numbers: `sign <TAB> value <TAB> description` |
| `decode.py` | decodes the transcription with the key, one value for each sign, no language model |
| `R5567_decode.txt` | the output of `decode.py` (clear text between « ») |
| `check.py` | recounts every number given in the paper |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py key.tsv R5567_transcription.tsv > out.txt
diff out.txt R5567_decode.txt          # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
lines of the letter: 32
cipher signs: 579
  letter      521
  syllable     39
  word sign    18
  null          1
passages in clear: 51
sign types: 63  unknown: 0
doubtful forms: 7 ...
slips: 7 ...
lines wholly in clear: 01, 10, 17, 27, 28, 29, 32
key table entries: 68 ...
```

## Marks in the transcription

- cipher signs are separated by spaces, words by ` | `;
- `{...}` is the writer's clear text, copied as it stands; abbreviations are expanded in `( )`; `..` is an illegible stretch;
- `[` marks text lost at the damaged edge;
- `?` after a sign: the form is doubtful (the value given is the one the word needs);
- `!` after a sign: the sign as written has another value than the word needs, a slip of the writer (the paper lists them);
- values in `[ ]` in the key are word or name signs; `-` is the null.

The values of the three *a*-signs (`d`, `d-`, `dx`) are taken from the letter: their column on the sheet is in the gutter of the image.

## How the transcription was made

The transcription and the key table were made from the images served by the DECODE database, by one reader, an AI assistant working for the author, on 22 December 2026. They have not been checked by a second reader. The images are not included here; they can be seen in DECODE (https://de-crypt.org), records 5567, 2853 and 10054.

## Credits and licence

- Images: DECODE database (B. Megyesi and colleagues), from originals in the Archivio di Stato di Milano and the Biblioteca Statale di Cremona. No image or part of an image is included.
- The record was found through the CypherSolver catalogue (D. Bourdeau and contributors, MIT licence), entry 2645, which lists it as unread. No key, reading or code from CypherSolver is used here.
- The files of this data set are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).
