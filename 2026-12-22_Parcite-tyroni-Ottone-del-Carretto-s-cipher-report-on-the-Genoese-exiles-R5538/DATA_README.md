# Data for "Parcite tyroni": DECODE record 5538

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"Parcite tyroni\": Ottone del Carretto's cipher report on the Genoese exiles, Morsasco, 31 October [1455], read with the key of Tommaso da Rieti", v1, 22 December 2026.

The letter is Milano, Archivio di Stato, Carteggio Visconteo-Sforzesco, cart. 1598 no. 64 (DECODE record 5538). The key is Cremona, Biblioteca Statale, ms. Albertoni 97, f. 62r (DECODE record 2853, image P72, right page; also DECODE record 9813).

## Files

| file | what it is |
|---|---|
| `R5538_transcription.tsv` | the letter, one row for each line of the leaf: cipher signs one by one, the writer's clear text in `{...}` as written |
| `key.tsv` | the key as used for the letter: `sign <TAB> value <TAB> description`; part agrees with the sheet of f. 62r sign for sign, part was fixed from the letter (see the paper, § 3) |
| `decode.py` | decodes the transcription with the key, one value for each sign, no language model |
| `R5538_decode.txt` | the output of `decode.py` (clear text between « ») |
| `check.py` | recounts every number given in the paper |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py key.tsv R5538_transcription.tsv > out.txt
diff out.txt R5538_decode.txt          # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
lines of the letter: 39
cipher signs: 940
  letter              839
  double letter         6
  word or name sign     6
  null                 88
  not read              1
passages in clear: 82
sign types: 62  unknown: 0
doubtful forms: 6 ...
slips: 2 ...
key table entries: 62 ...
```

## Marks in the transcription

- cipher signs are separated by spaces, words by ` | `;
- `{...}` is the writer's clear text, copied as it stands; abbreviations are expanded in `( )`; `..` is an illegible stretch;
- `[` marks text lost at the damaged edge;
- `?` after a sign: the form is doubtful (the value given is the one the word needs);
- `!` after a sign: the sign as written has another value than the word needs, a slip of the writer (the paper lists them);
- values in `[ ]` in the key are word or name signs; `-` is a null; `?` is a sign not read;
- `=` marks a word that runs on into the next line.


## How the transcription was made

The transcription and the key table were made from the images served by the DECODE database, by one reader, an AI assistant working for the author, on 22 December 2026. They have not been checked by a second reader. The images are not included here; they can be seen in DECODE (https://de-crypt.org), records 5538, 2853 and 9813.

## Credits and licence

- Images: DECODE database (B. Megyesi and colleagues), from originals in the Archivio di Stato di Milano and the Biblioteca Statale di Cremona. No image or part of an image is included.
- The record was found through the CypherSolver catalogue (D. Bourdeau and contributors, MIT licence), entry 2645, which lists it as unread; a CypherSolver key-sheet screen records a negative test of it against another key. No key, reading or code from CypherSolver is used here.
- The files of this data set are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).
