# Data for "The ministers' code of 1717" (DECODE R8075, R8078, R8080, R8081, R8086, R8087, R8088)

Data file of the working paper by Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), "The ministers' code of 1717: seven French despatches of 1717–1718 among the Blenheim intercepts, read with a key in the British decipherers' volume", v1, 23 December 2026.

The letters are copies in British Library, Add MS 61574 (Blenheim Papers). The key is column III of British Library, Add MS 32263 ff. 4–5 (DECODE record 7539).

## Files

| file | what it is |
|---|---|
| `transcription.tsv` | the cipher numbers of the seven letters, as written: `record <TAB> run <TAB> line <TAB> numbers`, one row for each line of the copy (R8078: one row for each run) |
| `table.tsv` | the table of 310 numbers: `number <TAB> value <TAB> source <TAB> note`; sources are explained in the header |
| `decode.py` | decodes the transcription with the table, one value for each number, no language model |
| `decode_output.txt` | the output of `decode.py` |
| `check.py` | recounts every number given in §§ 3 and 8 of the paper |
| `DATA_README.md` | this file |

## How to reproduce

With Python 3 (no other packages), in this folder:

```
python3 decode.py table.tsv transcription.tsv > out.txt
diff out.txt decode_output.txt          # no output: the same
python3 check.py
```

`check.py` should print, among other lines:

```
table entries: 310
  by source: {'C': 87, 'G': 135, 'K': 49, 'K+C': 4, 'K+G': 35}
all       25   2038    1945      9     5       79         356          1589
groups without a value: 84 of 2038 (4.1%)
```

## How the data were made

The numbers were transcribed from the DECODE images by one reader, an AI assistant working under the author's direction, at three to eight times magnification, and checked by eye once. No image is included. The run labels (P1, P2a, A, B …) name the DECODE image and the run of cipher in it; R8087 A and R8088 A, B are runs on the pages with clear text. Where a number was hard to read (a 3/9 or 1/7 confusion, a blot), the transcription has the reading chosen and the paper says so.

The table was built from the key sheet (K), from the plain text written over the sibling letters R8076, R8077, R8079 and R8084 in Add MS 61574 (G), and from the context of the seven letters (C). A C value is an inference from the words around it.

## Licence

CC BY 4.0. The images belong to the British Library and are not reproduced.
