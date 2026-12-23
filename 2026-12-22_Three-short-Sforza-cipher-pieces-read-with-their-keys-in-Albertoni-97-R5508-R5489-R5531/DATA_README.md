# Data for "Three short Sforza cipher pieces read with their keys in the Cremona register Albertoni 97"

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), v1, 22 December 2026, on three pieces in Milano, Archivio di Stato, Carteggio Visconteo-Sforzesco, cart. 1598:

| folder | DECODE record | document | key (Cremona, Biblioteca Statale, ms. Albertoni 97 = DECODE record 2853) |
|---|---|---|---|
| `R5508` | 5508 | cart. 1598 no. 34, Gerardo Colli, Venice, 22 July 14[..] | f. 133r (image P141, right page), 18 January 1464 |
| `R5489` | 5489 | cart. 1598 no. 15, postscript of Giovanni Bianco | f. 150v (image P155, left page), 31 August 1465 |
| `R5531` | 5531 | cart. 1598 no. 57, upper slip | f. 179r (image P196, right page), 10 February 1470 |

## Files

| file | what it is |
|---|---|
| `R5508/R5508_transcription.tsv`, `R5508/key_f133r.tsv`, `R5508/decode.py`, `R5508/R5508_decode.txt` | transcription, key table (`value <TAB> sign <TAB> note`), decoding script (run in its folder, no arguments) and its output |
| `R5489/R5489_transcription.tsv`, `R5489/key_f150v.tsv`, `R5489/decode.py`, `R5489/R5489_decode.txt` | the same for 5489 (`python3 decode.py key_f150v.tsv R5489_transcription.tsv`) |
| `R5531/signs_r5531_upper.txt`, `R5531/key_upper.tsv`, `R5531/decode_upper.py`, `R5531/R5531_upper_decode.txt` | the same for the upper slip of 5531 (`python3 decode_upper.py`); the key table gives for each sign its value, its shape in the letter and its place on the sheet |
| `check.py` | runs the three decoders, checks that their output equals the files, and prints the counts given in the paper |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder: `python3 check.py`. It should print:

```
R5508: {'signs': 137, 'letters': 130, 'words': 7, 'struck': 1}
R5508: 41 sign types
R5489: {'signs': 210, 'null': 2, 'words': 5, 'letters': 83, 'syllables': 120, 'doubtful': 1}
R5489: 68 sign types
R5531 upper slip: 181 letter signs, 16 code signs, 4 nulls, 58 clear words
R5531 upper slip: 37 sign types, 202 signs with the struck one and the lost one
```

## Marks in the transcriptions

- signs are separated by spaces; `{...}` is writing in clear;
- `[` marks a loss at the torn edge; in 5531, `<..>` is a letter lost in a hole and `~..~` a sign struck out by the writer; in 5508 and 5489, `|..|` is a sign struck out;
- `?` after a sign: the form is doubtful;
- values in square brackets are name signs; `[NULL]` or `-` is a null.

## How the transcriptions were made

The transcriptions and key tables were made from the images served by the DECODE database, by one reader, an AI assistant working for the author, on 22 December 2026, and checked against the key sheets at five to twelve times magnification. They have not been checked by a second reader. The images are not included; they can be seen in DECODE (https://de-crypt.org).

## Credits and licence

- Images: DECODE database (B. Megyesi and colleagues), from originals in the Archivio di Stato di Milano and the Biblioteca Statale di Cremona. No image or part of an image is included.
- The key of Giovanni Bianco (f. 150v) was first used, for another letter, by fofr (Zenodo, doi:10.5281/zenodo.24317359, from the Vienna copy of the key) and by A. Beling and J. Frąckiewicz (CypherSolver, `targets/bianco1466`, MIT licence, from the Cremona sheet). The table `R5489/key_f150v.tsv` is an independent reading of the Cremona sheet; no table or code of theirs is copied here.
- The three records were found through the CypherSolver catalogue (D. Bourdeau and contributors, MIT licence), entry 2645.
- The files of this data set are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).
