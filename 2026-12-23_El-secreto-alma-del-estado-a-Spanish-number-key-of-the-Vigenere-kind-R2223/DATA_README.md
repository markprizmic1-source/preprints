# Data for "El secreto alma del estado": DECODE record 2223

Data file of the working note by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "\"El secreto alma del estado\": a Spanish number key of the Vigenère kind and its two example sentences", v1, 23 December 2026.

The slip is Vienna, Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv, Staatskanzlei, Interiora, Chiffrenschlüssel, Kt. 20, alt Fasz. ad 27, f. 3 (DECODE record 2223).

## Files

| file | what it is |
|---|---|
| `numbers.tsv` | the cipher numbers as written, one row for each line (p. 1: 55 numbers in three lines; p. 2: 48 numbers in two) |
| `vig23.py` | the cipher: alphabet, key verse, rule; deciphers `numbers.tsv` |
| `check.py` | recounts every number given in the note |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 vig23.py
python3 check.py
```

`check.py` should print, among other lines:

```
examples: column E, L = 15 ; column L, A = 11 ; SENOR from the start = [22, 15, 7]
p. 2: 45 of 48 numbers fit LANEZESIDADOBLIGAAPEDIRIALPODEROSOADARMEMENTOMEI
p. 1: 54 of 55 numbers fit, with 2 numbers left out (E = 22, O = 18)
```

## How the data were made

The numbers were read from the DECODE images by one reader, an AI assistant working under the author's direction, at high magnification; no image is included. Four numbers of p. 1 where 2/9 or 12/13/19 could be confused (nos. 25, 40, 44, 47) were read again at the highest zoom.

## Licence

CC BY 4.0. The images belong to the Österreichisches Staatsarchiv and are not reproduced.
