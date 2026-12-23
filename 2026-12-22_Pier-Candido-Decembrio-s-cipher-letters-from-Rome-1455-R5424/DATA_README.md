# Data for "Pier Candido Decembrio's cipher letters from Rome, 1455" (DECODE 5424 and 5523)

Working paper v1, 22 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| R5424_transcription.tsv | the 18 cipher lines of ASMi, Carteggio Visconteo-Sforzesco, cart. 1597 no. 124: one manuscript line per line, one label per sign (1,219 tokens) |
| R5523_transcription.tsv | the 10 cipher lines of cart. 1598 no. 49, transcribed anew (543 tokens) |
| key.tsv | the key: label, value, shape in words, number of times in each letter, times agreeing with the text of 1893, source of the value |
| decode.py | decodes a transcription with key.tsv; one value for each sign, no language model |
| R5424_decode.txt, R5523_decode.txt | output of decode.py |
| gabotto1893.txt | the letter of 15 June as printed by F. Gabotto, Giornale ligustico 20 (1893), p. 262 n. 103, without the signature; his "Sig.ia V.a" is written "S. V." |
| compare_1893.py | aligns the decode of R5523 with that text and counts agreements |

To reproduce (Python 3, no other packages):

    python3 decode.py key.tsv R5424_transcription.tsv
    python3 decode.py key.tsv R5523_transcription.tsv
    python3 compare_1893.py key.tsv R5523_transcription.tsv gabotto1893.txt -v

Expected from the last command: 523 letters in the decode, 514 printed; 506 the same, 5 different, 12 in the cipher only, 3 in print only.

Marks in the transcriptions: "?" after a label = blotted, read from what shows; "[ ]" = lost in a hole or under a blot, label inferred from the sense; "~" = struck out or blotted out by the writer; "^" = written above the line; dot = point.

The transcriptions were made from the images on DECODE (de-crypt.org) by one reader, an AI assistant. There is no blind second transcription. The images are not in the public domain and are not included.

Credits. The key is Prabal Gupta's (from record 5523, November 2026), extended by Andrew Beling (December 2026): CypherSolver, github.com/dbourdeau/cyphersolver, pull requests 825, 929, 1621 and 1685, MIT licence, (c) 2026 Dan Bourdeau. The column "source of the value" in key.tsv says which values are theirs and which were split or added here. The sign labels follow Beling's sign list with the changes given there.
