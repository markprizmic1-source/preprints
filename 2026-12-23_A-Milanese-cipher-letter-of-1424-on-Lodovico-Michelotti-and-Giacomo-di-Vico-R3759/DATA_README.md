# Data for "A Milanese cipher letter of 1424 on Lodovico Michelotti and Giacomo di Vico" (DECODE R3759)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "A Milanese cipher letter of 1424 on Lodovico Michelotti and Giacomo di Vico, read in part with Gabbrielli's key 'Zaninus et Conradinus'", v1, 23 December 2026.

The letter is Archivio di Stato di Firenze, Dieci di Balìa, Responsive 7, c. 61 (DECODE record 3759). The key is P. D. Gabbrielli's key no. 4, "Zaninus et Conradinus" (DECODE record 5690), with two values from his key no. 3, "Johannes" (record 5689).

## Files

| file | what it is |
|---|---|
| `transcription.tsv` | the cipher signs of lines 1–42, in order: line, place, my label for the sign, its table value, the value read at that place, the source of that value, the letters it gives, the word each letter falls in, and whether it counts as read (now and before the last pass); the columns are explained in the header |
| `table.tsv` | the 155 sign labels, with value, source (K key 4, K3 key 3, L found in this letter, C code word, - none), number of uses and notes |
| `words.tsv` | the reading cut into 530 words, in order, with each word's count in the word list and whether it is accepted |
| `decode.py` | prints the letter sign by sign and as words, from the three files above; no language model |
| `decode_output.txt` | the output of `decode.py` |
| `check.py` | recounts every number given in §§ 3, 4 and 8 of the paper and checks that the read flags follow from the word list |
| `check_output.txt` | the output of `check.py` |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py table.tsv transcription.tsv words.tsv > out.txt
diff out.txt decode_output.txt          # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
checks: word rule ok, words from letters ok, read flags ok
signs in lines 1-42: 1337
read: 1143 (85.5%)   not read: 194
read before the last pass: 1000 (74.8%)
first counted as read in the last pass: 146   counted before, not now: 3
```

## How the data were made

The signs were transcribed from the single DECODE image of the page by one reader, an AI assistant working under the author's direction, at 0.9 to 3.5 times magnification: the whole page once, lines 8–42 a second time. No image is included. The labels are those of the same reader's transcription of Gabbrielli's key 4, adapted to this hand; `table.tsv` gives each label's value and where it comes from.

Signs that look alike in this hand (the 9-like signs for u, c and n; k and h; p and p with a stroke; lxvj and lxviij) were told apart by context. Where the eye could not decide, a 5-gram letter model built from Latin letters of Cicero, Petrarch, Poggio and Piccolomini (texts of the Latin Library) ranked the look-alike values, and the reader checked the choice. In the last pass the model also proposed fillings of the gaps; those kept are marked M in `transcription.tsv`, and some of them were not checked at 3 times (see § 4 of the paper).

The cut into words was made with a word list from the same letters, plus 175 forms read in this letter. The list itself is not included; `words.tsv` gives the count used for each word, so the acceptance of each word, the read flag of each sign and all the counts can be checked from the data alone.

## Licence

CC BY 4.0. The image belongs to the Archivio di Stato di Firenze and is not reproduced.
